"""Tests for the parsing parts of store-audit/scripts/page_check.py. No network.

Run: python3 -m unittest tests.test_page_check -v
"""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "store-audit" / "scripts" / "page_check.py"
spec = importlib.util.spec_from_file_location("page_check", SCRIPT)
page_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(page_check)

PRODUCT_PAGE = """<!doctype html>
<html><head>
<title>Ethiopia Guji Whole Bean Coffee | Fernhill Coffee</title>
<meta content="Bright, berry-led beans roasted the day they ship." name="description">
<link href="https://fernhill.example/products/ethiopia-guji" rel="canonical">
<meta name="robots" content="index, follow">
<script type="application/ld+json">
{"@context": "https://schema.org", "@graph": [
  {"@type": "Organization", "name": "Fernhill Coffee"},
  {"@type": ["Product", "Thing"], "name": "Ethiopia Guji", "image": ["a.jpg"],
   "description": "Whole bean.", "brand": {"@type": "Brand", "name": "Fernhill"},
   "offers": [{"@type": "Offer", "price": "19.00", "priceCurrency": "USD",
               "availability": "https://schema.org/InStock"}],
   "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.8", "reviewCount": "212"}}
]}
</script>
<script type="application/ld+json">{ this is not json </script>
<style>.price { color: red }</style>
</head><body>
<h1>Ethiopia Guji</h1>
<p>$19.00 · 4.8 stars from 212 reviews</p>
<img src="a.jpg" alt="Bag of Ethiopia Guji"><img src="b.jpg">
<p>Free US shipping over $35. Returns within 30 days on unopened bags.</p>
<script>var hidden = "refund policy text in a script";</script>
</body></html>"""

AGGREGATE_OFFER_PAGE = """<html><head><title>Linen Duvet Cover</title>
<script type="application/ld+json">
{"@type": "Product", "name": "Linen Duvet Cover", "image": "d.jpg",
 "offers": {"@type": "AggregateOffer", "lowPrice": "180", "priceCurrency": "USD"}}
</script></head><body><h1>Linen Duvet Cover</h1><h1>Also a second H1</h1></body></html>"""

ROBOTS = """
User-agent: *
Disallow: /checkout
Disallow: /cart
Allow: /

User-agent: GPTBot
User-agent: CCBot
Disallow: /

User-agent: OAI-SearchBot
Disallow: /products/
Allow: /products/ethiopia-guji$

Sitemap: https://fernhill.example/sitemap.xml
"""


class TestParsePage(unittest.TestCase):
    def setUp(self):
        self.page = page_check.parse_page(PRODUCT_PAGE, {"x-robots-tag": ""})

    def test_head_fields(self):
        self.assertEqual(self.page["title"], "Ethiopia Guji Whole Bean Coffee | Fernhill Coffee")
        self.assertTrue(self.page["meta_description"].startswith("Bright, berry-led"))
        self.assertEqual(self.page["h1"], ["Ethiopia Guji"])
        self.assertEqual(self.page["canonical"], "https://fernhill.example/products/ethiopia-guji")
        self.assertFalse(self.page["noindex"])

    def test_jsonld_graph_list_type_and_bad_block(self):
        self.assertIn("Product", self.page["jsonld_types"])
        self.assertIn("Organization", self.page["jsonld_types"])
        self.assertEqual(self.page["jsonld_bad_blocks"], 1)

    def test_product_fields(self):
        missing = self.page["product_missing"]
        for present in ("name", "offers.price", "offers.priceCurrency", "aggregateRating", "brand"):
            self.assertNotIn(present, missing)
        for absent in ("gtin", "offers.shippingDetails", "offers.hasMerchantReturnPolicy", "review"):
            self.assertIn(absent, missing)
        self.assertTrue(self.page["merchant_listing_ready"])

    def test_signals_ignore_scripts_and_styles(self):
        signals = self.page["signals"]
        for name in ("price", "shipping", "returns", "reviews"):
            self.assertIsNotNone(signals[name], name)
        self.assertLess(signals["price"], signals["shipping"])
        parser = page_check._PageParser()
        parser.feed(PRODUCT_PAGE)
        text = page_check.visible_text(parser)
        self.assertNotIn("refund policy text", text)
        self.assertNotIn("color: red", text)
        self.assertNotIn("Fernhill Coffee</title>", text)

    def test_counts(self):
        self.assertEqual(self.page["images"], 2)
        self.assertEqual(self.page["images_no_alt"], 1)
        self.assertGreater(self.page["words"], 10)

    def test_aggregate_offer_is_not_merchant_ready(self):
        page = page_check.parse_page(AGGREGATE_OFFER_PAGE)
        self.assertTrue(page["product_fields"]["offers.price"])
        self.assertFalse(page["merchant_listing_ready"])
        self.assertEqual(len(page["h1"]), 2)

    def test_noindex_from_header(self):
        page = page_check.parse_page("<html><head><title>x</title></head></html>",
                                     {"x-robots-tag": "noindex, nofollow"})
        self.assertTrue(page["noindex"])

    def test_noindex_meta_attribute_order(self):
        page = page_check.parse_page('<meta content="noindex" name="robots">')
        self.assertTrue(page["noindex"])


    def test_main_scope_ignores_site_chrome(self):
        filler = " ".join(["Soft stonewashed linen that gets better with every wash."] * 5)
        raw = ("<html><body><header>Free shipping on every order</header>"
               f"<main><h1>Linen Sheet Set</h1><p>{filler}</p></main>"
               "<footer>Returns and refunds</footer></body></html>")
        page = page_check.parse_page(raw)
        self.assertEqual(page["text_scope"], "main")
        self.assertIsNone(page["signals"]["shipping"])
        self.assertIsNone(page["signals"]["returns"])
        self.assertGreater(page["words_whole_page"], page["words"])

    def test_product_group_offers_on_variants(self):
        raw = """<script type="application/ld+json">{"@type": "ProductGroup", "name": "Sheet Set",
        "image": "s.jpg", "hasVariant": [{"@type": "Product", "name": "Queen",
        "offers": {"@type": "Offer", "price": "240", "priceCurrency": "USD"}}]}</script>"""
        page = page_check.parse_page(raw)
        self.assertTrue(page["product_fields"]["offers.price"])
        self.assertTrue(page["merchant_listing_ready"])

    def test_two_product_nodes_counted_in_order(self):
        raw = """<script type="application/ld+json">{"@type": "Product", "name": "Theme copy",
        "offers": {"@type": "Offer", "price": "19", "priceCurrency": "USD"}}</script>
        <script type="application/ld+json">{"@type": "Product", "name": "Review app copy",
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.8"}}</script>"""
        page = page_check.parse_page(raw)
        self.assertEqual(page["product_nodes"], 2)
        self.assertTrue(page["product_fields"]["offers.price"])  # read from the first node

    def test_malformed_offers_do_not_crash(self):
        raw = """<script type="application/ld+json">{"@type": "Product", "name": "X",
        "offers": ["oops", {"@type": "Offer", "price": "5", "priceSpecification": "bad"}],
        "hasVariant": ["nope"]}</script>"""
        page = page_check.parse_page(raw)
        self.assertTrue(page["product_fields"]["offers.price"])
        self.assertFalse(page["product_fields"]["offers.priceCurrency"])


