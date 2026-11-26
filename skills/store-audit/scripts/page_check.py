#!/usr/bin/env python3
"""Check the pages of a store for the basics a buyer and a crawler need.

For each URL it reports: title, meta description, H1, JSON-LD types, which Product
fields are present or missing, canonical, robots meta and X-Robots-Tag, whether the
HTML mentions price, shipping, returns and reviews, image count, and word count. It
also reads robots.txt and says what each search and AI crawler may fetch. PageSpeed
Insights is optional.

It reads the HTML the server sends. Text that a script adds later in the browser is not
seen, so a "missing" here means "missing from the HTML", and a person should confirm it
on a phone before calling it a fault.

Usage:
  page_check.py https://shop.example                      homepage + 5 product pages
  page_check.py https://shop.example --products 10
  page_check.py https://shop.example/products/a https://shop.example/products/b --products 0
  page_check.py https://shop.example --pagespeed --json ./campaigns/store-audit-2026-11-26/page-check.json

Keys: PAGESPEED_API_KEY (optional; read from the environment, never printed).
Standard library only. One request at a time, 1 second apart.
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; octocrew-ecom-skills/0.1; +https://octocrew.ai)"
DELAY = 1.0

# Crawlers worth naming for a store. Keep in step with references/access-and-speed-facts.md.
CRAWLERS = {
    "Googlebot": "Google Search, including AI Overviews and AI Mode",
    "Google-Extended": "Gemini training and grounding (not Google Search)",
    "Bingbot": "Bing and Copilot search",
    "OAI-SearchBot": "ChatGPT search answers",
    "GPTBot": "OpenAI model training",
    "ChatGPT-User": "ChatGPT fetching a page a person asked about",
    "PerplexityBot": "Perplexity search answers",
    "Claude-SearchBot": "Claude search results",
    "ClaudeBot": "Anthropic model training",
    "CCBot": "Common Crawl dataset",
}

PRODUCT_FIELDS = ["name", "image", "description", "brand", "sku", "gtin", "offers",
                  "offers.price", "offers.priceCurrency", "offers.availability",
                  "offers.shippingDetails", "offers.hasMerchantReturnPolicy",
                  "aggregateRating", "review"]
REQUIRED_FOR_MERCHANT_LISTING = ["name", "image", "offers", "offers.price",
                                 "offers.priceCurrency"]

SIGNALS = {
    "price": r"(?:[$£€¥]|\b(?:usd|eur|gbp|cad|aud)\b)\s?\d",
    "shipping": r"\b(?:shipping|delivery|delivered|dispatch(?:ed|es)?|ships)\b",
    "returns": r"\b(?:returns?|refunds?|exchanges?|money[- ]back)\b",
    "reviews": r"\b(?:reviews?|rated|ratings?|stars?)\b",
}


# ---------------------------------------------------------------- fetching

def fetch(url: str, timeout: int = 20) -> tuple[int, dict, str]:
    """Return (status, lowercased headers, body). Status 0 means no answer."""
    request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            headers = {k.lower(): v for k, v in response.headers.items()}
            charset = response.headers.get_content_charset() or "utf-8"
            return response.status, headers, response.read().decode(charset, errors="replace")
    except urllib.error.HTTPError as error:
        return error.code, {k.lower(): v for k, v in (error.headers or {}).items()}, ""
    except (urllib.error.URLError, TimeoutError, ValueError):
        return 0, {}, ""
    finally:
        time.sleep(DELAY)


# ---------------------------------------------------------------- HTML parsing

class _PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.h1, self.jsonld_raw = "", [], []
        self.meta, self.links, self.images, self.images_no_alt = {}, [], 0, 0
        self._in = None
        self._buffer = []
        self._skip_depth = 0
        self._main_depth = 0
        self.text_parts, self.main_parts = [], []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag in ("script", "style", "noscript", "template"):
            if tag == "script" and "ld+json" in a.get("type", "").lower():
                self._in, self._buffer = "jsonld", []
            else:
                self._skip_depth += 1
            return
        if tag == "main":
            self._main_depth += 1
        if tag == "title" and not self.title:
            self._in, self._buffer = "title", []
        elif tag == "h1":
            self._in, self._buffer = "h1", []
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta.setdefault(key, a.get("content", "").strip())
        elif tag == "link":
            self.links.append(a)
        elif tag == "img":
            self.images += 1
            if not a.get("alt", "").strip():
                self.images_no_alt += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template"):
            if self._in == "jsonld" and tag == "script":
                self.jsonld_raw.append("".join(self._buffer))
                self._in = None
            elif self._skip_depth:
                self._skip_depth -= 1
            return
        if tag == "main" and self._main_depth:
            self._main_depth -= 1
        if self._in == "title" and tag == "title":
            self.title = " ".join("".join(self._buffer).split())
            self._in = None
        elif self._in == "h1" and tag == "h1":
            self.h1.append(" ".join("".join(self._buffer).split()))
            self._in = None

    def handle_data(self, data):
        if self._in in ("title", "h1", "jsonld"):
            self._buffer.append(data)
        if self._skip_depth == 0 and self._in != "jsonld" and self._in != "title":
            self.text_parts.append(data)
            if self._main_depth:
                self.main_parts.append(data)


def _types(node) -> list[str]:
    value = node.get("@type", []) if isinstance(node, dict) else []
    return [value] if isinstance(value, str) else [str(v) for v in value]


def jsonld_nodes(raw_blocks: list[str]) -> tuple[list[dict], int]:
    """Flatten every JSON-LD block (lists and @graph) into top-level nodes, in document
    order. Nested nodes (offers, variants) stay inside their parent. Returns (nodes, bad blocks)."""
    nodes, bad = [], 0

    def walk(item):
        if isinstance(item, list):
            for entry in item:
                walk(entry)
        elif isinstance(item, dict):
            if "@type" in item:
                nodes.append(item)
            if "@graph" in item:
                walk(item["@graph"])

    for raw in raw_blocks:
        try:
            walk(json.loads(html.unescape(raw.strip()) or "null"))
        except json.JSONDecodeError:
            bad += 1
    return nodes, bad


def product_fields(product: dict) -> dict:
    """Which of PRODUCT_FIELDS a Product node carries."""
    def has(value):
        return value not in (None, "", [], {})

    found = {}
    for field in ("name", "image", "description", "brand", "sku", "aggregateRating", "review"):
        found[field] = has(product.get(field))
    found["gtin"] = any(has(product.get(k)) for k in
                        ("gtin", "gtin8", "gtin12", "gtin13", "gtin14", "isbn"))
    def as_list(value):
        items = value if isinstance(value, list) else [value]
        return [item for item in items if isinstance(item, dict)]

    offer_list = as_list(product.get("offers"))
    if not offer_list:  # ProductGroup: offers live on the variants
        for variant in as_list(product.get("hasVariant")):
            offer_list += as_list(variant.get("offers"))
    found["offers"] = bool(offer_list)
    found["offers.aggregate"] = any("AggregateOffer" in _types(o) for o in offer_list)

    def any_offer(*keys):
        for offer in offer_list:
            spec = offer.get("priceSpecification") or {}
            spec = spec[0] if isinstance(spec, list) and spec else spec
            spec = spec if isinstance(spec, dict) else {}
            for key in keys:
                if has(offer.get(key)) or has(spec.get(key)):
                    return True
        return False

    found["offers.price"] = any_offer("price", "lowPrice")
    found["offers.priceCurrency"] = any_offer("priceCurrency")
    found["offers.availability"] = any_offer("availability")
    found["offers.shippingDetails"] = any_offer("shippingDetails")
    found["offers.hasMerchantReturnPolicy"] = any_offer("hasMerchantReturnPolicy")
    return found


def visible_text(parser: _PageParser, main_only: bool = False) -> str:
    parts = parser.main_parts if main_only else parser.text_parts
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def signal_positions(text: str) -> dict:
    """For each buying signal, the share of the way into the text where it first appears
    (0.0 = first word), or None when absent. Text order is not screen order."""
    lowered = text.lower()
    out = {}
    for name, pattern in SIGNALS.items():
        match = re.search(pattern, lowered)
        out[name] = round(match.start() / max(len(lowered), 1), 2) if match else None
    return out


def parse_page(raw_html: str, headers: dict | None = None) -> dict:
    """Everything the audit needs from one page. Pure: no network."""
    parser = _PageParser()
    parser.feed(raw_html)
    parser.close()
    headers = headers or {}
    nodes, bad_blocks = jsonld_nodes(parser.jsonld_raw)
    types = sorted({t for n in nodes for t in _types(n)})
    products = [n for n in nodes if "Product" in _types(n) or "ProductGroup" in _types(n)]
    fields = product_fields(products[0]) if products else {}
    canonical = next((l.get("href", "") for l in parser.links
                      if "canonical" in l.get("rel", "").lower().split()), "")
    text = visible_text(parser)
    main_text = visible_text(parser, main_only=True)
    # Menus, footers and announcement bars repeat on every page; read <main> when it has
    # real content, so word counts and buying signals describe this page.
    use_main = len(main_text.split()) >= 30
    body_text = main_text if use_main else text
    robots_meta = ", ".join(v for k, v in parser.meta.items() if k in ("robots", "googlebot"))
    x_robots = headers.get("x-robots-tag", "")
    return {
        "title": parser.title,
        "title_chars": len(parser.title),
        "meta_description": parser.meta.get("description", ""),
        "h1": parser.h1,
        "jsonld_types": types,
        "jsonld_bad_blocks": bad_blocks,
        "product_schema": bool(products),
        "product_nodes": len(products),
        "product_fields": fields,
        "product_missing": [f for f in PRODUCT_FIELDS if products and not fields.get(f)],
        "merchant_listing_ready": bool(products) and all(fields.get(f) for f in REQUIRED_FOR_MERCHANT_LISTING)
                                  and not fields.get("offers.aggregate"),
        "canonical": canonical,
        "robots_meta": robots_meta,
        "x_robots_tag": x_robots,
        "noindex": "noindex" in (robots_meta + " " + x_robots).lower(),
        "og_title": parser.meta.get("og:title", ""),
        "text_scope": "main" if use_main else "whole page",
        "signals": signal_positions(body_text),
        "images": parser.images,
        "images_no_alt": parser.images_no_alt,
        "words": len(body_text.split()),
        "words_whole_page": len(text.split()),
    }


# ---------------------------------------------------------------- robots.txt

def parse_robots(text: str) -> tuple[dict[str, list[tuple[str, str]]], list[str]]:
    """Return ({agent lowercased: [(allow|disallow, path)]}, sitemap URLs).
    Consecutive user-agent lines share one group; repeated groups for an agent merge."""
    groups: dict[str, list[tuple[str, str]]] = {}
    sitemaps, current, last_was_agent = [], [], False
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        field, value = (part.strip() for part in line.split(":", 1))
        field = field.lower()
        if field == "user-agent":
            if not last_was_agent:
                current = []
            current.append(value.lower())
            groups.setdefault(value.lower(), [])
            last_was_agent = True
        elif field in ("allow", "disallow"):
            for agent in current:
                groups[agent].append((field, value))
            last_was_agent = False
        elif field == "sitemap":
            sitemaps.append(value)
        else:
            last_was_agent = False
    return groups, sitemaps


def _rule_matches(rule_path: str, path: str) -> bool:
    pattern = re.escape(rule_path).replace(r"\*", ".*")
    if pattern.endswith(r"\$"):
        pattern = pattern[:-2] + "$"
    return re.match(pattern, path) is not None


def allowed(groups: dict, agent: str, path: str) -> tuple[bool, str]:
    """Google's reading: the named group wins over '*' (never combined); the longest
    matching rule wins; on a tie, allow wins; an empty Disallow allows everything."""
    key = agent.lower()
    group_name = key if key in groups else "*" if "*" in groups else None
    if group_name is None:
        return True, "no group"
    best = None
    for kind, rule_path in groups[group_name]:
        if not rule_path or not _rule_matches(rule_path, path):
            continue
        rank = (len(rule_path), kind == "allow")
        if best is None or rank > best[0]:
            best = (rank, kind)
    return (best is None or best[1] == "allow"), group_name


def crawler_report(robots_txt: str, sample_paths: list[str]) -> dict:
    groups, _ = parse_robots(robots_txt)
    report = {}
    for bot in CRAWLERS:
        results = {p: allowed(groups, bot, p) for p in sample_paths}
        report[bot] = {
            "group": next(iter(results.values()))[1] if results else "",
            "blocked_paths": [p for p, (ok, _) in results.items() if not ok],
        }
    return report


# ---------------------------------------------------------------- sitemaps

def sitemap_locs(xml_text: str) -> list[str]:
    return [html.unescape(u.strip()) for u in re.findall(r"<loc>\s*(.*?)\s*</loc>", xml_text, re.S)]


def find_product_urls(base: str, sitemaps: list[str], limit: int) -> list[str]:
    queue = list(sitemaps) or [f"{base}/sitemap.xml"]
    seen, products, fetched = set(), [], 0
    while queue and len(products) < limit and fetched < 8:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        status, _, body = fetch(url)
        fetched += 1
        if status != 200:
            continue
        locs = sitemap_locs(body)
        if "<sitemapindex" in body:
            # product sitemaps first (Shopify: sitemap_products_1.xml)
            queue = sorted(locs, key=lambda u: "product" not in u.lower()) + queue
            continue
        products += [u for u in locs if re.search(r"/products?/", u) and u not in products]
    return products[:limit]


# ---------------------------------------------------------------- PageSpeed

def parse_pagespeed(data: dict) -> dict:
    """Pull field (real Chrome users, p75) and lab numbers out of a PageSpeed v5 response."""
    experience = data.get("loadingExperience") or {}
    field = experience.get("metrics") or {}
    lighthouse = data.get("lighthouseResult") or {}
    audits = lighthouse.get("audits") or {}
    score = ((lighthouse.get("categories") or {}).get("performance") or {}).get("score")

    def p75(name):
        return (field.get(name) or {}).get("percentile")

    return {
        "measured": True,
        "field_lcp_ms": p75("LARGEST_CONTENTFUL_PAINT_MS"),
        "field_inp_ms": p75("INTERACTION_TO_NEXT_PAINT"),
        "field_cls_x100": p75("CUMULATIVE_LAYOUT_SHIFT_SCORE"),
        "field_overall": experience.get("overall_category"),
        "lab_score": round(score * 100) if isinstance(score, (int, float)) else None,
        "lab_lcp": (audits.get("largest-contentful-paint") or {}).get("displayValue"),
        "lab_cls": (audits.get("cumulative-layout-shift") or {}).get("displayValue"),
    }


def pagespeed(url: str) -> dict:
    params = {"url": url, "strategy": "mobile", "category": "performance"}
    key = os.environ.get("PAGESPEED_API_KEY")
    if key:
        params["key"] = key
    endpoint = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + urllib.parse.urlencode(params)
    status, _, body = fetch(endpoint, timeout=90)
    if status != 200:
        reason = ("quota reached; set PAGESPEED_API_KEY" if status == 429 else f"HTTP {status}")
        return {"measured": False, "reason": reason}
    try:
        return parse_pagespeed(json.loads(body))
    except (json.JSONDecodeError, AttributeError):
        return {"measured": False, "reason": "unreadable response"}


# ---------------------------------------------------------------- report

def page_lines(url: str, status: int, page: dict) -> list[str]:
    lines = [f"## {url}", f"- HTTP {status}"]
    if status != 200:
        return lines + [""]
    lines += [
        f"- Title ({page['title_chars']} chars): {page['title'] or 'MISSING'}",
        f"- Meta description: {page['meta_description'] or 'MISSING'}",
        f"- H1: {' | '.join(page['h1']) if page['h1'] else 'MISSING'}"
        + (" (more than one)" if len(page["h1"]) > 1 else ""),
        f"- Canonical: {page['canonical'] or 'none'}",
        f"- Robots: meta '{page['robots_meta'] or '-'}', header '{page['x_robots_tag'] or '-'}'"
        + (" -> NOINDEX" if page["noindex"] else ""),
        f"- JSON-LD types: {', '.join(page['jsonld_types']) or 'none'}"
        + (f" ({page['jsonld_bad_blocks']} block(s) failed to parse)" if page["jsonld_bad_blocks"] else ""),
    ]
    if page.get("product_nodes", 0) > 1:
        lines.append(f"- {page['product_nodes']} Product nodes on one page (two apps or theme + app?); "
                     "check they agree on price and rating. Fields below are from the first.")
    if page["product_schema"]:
        lines.append(f"- Product fields missing: {', '.join(page['product_missing']) or 'none'}"
                     + ("" if page["merchant_listing_ready"] else " (not ready for merchant listings)"))
    signals = ", ".join(f"{k} {'at ' + format(v, '.0%') if v is not None else 'NOT FOUND'}"
                        for k, v in page["signals"].items())
    lines += [
        f"- In the HTML text (share of the way down): {signals}",
        f"- Words ({page['text_scope']}): {page['words']} · images: {page['images']} ({page['images_no_alt']} without alt)",
        "",
    ]
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("urls", nargs="+")
    parser.add_argument("--products", type=int, default=5,
                        help="product pages to add from the sitemap (default 5; 0 for none)")
    parser.add_argument("--pagespeed", action="store_true", help="run PageSpeed Insights (mobile) per page")
    parser.add_argument("--json", help="also write the full result as JSON to this path")
    args = parser.parse_args()

    urls = [u if u.startswith("http") else "https://" + u for u in args.urls]
    parts = urllib.parse.urlsplit(urls[0])
    base = f"{parts.scheme}://{parts.netloc}"

    status, _, robots_txt = fetch(f"{base}/robots.txt")
    robots_txt = robots_txt if status == 200 else ""
    _, sitemaps = parse_robots(robots_txt)
    if args.products:
        for url in find_product_urls(base, sitemaps, args.products):
            if url not in urls:
                urls.append(url)

    result = {"checked": dt.date.today().isoformat(), "base": base, "robots_status": status,
              "sitemaps": sitemaps, "pages": []}
    out = [f"# Page check: {base}", f"Checked {result['checked']} · reads server HTML only", ""]
    for url in urls:
        code, headers, body = fetch(url)
        page = parse_page(body, headers) if code == 200 else {}
        if args.pagespeed and code == 200:
            page["pagespeed"] = pagespeed(url)
        result["pages"].append({"url": url, "status": code, **page})
        out += page_lines(url, code, page)
        if page.get("pagespeed"):
            ps = page["pagespeed"]
            out.insert(len(out) - 1, "- PageSpeed (mobile): " + (
                f"field LCP {ps['field_lcp_ms']} ms, INP {ps['field_inp_ms']} ms, "
                f"CLS {ps['field_cls_x100']}/100 ({ps['field_overall'] or 'no field data'}); "
                f"lab score {ps['lab_score']}, LCP {ps['lab_lcp']}" if ps["measured"]
                else f"not measured ({ps['reason']})"))

    sample = sorted({urllib.parse.urlsplit(u).path or "/" for u in urls})
    report = crawler_report(robots_txt, sample)
    result["crawlers"] = report
    out += [f"## robots.txt (HTTP {status})",
            f"- Sitemaps listed: {', '.join(sitemaps) or 'none'}"]
    for bot, info in report.items():
        verdict = "blocked on " + ", ".join(info["blocked_paths"]) if info["blocked_paths"] else "allowed"
        out.append(f"- {bot} ({CRAWLERS[bot]}): {verdict} [group: {info['group']}]")

    print("\n".join(out))
    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
