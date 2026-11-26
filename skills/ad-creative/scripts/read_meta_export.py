#!/usr/bin/env python3
"""Summarise a Meta Ads Manager CSV export by ad and by angle, and flag fatigue.

Optional helper for /ad-creative when iterating on a batch that has run. It only reads
a file the user exported; it never connects to an ad account.

Export from Ads Manager at the ad level, as CSV. Columns are matched loosely, so the
usual export names work ("Ad name", "Amount spent (USD)", "Impressions", "Frequency",
"Link clicks", "Purchases", "Purchase conversion value" or "Purchase ROAS ...").
If you add a "Day" breakdown, the script also compares the first and second half of
the period per ad to spot fatigue.

Ad names that start with the batch id from the skill ("A1-S1 ...", "A2-V1 ...") are
grouped by angle (A1, A2...).

Usage:
  read_meta_export.py export.csv
  read_meta_export.py export.csv --min-purchases 10 --json
Python standard library only.
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

FIELDS = {
    "ad": [r"^ad name$", r"^ad$"],
    "spend": [r"^amount spent", r"^spend"],
    "impressions": [r"^impressions$"],
    "reach": [r"^reach$"],
    "clicks": [r"^link clicks$", r"^clicks \(all\)$", r"^clicks$"],
    "purchases": [r"^purchases$", r"^website purchases$"],
    "value": [r"purchase(s)? conversion value", r"^website purchases conversion value"],
    "roas": [r"purchase roas", r"^roas"],
    "day": [r"^day$", r"^reporting starts$", r"^date$"],
}


def find_columns(header: list[str]) -> dict[str, str]:
    found = {}
    lowered = {h: h.strip().lower() for h in header}
    for key, patterns in FIELDS.items():
        for pattern in patterns:
            match = next((h for h, low in lowered.items() if re.search(pattern, low)), None)
            if match:
                found[key] = match
                break
    return found


def number(value: str) -> float:
    if value is None:
        return 0.0
    cleaned = re.sub(r"[^\d.\-]", "", str(value).replace(",", ""))
    try:
        return float(cleaned) if cleaned not in ("", "-", ".") else 0.0
    except ValueError:
        return 0.0


def angle_of(name: str) -> str:
    match = re.match(r"^\s*(A\d+)\b", name or "", re.IGNORECASE)
    return match.group(1).upper() if match else "other"


def blank() -> dict:
    return {"spend": 0.0, "impressions": 0.0, "reach": 0.0, "clicks": 0.0,
            "purchases": 0.0, "value": 0.0, "roas_weighted": 0.0}


def add(total: dict, row: dict, cols: dict) -> None:
    spend = number(row.get(cols.get("spend", ""), 0))
    total["spend"] += spend
    for key in ("impressions", "reach", "clicks", "purchases", "value"):
        if key in cols:
            total[key] += number(row.get(cols[key]))
    if "value" not in cols and "roas" in cols:
        total["roas_weighted"] += number(row.get(cols["roas"])) * spend


def metrics(t: dict) -> dict:
    value = t["value"] or t["roas_weighted"]
    return {
        "spend": round(t["spend"], 2),
        "impressions": int(t["impressions"]),
        "ctr_pct": round(100 * t["clicks"] / t["impressions"], 2) if t["impressions"] else None,
        "frequency": round(t["impressions"] / t["reach"], 2) if t["reach"] else None,
        "purchases": int(t["purchases"]),
        "cpa": round(t["spend"] / t["purchases"], 2) if t["purchases"] else None,
        "roas": round(value / t["spend"], 2) if t["spend"] and value else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("export", type=Path)
    parser.add_argument("--min-purchases", type=int, default=10,
                        help="below this, an ad is 'too early to call' (a default, not a rule)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    with args.export.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        cols = find_columns(reader.fieldnames or [])
        rows = list(reader)
    if "ad" not in cols or "spend" not in cols:
        sys.exit("Could not find 'Ad name' and 'Amount spent' columns. Export at the ad level as CSV.")
    missing = [k for k in ("impressions", "clicks", "purchases") if k not in cols]

    by_ad, by_angle = defaultdict(blank), defaultdict(blank)
    halves = defaultdict(lambda: (blank(), blank()))
    days = sorted({r.get(cols["day"], "") for r in rows}) if "day" in cols else []
    midpoint = days[len(days) // 2] if len(days) > 1 else None

    for row in rows:
        name = (row.get(cols["ad"]) or "").strip()
        if not name or name.lower().startswith("total"):
            continue
        add(by_ad[name], row, cols)
        add(by_angle[angle_of(name)], row, cols)
        if midpoint:
            first, second = halves[name]
            add(first if row.get(cols["day"], "") < midpoint else second, row, cols)

    report = {"ads": {}, "angles": {}, "missing_columns": missing}
    for name, total in sorted(by_ad.items(), key=lambda kv: -kv[1]["spend"]):
        m = metrics(total)
        flags = []
        if m["purchases"] < args.min_purchases:
            flags.append("too early to call")
        if midpoint:
            a, b = (metrics(h) for h in halves[name])
            if a["ctr_pct"] and b["ctr_pct"] and b["ctr_pct"] < a["ctr_pct"] * 0.8:
                flags.append(f"CTR down {a['ctr_pct']}% -> {b['ctr_pct']}%")
            if a["cpa"] and b["cpa"] and b["cpa"] > a["cpa"] * 1.25:
                flags.append(f"CPA up {a['cpa']} -> {b['cpa']}")
        m["flags"] = flags
        if midpoint:
            m["frequency"] = None  # reach is not additive across days
        report["ads"][name] = m
    for angle, total in sorted(by_angle.items()):
        report["angles"][angle] = metrics(total)
        report["angles"][angle]["frequency"] = None  # reach is not additive across ads

    report["columns_used"] = cols
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print("Columns used: " + "; ".join(f"{k} = '{v}'" for k, v in cols.items()) + "\n")
    if missing:
        print(f"Note: no column found for {', '.join(missing)}; those metrics are blank.\n")
    print("BY ANGLE")
    for angle, m in report["angles"].items():
        print(f"  {angle:6} spend {m['spend']:>9}  purchases {m['purchases']:>4}  "
              f"CPA {m['cpa']}  ROAS {m['roas']}  CTR {m['ctr_pct']}%")
    print("\nBY AD (highest spend first)")
    for name, m in report["ads"].items():
        flag = f"  [{'; '.join(m['flags'])}]" if m["flags"] else ""
        print(f"  {name[:48]:48} spend {m['spend']:>9}  purch {m['purchases']:>4}  CPA {m['cpa']}  "
              f"ROAS {m['roas']}  CTR {m['ctr_pct']}%  freq {m['frequency']}{flag}")
    if midpoint:
        print("\nFrequency is blank with a Day breakdown (reach doesn't add up across days). "
              "Export the same period without the Day breakdown to read frequency per ad.")
    if midpoint:
        print(f"\nFatigue check compares days before {midpoint} with days from {midpoint}. "
              "The 20% CTR and 25% CPA thresholds are defaults, not Meta rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
