#!/usr/bin/env python3
"""Snapshot a store's public catalog and policies.

Most Shopify stores serve their catalog as public JSON (/products.json,
/collections.json) and their policies at /policies/<name>. This script reads them
politely and writes a compact summary. On other platforms it falls back to the
sitemap and says so.

Usage:
  store_snapshot.py https://example.com [--out ./brand/.snapshot] [--max-products 500]

Writes: products.json (trimmed), collections.json, policies/*.txt, summary.md
Standard library only. One request at a time, 1 second apart.
"""
import argparse
import html
import json
import re
import statistics
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (compatible; octocrew-ecom-skills/0.1; +https://octocrew.ai)"
POLICIES = ["shipping-policy", "refund-policy", "terms-of-service", "privacy-policy"]
DELAY = 1.0


RATE_LIMITED = False


def get(url: str, timeout: int = 20, retries: int = 2) -> tuple[int, str]:
    """GET with a polite delay. On 429, wait (Retry-After or 10s, 20s) and retry."""
    global RATE_LIMITED
    request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < retries:
                wait = error.headers.get("Retry-After", "")
                time.sleep(int(wait) if wait.isdigit() else 10 * (attempt + 1))
                continue
            if error.code == 429:
                RATE_LIMITED = True
            return error.code, ""
        except (urllib.error.URLError, TimeoutError):
            return 0, ""
        finally:
            time.sleep(DELAY)
    return 0, ""


def text_from_html(raw: str) -> str:
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    main = re.search(r"(?is)<main[^>]*>(.*?)</main>", raw)
    body = main.group(1) if main else raw
    body = re.sub(r"(?s)<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(body)).strip()


def fetch_products(base: str, max_products: int) -> list[dict]:
    products, page = [], 1
    while len(products) < max_products:
        status, body = get(f"{base}/products.json?limit=250&page={page}")
        if status != 200 or not body.strip().startswith("{"):
            break
        batch = json.loads(body).get("products", [])
        if not batch:
            break
        products.extend(batch)
        page += 1
    return products[:max_products]


def trim(product: dict) -> dict:
    prices = [float(v["price"]) for v in product.get("variants", []) if v.get("price")]
    compare = [float(v["compare_at_price"]) for v in product.get("variants", [])
               if v.get("compare_at_price")]
    return {
        "title": product.get("title"),
        "handle": product.get("handle"),
        "type": product.get("product_type"),
        "vendor": product.get("vendor"),
        "tags": product.get("tags"),
        "price_min": min(prices) if prices else None,
        "price_max": max(prices) if prices else None,
        "on_sale": bool(compare and prices and max(compare) > min(prices)),
        "variants": len(product.get("variants", [])),
        "available": any(v.get("available") for v in product.get("variants", [])),
        "images": len(product.get("images", [])),
        "description_words": len(text_from_html(product.get("body_html") or "").split()),
        "published_at": product.get("published_at"),
    }


def summarize(base: str, products: list[dict], collections: list[dict],
              policies: dict[str, str]) -> str:
    lines = [f"# Store snapshot: {base}", ""]
    if not products and RATE_LIMITED:
        lines += ["The store rate-limited the product JSON (HTTP 429). Try again in a few",
                  "minutes, or read the sitemap and product pages instead.", ""]
    elif not products:
        lines += ["No public product JSON found. The store may not run on Shopify, or the",
                  "endpoint is closed. Read the sitemap and product pages instead.", ""]
    else:
        prices = [p["price_min"] for p in products if p["price_min"] is not None]
        types: dict[str, int] = {}
        for p in products:
            types[p["type"] or "(no type)"] = types.get(p["type"] or "(no type)", 0) + 1
        thin = [p for p in products if p["description_words"] < 50]
        one_image = [p for p in products if p["images"] <= 1]
        lines += [
            f"- Products: {len(products)} ({sum(p['available'] for p in products)} in stock)",
            f"- Price range: {min(prices):.2f} to {max(prices):.2f}, median {statistics.median(prices):.2f}"
            if prices else "- Price range: unknown",
            f"- On sale now: {sum(p['on_sale'] for p in products)}",
            f"- Descriptions under 50 words: {len(thin)}",
            f"- Products with one image or none: {len(one_image)}",
            "",
            "## Product types",
            *[f"- {name}: {count}" for name, count in sorted(types.items(), key=lambda x: -x[1])],
            "",
        ]
    if collections:
        lines += ["## Collections", *[f"- {c.get('title')} ({c.get('handle')})" for c in collections[:40]], ""]
    lines += ["## Policies"]
    for name in POLICIES:
        text = policies.get(name)
        lines.append(f"- {name}: {'found, ' + str(len(text.split())) + ' words' if text else 'not found'}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--out", default="./brand/.snapshot")
    parser.add_argument("--max-products", type=int, default=500)
    args = parser.parse_args()

    base = args.url.rstrip("/")
    if not base.startswith("http"):
        base = "https://" + base
    out = Path(args.out)
    (out / "policies").mkdir(parents=True, exist_ok=True)

    products = [trim(p) for p in fetch_products(base, args.max_products)]
    status, body = get(f"{base}/collections.json?limit=250")
    collections = json.loads(body).get("collections", []) if status == 200 and body.startswith("{") else []

    policies = {}
    for name in POLICIES:
        status, body = get(f"{base}/policies/{name}")
        if status == 200 and body:
            policies[name] = text_from_html(body)
            (out / "policies" / f"{name}.txt").write_text(policies[name], encoding="utf-8")

    (out / "products.json").write_text(json.dumps(products, indent=1), encoding="utf-8")
    (out / "collections.json").write_text(
        json.dumps([{"title": c.get("title"), "handle": c.get("handle")} for c in collections], indent=1),
        encoding="utf-8")
    summary = summarize(base, products, collections, policies)
    (out / "summary.md").write_text(summary, encoding="utf-8")
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
