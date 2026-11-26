#!/usr/bin/env python3
"""Mine Google autocomplete for what shoppers type around a product or category.

For each seed it asks the public suggest endpoint for the seed alone, the seed plus each
letter a-z, the seed plus buying modifiers ("for", "vs", "with" ...), and question
words in front of the seed ("how to", "best", "is" ...). It tags each suggestion with a
rough intent and, if you pass a Search Console export, marks the ones the store already
gets impressions for.

Autocomplete shows what people type, not how many. Treat it as a list of real phrasings,
never as search volume.

Usage:
  suggest.py "linen sheets" "linen duvet cover"
  suggest.py "whole bean coffee" --hl en --gl us --quick
  suggest.py "linen sheets" --gsc ./Queries.csv --csv ./campaigns/seo/suggest.csv

The endpoint is public but unofficial: Google can change or rate-limit it. Standard
library only. One request a second; --quick asks about 25 questions per seed instead
of about 50.
"""
import argparse
import csv
import json
import re
import string
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; octocrew-ecom-skills/0.1; +https://octocrew.ai)"
ENDPOINT = "https://suggestqueries.google.com/complete/search"
DELAY = 1.0

AFTER = ["for", "vs", "with", "without", "or", "near", "gift", "brands", "review",
         "how to", "worth it", "price"]
BEFORE = ["best", "how to", "how to clean", "how long", "what is", "which", "why",
          "is", "are", "can you", "do", "cheap", "organic"]
QUICK_AFTER = ["for", "vs", "with", "gift", "review"]
QUICK_BEFORE = ["best", "how to", "what is", "which", "is", "can you"]

# Order matters: the first pattern that matches wins.
INTENTS = [
    ("comparison", r"\b(vs\.?|versus|or|compared|difference|alternative)\b"),
    ("gift", r"\b(gift|gifts|present|for (him|her|dad|mom|mum|men|women|kids))\b"),
    ("best-for", r"\b(best|top)\b"),
    ("care-and-use", r"\b(how to|how do|how long|how much|clean|wash|care|storing|brew|grind|iron|dry|shrink|last)\b"),
    ("question", r"^(what|which|why|is|are|can|do|does|should|when|where)\b"),
    ("use-case", r"\b(for|with|without)\b"),
    ("buying", r"\b(buy|price|cheap|sale|deal|discount|near me|shop|online|subscription|brands?|review|worth)\b"),
]


def suggest(query: str, hl: str, gl: str) -> list[str]:
    params = urllib.parse.urlencode({"client": "firefox", "q": query, "hl": hl, "gl": gl,
                                     "ie": "utf-8", "oe": "utf-8"})
    request = urllib.request.Request(f"{ENDPOINT}?{params}", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8", errors="replace"))
            return [s for s in data[1] if isinstance(s, str)] if len(data) > 1 else []
    except urllib.error.HTTPError as error:
        if error.code == 429:
            print("Rate-limited by Google; stopping early with what we have.", file=sys.stderr)
            raise
        return []
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError):
        return []
    finally:
        time.sleep(DELAY)


def queries_for(seed: str, quick: bool) -> list[tuple[str, str]]:
    after = QUICK_AFTER if quick else AFTER
    before = QUICK_BEFORE if quick else BEFORE
    letters = string.ascii_lowercase[:12] if quick else string.ascii_lowercase
    out = [("seed", seed)]
    out += [(f"+{m}", f"{seed} {m}") for m in after]
    out += [(f"{m}+", f"{m} {seed}") for m in before]
    out += [(f"+{c}", f"{seed} {c}") for c in letters]
    return out


def intent(phrase: str) -> str:
    lowered = phrase.lower()
    for name, pattern in INTENTS:
        if re.search(pattern, lowered):
            return name
    return "other"


def gsc_queries(path: str) -> dict[str, int]:
    """Read a Search Console 'Queries' export (CSV). Returns {query: impressions}."""
    found = {}
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = [h.strip().lower() for h in next(reader, [])]
        q_col = next((i for i, h in enumerate(header) if "quer" in h), 0)
        i_col = next((i for i, h in enumerate(header) if "impression" in h), None)
        for row in reader:
            if len(row) > q_col:
                value = row[i_col].replace(",", "") if i_col is not None and len(row) > i_col else "0"
                found[row[q_col].strip().lower()] = int(float(value or 0))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("seeds", nargs="+")
    parser.add_argument("--hl", default="en", help="interface language (default en)")
    parser.add_argument("--gl", default="us", help="country (default us)")
    parser.add_argument("--quick", action="store_true", help="fewer requests per seed")
    parser.add_argument("--gsc", help="Search Console Queries.csv to mark known queries")
    parser.add_argument("--csv", help="write results to this CSV path")
    args = parser.parse_args()

    known = gsc_queries(args.gsc) if args.gsc else {}
    rows: dict[str, dict] = {}
    try:
        for seed in args.seeds:
            for source, query in queries_for(seed.strip(), args.quick):
                for phrase in suggest(query, args.hl, args.gl):
                    key = phrase.strip().lower()
                    if key == seed.lower() or key in rows:
                        continue
                    rows[key] = {"phrase": phrase.strip(), "seed": seed, "from": source,
                                 "intent": intent(key), "gsc_impressions": known.get(key, "")}
    except urllib.error.HTTPError:
        pass

    ordered = sorted(rows.values(), key=lambda r: (r["intent"], r["seed"], r["phrase"]))
    print(f"# Autocomplete: {', '.join(args.seeds)} (hl={args.hl}, gl={args.gl})")
    print(f"{len(ordered)} unique suggestions. Phrasings, not volumes.\n")
    current = None
    for row in ordered:
        if row["intent"] != current:
            current = row["intent"]
            print(f"\n## {current}")
        mark = f"  [GSC: {row['gsc_impressions']} impressions]" if row["gsc_impressions"] != "" else ""
        print(f"- {row['phrase']}{mark}")

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["phrase", "intent", "seed", "from", "gsc_impressions"])
            writer.writeheader()
            writer.writerows(ordered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
