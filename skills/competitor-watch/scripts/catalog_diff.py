#!/usr/bin/env python3
"""Compare two catalog snapshots of the same store and print what changed.

Reads the trimmed products.json that start-here's store_snapshot.py writes (a list of
products with title, handle, price_min, price_max, on_sale, available). Reports new
and removed products, price changes, sales starting or ending, and stock changes.

Usage:
  catalog_diff.py <old products.json> <new products.json> [--min-change 0.01]
                  [--match "coffee,beans"]

--match keeps only products whose title, type or handle contains one of the words,
so a competitor's merch and gift cards don't bury the coffee prices.
Standard library only.
"""
import argparse
import json
import sys
from pathlib import Path


def load(path: str) -> dict[str, dict]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):  # raw /products.json saved by hand
        data = [from_raw(p) for p in data.get("products", [])]
    return {p.get("handle") or p.get("title"): p for p in data}


def from_raw(product: dict) -> dict:
    """Reduce a raw Shopify product to the fields the snapshot keeps."""
    variants = product.get("variants", [])
    prices = [float(v["price"]) for v in variants if v.get("price")]
    compare = [float(v["compare_at_price"]) for v in variants if v.get("compare_at_price")]
    return {
        "title": product.get("title"),
        "handle": product.get("handle"),
        "type": product.get("product_type"),
        "price_min": min(prices) if prices else None,
        "price_max": max(prices) if prices else None,
        "on_sale": bool(compare and prices and max(compare) > min(prices)),
        "available": any(v.get("available") for v in variants),
    }


def keep(product: dict, words: list[str]) -> bool:
    if not words:
        return True
    hay = " ".join(str(product.get(k) or "") for k in ("title", "type", "handle")).lower()
    return any(w in hay for w in words)


def money(value) -> str:
    return "?" if value is None else f"{float(value):.2f}"


def price_range(p: dict) -> str:
    low, high = p.get("price_min"), p.get("price_max")
    return money(low) if low == high else f"{money(low)}-{money(high)}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--min-change", type=float, default=0.01,
                        help="ignore price moves smaller than this (currency units)")
    parser.add_argument("--match", default="")
    args = parser.parse_args()

    words = [w.strip().lower() for w in args.match.split(",") if w.strip()]
    old = {k: v for k, v in load(args.old).items() if keep(v, words)}
    new = {k: v for k, v in load(args.new).items() if keep(v, words)}

    added = [new[k] for k in new.keys() - old.keys()]
    removed = [old[k] for k in old.keys() - new.keys()]
    price, sale_on, sale_off, stock = [], [], [], []
    for key in old.keys() & new.keys():
        a, b = old[key], new[key]
        moved = any(
            a.get(f) is not None and b.get(f) is not None
            and abs(float(a[f]) - float(b[f])) >= args.min_change
            for f in ("price_min", "price_max"))
        if moved:
            price.append((b, price_range(a), price_range(b)))
        if not a.get("on_sale") and b.get("on_sale"):
            sale_on.append(b)
        if a.get("on_sale") and not b.get("on_sale"):
            sale_off.append(b)
        if a.get("available") != b.get("available"):
            stock.append((b, "back in stock" if b.get("available") else "sold out"))

    out = [f"# Catalog changes: {Path(args.old).parent.name} -> {Path(args.new).parent.name}",
           f"Products compared: {len(old)} before, {len(new)} now"
           + (f" (filter: {', '.join(words)})" if words else ""), ""]

    def block(title, items, line):
        out.append(f"## {title} ({len(items)})")
        out.extend(line(i) for i in sorted(items, key=lambda x: str((x[0] if isinstance(x, tuple) else x).get("title"))))
        out.append("")

    block("New products", added, lambda p: f"- {p.get('title')}: {price_range(p)}")
    block("Removed products", removed, lambda p: f"- {p.get('title')}: was {price_range(p)}")
    block("Price changes", price, lambda t: f"- {t[0].get('title')}: {t[1]} -> {t[2]}")
    block("Sale started (compare-at price now above price)", sale_on,
          lambda p: f"- {p.get('title')}: {price_range(p)}")
    block("Sale ended", sale_off, lambda p: f"- {p.get('title')}: {price_range(p)}")
    block("Stock changes", stock, lambda t: f"- {t[0].get('title')}: {t[1]}")

    if not any((added, removed, price, sale_on, sale_off, stock)):
        out.append("No changes.")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