class TestPageSpeed(unittest.TestCase):
    def test_parse_field_and_lab(self):
        data = {"loadingExperience": {"overall_category": "AVERAGE", "metrics": {
                    "LARGEST_CONTENTFUL_PAINT_MS": {"percentile": 3100},
                    "INTERACTION_TO_NEXT_PAINT": {"percentile": 180},
                    "CUMULATIVE_LAYOUT_SHIFT_SCORE": {"percentile": 4}}},
                "lighthouseResult": {"categories": {"performance": {"score": 0.62}},
                                     "audits": {"largest-contentful-paint": {"displayValue": "4.1 s"}}}}
        result = page_check.parse_pagespeed(data)
        self.assertEqual(result["field_lcp_ms"], 3100)
        self.assertEqual(result["lab_score"], 62)
        self.assertEqual(result["lab_lcp"], "4.1 s")
        self.assertIsNone(result["lab_cls"])

    def test_parse_without_field_data(self):
        result = page_check.parse_pagespeed({"lighthouseResult": {}})
        self.assertIsNone(result["field_lcp_ms"])
        self.assertIsNone(result["lab_score"])


class TestRobots(unittest.TestCase):
    def setUp(self):
        self.groups, self.sitemaps = page_check.parse_robots(ROBOTS)

    def test_sitemaps(self):
        self.assertEqual(self.sitemaps, ["https://fernhill.example/sitemap.xml"])

    def test_star_group(self):
        self.assertTrue(page_check.allowed(self.groups, "Googlebot", "/products/a")[0])
        self.assertFalse(page_check.allowed(self.groups, "Googlebot", "/cart")[0])

    def test_shared_group_blocks_both_agents(self):
        self.assertFalse(page_check.allowed(self.groups, "GPTBot", "/")[0])
        self.assertFalse(page_check.allowed(self.groups, "CCBot", "/products/a")[0])

    def test_named_group_ignores_star_group(self):
        # OAI-SearchBot has its own group, so the '*' Disallow: /cart does not apply to it.
        self.assertTrue(page_check.allowed(self.groups, "OAI-SearchBot", "/cart")[0])

    def test_longest_match_and_end_anchor(self):
        self.assertFalse(page_check.allowed(self.groups, "OAI-SearchBot", "/products/other")[0])
        self.assertTrue(page_check.allowed(self.groups, "OAI-SearchBot", "/products/ethiopia-guji")[0])
        self.assertFalse(page_check.allowed(self.groups, "OAI-SearchBot", "/products/ethiopia-guji-2")[0])

    def test_empty_robots_allows_everything(self):
        groups, _ = page_check.parse_robots("")
        self.assertTrue(page_check.allowed(groups, "GPTBot", "/")[0])

    def test_crawler_report(self):
        report = page_check.crawler_report(ROBOTS, ["/", "/products/other"])
        self.assertEqual(report["GPTBot"]["blocked_paths"], ["/", "/products/other"])
        self.assertEqual(report["PerplexityBot"]["blocked_paths"], [])
        self.assertEqual(report["OAI-SearchBot"]["blocked_paths"], ["/products/other"])


class TestSitemap(unittest.TestCase):
    def test_locs(self):
        xml = "<urlset><url><loc> https://x.example/products/a?x=1&amp;y=2 </loc></url></urlset>"
        self.assertEqual(page_check.sitemap_locs(xml), ["https://x.example/products/a?x=1&y=2"])


if __name__ == "__main__":
    unittest.main()
