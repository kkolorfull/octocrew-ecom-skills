#!/usr/bin/env python3
"""Summarize a folder of store exports week over week.

Reads every .csv in a folder, works out which tool it came from by its columns
(Shopify orders, Shopify sales report, GA4, Meta Ads, Klaviyo, Search Console),
and prints this week, last week, the change, and the average of the four weeks
before this one. Then blended numbers when the sources allow (MER, email share,
claimed vs store revenue).

Usage:
  summarize_exports.py <folder> [--week-ending YYYY-MM-DD]

--week-ending defaults to the latest date found in the files. A week is the 7 days
ending on that date. Exports without a date column are shown as totals.
Standard library only. Reads files; changes nothing.
"""
import argparse
import csv
import datetime as dt
import io
import re
import sys
from collections import defaultdict
from pathlib import Path

DATE_FORMATS = ("%Y-%m-%d", "%Y%m%d", "%m/%d/%Y", "%d/%m/%Y", "%b %d, %Y", "%d %b %Y")
SMALL_ORDERS = 30  # below this, week-over-week swings are mostly noise


# ---------- reading ----------

def read_csv(path: Path) -> tuple[list[str], list[dict]]:
    """Read a CSV, skipping a BOM, leading '#' comment lines (GA4) and blank lines."""
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    lines = text.splitlines()
    commented = False
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#")):
        commented = commented or lines[0].lstrip().startswith("#")
        lines.pop(0)
    # GA4 (the files that open with '#' lines) can append a second table after a blank
    # line; keep only the first. Other exports may hold blank lines inside quoted fields.
    if commented and "" in [l.strip() for l in lines]:
        lines = lines[: [l.strip() for l in lines].index("")]
    reader = csv.DictReader(io.StringIO("\n".join(lines)))
    headers = [h.strip().lower() for h in (reader.fieldnames or [])]
    rows = []
    for raw in reader:
        rows.append({(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()})
    return headers, rows


def num(value) -> float | None:
    if value is None:
        return None
    s = str(value).strip()
    if s in ("", "-", "--", "n/a", "N/A"):
        return None
    negative = s.startswith("(") and s.endswith(")")
    s = re.sub(r"[^0-9.\-eE]", "", s.replace(",", ""))
    try:
        n = float(s)
    except ValueError:
        return None
    return -n if negative else n


def parse_date(value: str) -> dt.date | None:
    if not value:
        return None
    s = value.strip()
    iso = re.match(r"^(\d{4}-\d{2}-\d{2})", s)
    if iso:
        return dt.date.fromisoformat(iso.group(1))
    for fmt in DATE_FORMATS:
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def find(headers: list[str], *candidates: str, contains: bool = False) -> str | None:
    """First header equal to (or containing) any candidate, in candidate order."""
    for cand in candidates:
        for h in headers:
            if (cand in h) if contains else (h == cand):
                return h
    return None


# ---------- detection ----------

def detect(headers: list[str]) -> str:
    h = set(headers)
    if {"name", "created at", "total"} <= h and any(x.startswith("lineitem") for x in h):
        return "shopify_orders"
    if find(headers, "amount spent", contains=True):
        return "meta"
    if (find(headers, "flow name", "flow", "campaign name", "message name")
            and find(headers, "recipients", "placed order", contains=True)):
        return "klaviyo"
    if {"clicks", "impressions"} <= h and ("position" in h or "ctr" in h):
        return "gsc"
    if "orders" in h and find(headers, "total sales", "net sales", "gross sales"):
        return "shopify_sales"
    if "sessions" in h:
        return "ga4"
    return "unknown"


DATE_COLUMNS = {
    "shopify_orders": ("created at",),
    "shopify_sales": ("day", "date", "week", "month"),
    "ga4": ("date",),
    "meta": ("day", "date", "reporting starts"),
    "klaviyo": ("day", "date", "send time", "send date"),
    "gsc": ("date",),
}


# ---------- weeks ----------

def week_index(d: dt.date, week_end: dt.date) -> int | None:
    """0 = the 7 days ending week_end, 1 = the week before, and so on."""
    if d > week_end:
        return None
    return (week_end - d).days // 7


def bucket(rows: list[dict], date_col: str | None, week_end: dt.date) -> dict[int, list[dict]]:
    out: dict[int, list[dict]] = defaultdict(list)
    for row in rows:
        d = parse_date(row.get(date_col, "")) if date_col else None
        if d is None:
            continue
        k = week_index(d, week_end)
        if k is not None and k <= 4:
            out[k].append(row)
    return out


def latest_date(rows: list[dict], date_col: str | None) -> dt.date | None:
    dates = [parse_date(r.get(date_col, "")) for r in rows] if date_col else []
    dates = [d for d in dates if d]
    return max(dates) if dates else None


def earliest_date(rows: list[dict], date_col: str | None) -> dt.date | None:
    dates = [parse_date(r.get(date_col, "")) for r in rows] if date_col else []
    dates = [d for d in dates if d]
    return min(dates) if dates else None


# ---------- metrics per source ----------

def ratio(a, b):
    return a / b if a is not None and b not in (None, 0) else None


def shopify_orders(rows: list[dict]) -> tuple[dict[str, dict], dict]:
    """Group line-item rows into orders. Order-level fields come from the first row
    that has them; Shopify leaves them blank on additional line items."""
    orders: dict[str, dict] = {}
    for r in rows:
        key = r.get("name") or r.get("id")
        if not key:
            continue
        o = orders.setdefault(key, {"lines": [], "total": None, "refunded": None,
                                    "discount": None, "email": "", "date": None,
                                    "canceled": False})
        for field, col in (("total", "total"), ("refunded", "refunded amount"),
                           ("discount", "discount amount")):
            if o[field] is None and r.get(col, "") != "":
                o[field] = num(r.get(col))
        o["email"] = o["email"] or r.get("email", "").lower()
        o["date"] = o["date"] or parse_date(r.get("created at", ""))
        o["canceled"] = o["canceled"] or bool(r.get("canceled at"))
        if r.get("lineitem name"):
            qty = num(r.get("lineitem quantity")) or 0
            price = num(r.get("lineitem price")) or 0
            o["lines"].append((r["lineitem name"], qty * price))
    first_seen: dict[str, dt.date] = {}
    for o in orders.values():
        if o["email"] and o["date"]:
            if o["email"] not in first_seen or o["date"] < first_seen[o["email"]]:
                first_seen[o["email"]] = o["date"]
    return orders, first_seen


def shopify_order_metrics(orders: list[dict], first_seen: dict) -> dict:
    live = [o for o in orders if not o["canceled"]]
    revenue = sum(o["total"] or 0 for o in live)
    refunded = sum(o["refunded"] or 0 for o in live)
    new = sum(1 for o in live if o["email"] and first_seen.get(o["email"]) == o["date"])
    known = sum(1 for o in live if o["email"])
    products: dict[str, float] = defaultdict(float)
    for o in live:
        for name, value in o["lines"]:
            products[name] += value
    return {
        "orders": len(live),
        "revenue": revenue,
        "aov": ratio(revenue, len(live)),
        "refunded": refunded,
        "refund_rate": ratio(refunded, revenue),
        "discounts": sum(o["discount"] or 0 for o in live),
        "new_customer_orders": new,
        "returning_customer_orders": known - new,
        "top_products": sorted(products.items(), key=lambda x: -x[1])[:5],
    }


def sum_col(rows: list[dict], col: str | None) -> float | None:
    if not col:
        return None
    values = [num(r.get(col)) for r in rows]
    values = [v for v in values if v is not None]
    return sum(values) if values else None


def generic_metrics(source: str, headers: list[str], rows: list[dict]) -> dict:
    if source == "shopify_sales":
        sales = find(headers, "total sales", "net sales", "gross sales")
        return {"orders": sum_col(rows, "orders"), "revenue": sum_col(rows, sales),
                "returns": sum_col(rows, find(headers, "returns"))}
    if source == "ga4":
        rev = find(headers, "total revenue", "purchase revenue", "revenue")
        conv = find(headers, "key events", "conversions", "ecommerce purchases",
                    "transactions", "purchases")
        sessions = sum_col(rows, "sessions")
        conversions = sum_col(rows, conv)
        return {"sessions": sessions, "revenue": sum_col(rows, rev),
                "key_events": conversions, "key_event_rate": ratio(conversions, sessions)}
    if source == "meta":
        spend = sum_col(rows, find(headers, "amount spent", contains=True))
        value = sum_col(rows, find(headers, "purchases conversion value",
                                   "purchase conversion value", "conversion value",
                                   contains=True))
        purchases = sum_col(rows, find(headers, "purchases", "website purchases", "results"))
        return {"spend": spend, "purchases": purchases, "purchase_value": value,
                "roas": ratio(value, spend), "cpa": ratio(spend, purchases)}
    if source == "klaviyo":
        rev = find(headers, "revenue", "placed order value", "conversion value", contains=True)
        rec = find(headers, "recipients", "delivered", contains=True)
        orders = find(headers, "unique placed order", "placed order", contains=True)
        revenue, recipients = sum_col(rows, rev), sum_col(rows, rec)
        return {"revenue": revenue, "recipients": recipients,
                "placed_orders": sum_col(rows, orders),
                "revenue_per_recipient": ratio(revenue, recipients)}
    if source == "gsc":
        clicks, impressions = sum_col(rows, "clicks"), sum_col(rows, "impressions")
        weighted = [(num(r.get("position")), num(r.get("impressions"))) for r in rows]
        weighted = [(p, i) for p, i in weighted if p is not None and i]
        position = (sum(p * i for p, i in weighted) / sum(i for _, i in weighted)
                    if weighted else None)
        return {"clicks": clicks, "impressions": impressions,
                "ctr": ratio(clicks, impressions), "avg_position": position}
    return {}


def by_dimension(source: str, headers: list[str], rows: list[dict]) -> tuple[str, dict] | None:
    """A breakdown worth showing: GA4 by channel, Klaviyo by flow or campaign."""
    if source == "ga4":
        dim = find(headers, "session default channel group", "default channel group",
                   "first user default channel group", "channel group", contains=True)
        value = find(headers, "total revenue", "purchase revenue", "sessions")
    elif source == "klaviyo":
        dim = find(headers, "flow name", "campaign name", "message name", "flow")
        value = find(headers, "revenue", "placed order value", contains=True)
    else:
        return None
    if not dim or not value:
        return None
    totals: dict[str, float] = defaultdict(float)
    for r in rows:
        totals[r.get(dim) or "(none)"] += num(r.get(value)) or 0
    return f"{dim} by {value}", dict(sorted(totals.items(), key=lambda x: -x[1])[:8])


# ---------- assembling ----------

def combine(parts: list[dict]) -> dict:
    """Add up the additive numbers of several files from one source."""
    out: dict = {}
    for part in parts:
        for key, value in part.items():
            if isinstance(value, (int, float)):
                out[key] = (out.get(key) or 0) + value
            elif key not in out:
                out[key] = value
    return out


def summarize(folder: Path, week_end: dt.date | None = None) -> dict:
    files = []
    for path in sorted(folder.glob("*.csv")):
        headers, rows = read_csv(path)
        source = detect(headers)
        date_col = find(headers, *DATE_COLUMNS.get(source, ()))
        if date_col == "reporting starts" and "reporting ends" in headers and any(
                r.get("reporting starts") != r.get("reporting ends") for r in rows):
            date_col = None  # one row covers a range: can't place it in a week
        files.append({"path": path, "headers": headers, "rows": rows,
                      "source": source, "date_col": date_col})
    if week_end is None:
        dates = [latest_date(f["rows"], f["date_col"]) for f in files]
        dates = [d for d in dates if d]
        week_end = max(dates) if dates else dt.date.today()

    report = {"week_end": week_end, "sources": [], "blended": {}, "notes": []}
    this_week: dict[str, list[dict]] = defaultdict(list)
    for f in files:
        if f["date_col"]:
            bad = sum(1 for r in f["rows"]
                      if r.get(f["date_col"]) and parse_date(r[f["date_col"]]) is None)
            if bad:
                report["notes"].append(
                    f"{f['path'].name}: {bad} rows have a date the script couldn't read and "
                    "were left out. Check the date format.")
    for f in files:
        entry = {"file": f["path"].name, "source": f["source"], "dated": bool(f["date_col"])}
        if f["source"] == "unknown":
            entry["headers"] = f["headers"][:12]
            report["sources"].append(entry)
            continue
        if f["source"] == "shopify_orders":
            orders, first_seen = shopify_orders(f["rows"])
            weeks: dict[int, list] = defaultdict(list)
            for o in orders.values():
                k = week_index(o["date"], week_end) if o["date"] else None
                if k is not None and k <= 4:
                    weeks[k].append(o)
            metric = lambda k: shopify_order_metrics(weeks.get(k, []), first_seen)
            span_start = min((o["date"] for o in orders.values() if o["date"]), default=None)
            entry["note"] = ("revenue is the order Total (with shipping and tax, before "
                             "refunds; canceled orders left out). New vs returning counts "
                             "only orders inside this export; export a longer range for a "
                             "truer split")
        elif f["date_col"]:
            weeks = bucket(f["rows"], f["date_col"], week_end)
            metric = lambda k, f=f, weeks=weeks: generic_metrics(f["source"], f["headers"], weeks.get(k, []))
            span_start = earliest_date(f["rows"], f["date_col"])
        else:
            entry["totals"] = generic_metrics(f["source"], f["headers"], f["rows"])
            breakdown = by_dimension(f["source"], f["headers"], f["rows"])
            if breakdown:
                entry["breakdown"] = breakdown
            report["sources"].append(entry)
            this_week[f["source"]].append(entry["totals"])
            continue
        entry["this"], entry["last"] = metric(0), metric(1)
        has_four = span_start is not None and span_start <= week_end - dt.timedelta(days=34)
        if has_four:
            prior = [metric(k) for k in range(1, 5)]
            entry["avg4"] = {key: (sum(p[key] for p in prior if isinstance(p.get(key), (int, float)))
                                   / 4) for key in prior[0]
                             if all(isinstance(p.get(key), (int, float)) for p in prior)}
        else:
            entry["avg4"] = None
        if f["source"] != "shopify_orders":
            breakdown = by_dimension(f["source"], f["headers"],
                                     bucket(f["rows"], f["date_col"], week_end).get(0, []))
            if breakdown:
                entry["breakdown"] = breakdown
        report["sources"].append(entry)
        this_week[f["source"]].append(entry["this"])

    for source, parts in this_week.items():
        if len(parts) > 1:
            report["notes"].append(
                f"{len(parts)} {source} files are added together in the blended numbers. "
                "Fine for a flow report plus a campaign report; double counted if two "
                "files cover the same data.")
    store = combine(this_week.get("shopify_orders") or this_week.get("shopify_sales") or [])
    store_rev = store.get("revenue")
    meta = combine(this_week.get("meta", []))
    klaviyo = combine(this_week.get("klaviyo", []))
    ga4 = combine(this_week.get("ga4", []))
    b = report["blended"]
    if store.get("orders") is not None and ga4.get("sessions"):
        b["store_conversion_rate"] = store["orders"] / ga4["sessions"]
    if store_rev and meta.get("spend"):
        b["mer"] = store_rev / meta["spend"]
        if store.get("new_customer_orders"):
            b["meta_spend_per_new_customer"] = meta["spend"] / store["new_customer_orders"]
    if store_rev and meta.get("purchase_value") is not None:
        b["meta_claimed_share"] = meta["purchase_value"] / store_rev
    if store_rev and klaviyo.get("revenue") is not None:
        b["email_claimed_share"] = klaviyo["revenue"] / store_rev
    undated = sorted(s["source"] for s in report["sources"]
                     if "totals" in s and s["source"] in ("meta", "klaviyo"))
    if b and undated:
        report["notes"].append(
            f"{', '.join(undated)} export has no date column, so blended numbers assume it "
            "covers this week only. Export it for the same 7 days to be sure.")
    claimed = (meta.get("purchase_value") or 0) + (klaviyo.get("revenue") or 0)
    if store_rev and claimed > store_rev:
        report["notes"].append(
            f"Meta and Klaviyo together claim {claimed:,.0f} against {store_rev:,.0f} "
            "in store revenue: the same orders are credited twice.")
    if store.get("orders") is not None and store["orders"] < SMALL_ORDERS:
        report["notes"].append(
            f"{int(store['orders'])} orders this week: small sample, read changes as noise "
            "unless they repeat next week.")
    return report


# ---------- printing ----------

def fmt(value, key: str = "") -> str:
    if value is None:
        return "n/a"
    if key.endswith("rate") or key.endswith("share") or key == "ctr":
        return f"{value * 100:.1f}%"
    if key in ("roas", "mer"):
        return f"{value:.2f}"
    if key == "avg_position":
        return f"{value:.1f}"
    if isinstance(value, float) and not value.is_integer():
        return f"{value:,.2f}"
    return f"{value:,.0f}"


def change(now, before) -> str:
    if not isinstance(now, (int, float)) or not isinstance(before, (int, float)) or before == 0:
        return "n/a"
    return f"{(now - before) / abs(before) * 100:+.0f}%"


def render(report: dict) -> str:
    end = report["week_end"]
    start = end - dt.timedelta(days=6)
    out = [f"# Week {start} to {end}", ""]
    for s in report["sources"]:
        out.append(f"## {s['source']} ({s['file']})")
        if s["source"] == "unknown":
            out += [f"Not recognized. Headers: {', '.join(s['headers'])}", ""]
            continue
        if "totals" in s:
            out.append("No date column: totals for the whole export, can't split by week.")
            out += [f"- {k}: {fmt(v, k)}" for k, v in s["totals"].items()]
        else:
            out += ["| metric | this week | last week | change | 4-week avg | vs avg |",
                    "|---|---|---|---|---|---|"]
            avg = s.get("avg4")
            for key, value in s["this"].items():
                if key == "top_products":
                    continue
                before = s["last"].get(key)
                a = avg.get(key) if avg else None
                out.append(f"| {key} | {fmt(value, key)} | {fmt(before, key)} | "
                           f"{change(value, before)} | {fmt(a, key)} | {change(value, a)} |")
            if avg is None:
                out.append("4-week average: n/a (needs at least 5 weeks of data in the export)")
            top = s["this"].get("top_products")
            if top:
                out.append("Top products this week: " + "; ".join(f"{n} {v:,.0f}" for n, v in top))
        if s.get("breakdown"):
            label, values = s["breakdown"]
            out.append(f"Breakdown, {label}: " + "; ".join(f"{k} {v:,.0f}" for k, v in values.items()))
        if s.get("note"):
            out.append(f"Note: {s['note']}")
        out.append("")
    if report["blended"]:
        out.append("## Blended (this week)")
        for key, value in report["blended"].items():
            out.append(f"- {key}: {fmt(value, key)}")
        out.append("")
    for note in report["notes"]:
        out.append(f"Note: {note}")
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--week-ending", type=dt.date.fromisoformat, default=None)
    args = parser.parse_args()
    if not args.folder.is_dir():
        print(f"Not a folder: {args.folder}", file=sys.stderr)
        return 2
    if not list(args.folder.glob("*.csv")):
        print(f"No .csv files in {args.folder}", file=sys.stderr)
        return 2
    print(render(summarize(args.folder, args.week_ending)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
