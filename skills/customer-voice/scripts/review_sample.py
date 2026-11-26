#!/usr/bin/env python3
"""Read a review-app CSV export and print what a person should read first.

Meant for review-app exports (Judge.me, Okendo, Yotpo, Loox and similar). It guesses
the rating, body, title, date and product columns from the headers; check the
"Columns used" line, and pass --body, --rating, --date, --title or --product to override
a wrong guess. Prints counts,
the rating spread, reviews per product, phrases customers repeat, and a reading
sample: every 1-3 star review (up to a cap), the longest 4-5 star ones, and the most
recent. Quotes are printed exactly as written.

Usage:
  review_sample.py export.csv [--per-group 25] [--only "guji"] [--out sample.md]
                   [--body "Review Content"] [--rating "Review Score"] ...

Standard library only.
"""
import argparse
import collections
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

GUESSES = {
    "rating": ["rating", "review_score", "score", "stars", "review_rating"],
    "body": ["body", "review_content", "content", "review_body", "review", "text", "comment"],
    "title": ["title", "review_title", "headline"],
    "date": ["review_date", "created_at", "date", "submitted_at", "published_at", "created"],
    "product": ["product_title", "product_name", "product", "product_handle", "handle", "sku"],
}

STOP = set("""a an the and or but if to of in on for with at by from this that these those
it its it's is was were be been are i i'm im my me we our you your they them he she
so very just really too not no do did does have has had get got as can will would
one all also than then there their what which when who out up down about more much
""".split())


def norm(header: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", header.lower()).strip("_")


# Header words that disqualify a column for a role in the loose pass, so "review"
# never lands on review_date or reviewer_name.
EXCLUDE = {
    "rating": ["count", "id"],
    "body": ["date", "name", "email", "id", "title", "url", "reply", "status", "source", "ip"],
    "title": ["product", "id"],
    "date": ["reply", "updated"],
    "product": ["image", "url"],
}


def pick(headers: list[str], role: str) -> str | None:
    normed = {norm(h): h for h in headers}
    for guess in GUESSES[role]:
        if guess in normed:
            return normed[guess]
    for guess in GUESSES[role]:
        for key, original in normed.items():
            parts = key.split("_")
            if guess in parts and not any(x in parts for x in EXCLUDE[role]):
                return original
    return None


def parse_date(raw: str) -> datetime | None:
    """Accept ISO dates (with or without time) and US-style m/d/Y."""
    raw = (raw or "").strip()
    match = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})", raw)
    if match:
        year, month, day = map(int, match.groups())
    else:
        match = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", raw)
        if not match:
            return None
        month, day, year = map(int, match.groups())
    try:
        return datetime(year, month, day)
    except ValueError:
        return None


def rating_of(raw: str) -> float | None:
    match = re.search(r"\d+(\.\d+)?", raw or "")
    return float(match.group()) if match else None


def phrases(texts: list[str], n: int, top: int) -> list[tuple[str, int]]:
    counts = collections.Counter()
    for text in texts:
        words = re.findall(r"[a-z']+", text.lower())
        seen = set()
        for i in range(len(words) - n + 1):
            gram = words[i:i + n]
            if gram[0] in STOP or gram[-1] in STOP:
                continue
            seen.add(" ".join(gram))
        counts.update(seen)  # count each phrase once per review
    return [(p, c) for p, c in counts.most_common(top) if c >= 3]


def fmt(row: dict, cols: dict) -> str:
    rating = row.get(cols["rating"], "") if cols["rating"] else ""
    date = row.get(cols["date"], "") if cols["date"] else ""
    product = row.get(cols["product"], "") if cols["product"] else ""
    title = row.get(cols["title"], "").strip() if cols["title"] else ""
    body = row.get(cols["body"], "").strip().replace("\n", " ")
    head = " · ".join(x for x in (f"{rating}★" if rating else "", date[:10], product) if x)
    quote = f"**{title}** " if title else ""
    return f"- [{head}] {quote}\"{body}\""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv")
    parser.add_argument("--per-group", type=int, default=25)
    parser.add_argument("--only", help="only rows whose product column contains this")
    parser.add_argument("--out")
    for role in GUESSES:
        parser.add_argument(f"--{role}", help=f"column name to use for {role}")
    args = parser.parse_args()

    with open(args.csv, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        rows = list(reader)
    cols = {role: getattr(args, role) or pick(headers, role) for role in GUESSES}
    for role, col in cols.items():
        if col and col not in headers:
            sys.exit(f"No column '{col}' for {role}. Headers: {headers}")
    if not cols["body"]:
        sys.exit(f"Could not find a review text column. Headers: {headers}")
    if args.only and cols["product"]:
        rows = [r for r in rows if args.only.lower() in r.get(cols["product"], "").lower()]
    rows = [r for r in rows if r.get(cols["body"], "").strip()]

    out = [f"# Review sample from {Path(args.csv).name}", ""]
    out.append("Columns used: " + ", ".join(f"{k}={v}" for k, v in cols.items()))
    out.append(f"Reviews with text: {len(rows)}")

    ratings = [rating_of(r.get(cols["rating"], "")) for r in rows] if cols["rating"] else []
    ratings = [x for x in ratings if x is not None]
    if ratings:
        spread = collections.Counter(round(x) for x in ratings)
        out.append(f"Average rating: {sum(ratings) / len(ratings):.2f}")
        out.append("Spread: " + ", ".join(f"{s}★ {spread.get(s, 0)}" for s in range(5, 0, -1)))
    dates = [parse_date(r.get(cols["date"], "")) for r in rows] if cols["date"] else []
    dates = [d for d in dates if d]
    if dates:
        out.append(f"Dates: {min(dates):%Y-%m-%d} to {max(dates):%Y-%m-%d}")
    if cols["product"]:
        per = collections.Counter(r.get(cols["product"], "").strip() for r in rows)
        out += ["", "## Reviews per product (top 10)"]
        out += [f"- {name or '(none)'}: {count}" for name, count in per.most_common(10)]

    texts = [r.get(cols["body"], "") for r in rows]
    out += ["", "## Phrases repeated across reviews (counted once per review, min 3)"]
    for n in (2, 3):
        found = phrases(texts, n, 15)
        out.append(f"- {n}-word: " + ("; ".join(f"\"{p}\" {c}" for p, c in found) or "none"))

    def rating(r):
        return rating_of(r.get(cols["rating"], "")) if cols["rating"] else None

    def when(r):
        return parse_date(r.get(cols["date"], "")) if cols["date"] else None

    low = [r for r in rows if (rating(r) or 5) <= 3]
    high = [r for r in rows if (rating(r) or 0) >= 4]
    high.sort(key=lambda r: len(r.get(cols["body"], "")), reverse=True)
    recent = sorted((r for r in rows if when(r)), key=when, reverse=True)

    cap = args.per_group
    out += ["", f"## 1-3 star ({len(low)} total, showing up to {cap})"]
    out += [fmt(r, cols) for r in low[:cap]]
    out += ["", f"## Longest 4-5 star (showing {min(cap, len(high))} of {len(high)})"]
    out += [fmt(r, cols) for r in high[:cap]]
    out += ["", f"## Most recent (showing {min(cap, len(recent))})"]
    out += [fmt(r, cols) for r in recent[:cap]]

    text = "\n".join(out) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
