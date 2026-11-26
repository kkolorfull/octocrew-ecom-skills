"""Tests for skills/weekly-store-report/scripts/summarize_exports.py.

Run: python3 -m unittest tests.test_summarize_exports -v
Fixtures are small inline CSVs for the sample store Fernhill Coffee (fictional).
"""
import datetime as dt
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "weekly-store-report" / "scripts" / "summarize_exports.py"

spec = importlib.util.spec_from_file_location("summarize_exports", SCRIPT)
se = importlib.util.module_from_spec(spec)
spec.loader.exec_module(se)

WEEK_END = dt.date(2026, 11, 22)

# Shopify order export: one row per line item, order fields only on the first row.
# #1001 has two line items; #1004 is a repeat order by ana; #1005 was canceled;
# #1000 falls in last week.
SHOPIFY_ORDERS = """﻿Name,Email,Financial Status,Created at,Subtotal,Total,Discount Amount,Refunded Amount,Canceled at,Lineitem quantity,Lineitem name,Lineitem price
#1000,ana@example.com,paid,2026-11-12 09:00:00 -0500,38.00,38.00,0.00,0.00,,2,Ethiopia Guji,19.00
#1001,ben@example.com,paid,2026-11-17 10:00:00 -0500,"1,000.00","1,000.00",0.00,0.00,,1,Espresso Kit,962.00
#1001,,,,,,,,,2,Ethiopia Guji,19.00
#1002,cy@example.com,refunded,2026-11-18 11:00:00 -0500,40.00,40.00,0.00,40.00,,1,Colombia Huila,40.00
#1004,ana@example.com,paid,2026-11-21 08:00:00 -0500,20.00,20.00,2.00,0.00,,1,Ethiopia Guji,20.00
#1005,dee@example.com,voided,2026-11-21 12:00:00 -0500,50.00,50.00,0.00,0.00,2026-11-21 13:00:00 -0500,1,Gift Box,50.00
"""

GA4 = """# ----------------------------------------
# Fernhill Coffee - Traffic acquisition
# Start date: 20261109
# End date: 20261122
# ----------------------------------------
Date,Session default channel group,Sessions,Key events,Total revenue
20261117,Organic Search,400,8,"$320.00"
20261118,Paid Social,600,6,$240.00
20261110,Organic Search,300,5,$200.00

Some second table,Value
x,1
"""

META = """Day,Campaign name,Amount spent (USD),Purchases,Purchases conversion value
2026-11-17,Prospecting,200.00,5,500.00
2026-11-18,Retargeting,100.00,4,400.00
2026-11-10,Prospecting,150.00,3,300.00
"""

KLAVIYO = """Flow Name,Total Recipients,Unique Placed Order,Revenue
Abandoned Checkout,500,10,"$450.00"
Welcome Series,900,6,$300.00
"""

GSC = """Date,Clicks,Impressions,CTR,Position
2026-11-17,50,1000,5%,10
2026-11-18,30,3000,1%,20
"""

UNKNOWN = """foo,bar
1,2
"""


def write(folder: Path, files: dict[str, str]) -> None:
    for name, content in files.items():
        (folder / name).write_text(content, encoding="utf-8")


class TestHelpers(unittest.TestCase):
    def test_num_strips_symbols(self):
        self.assertEqual(se.num("$1,234.50"), 1234.5)
        self.assertEqual(se.num("12.5%"), 12.5)
        self.assertEqual(se.num("(40.00)"), -40.0)
        self.assertIsNone(se.num(""))
        self.assertIsNone(se.num("--"))

    def test_parse_date_formats(self):
        self.assertEqual(se.parse_date("2026-11-17 10:00:00 -0500"), dt.date(2026, 11, 17))
        self.assertEqual(se.parse_date("20261117"), dt.date(2026, 11, 17))
        self.assertEqual(se.parse_date("11/17/2026"), dt.date(2026, 11, 17))
        self.assertIsNone(se.parse_date("not a date"))

    def test_week_index(self):
        self.assertEqual(se.week_index(dt.date(2026, 11, 16), WEEK_END), 0)
        self.assertEqual(se.week_index(dt.date(2026, 11, 15), WEEK_END), 1)
        self.assertIsNone(se.week_index(dt.date(2026, 11, 23), WEEK_END))


class TestDetection(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def detect(self, content: str) -> str:
        path = self.dir / "x.csv"
        path.write_text(content, encoding="utf-8")
        headers, _ = se.read_csv(path)
        return se.detect(headers)

    def test_each_source(self):
        self.assertEqual(self.detect(SHOPIFY_ORDERS), "shopify_orders")
        self.assertEqual(self.detect(GA4), "ga4")
        self.assertEqual(self.detect(META), "meta")
        self.assertEqual(self.detect(KLAVIYO), "klaviyo")
        self.assertEqual(self.detect(GSC), "gsc")
        self.assertEqual(self.detect("Day,Orders,Net sales,Total sales\n2026-11-17,3,90,99\n"),
                         "shopify_sales")
        self.assertEqual(self.detect(UNKNOWN), "unknown")

    def test_ga4_comments_bom_and_second_table(self):
        path = self.dir / "ga4.csv"
        path.write_text("﻿" + GA4, encoding="utf-8")
        headers, rows = se.read_csv(path)
        self.assertEqual(headers[0], "date")
        self.assertEqual(len(rows), 3)


class TestSummary(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        write(self.dir, {"orders.csv": SHOPIFY_ORDERS, "ga4.csv": GA4, "meta.csv": META,
                         "klaviyo.csv": KLAVIYO, "gsc.csv": GSC, "mystery.csv": UNKNOWN})
        self.report = se.summarize(self.dir, WEEK_END)
        self.by_source = {s["source"]: s for s in self.report["sources"]}

    def tearDown(self):
        self.tmp.cleanup()

    def test_shopify_counts_orders_not_line_items(self):
        this = self.by_source["shopify_orders"]["this"]
        # #1001, #1002, #1004 this week; #1005 canceled; #1001's second row is not an order.
        self.assertEqual(this["orders"], 3)
        self.assertAlmostEqual(this["revenue"], 1060.0)
        self.assertAlmostEqual(this["aov"], 1060.0 / 3)
        self.assertAlmostEqual(this["refund_rate"], 40.0 / 1060.0)

    def test_shopify_new_vs_returning(self):
        this = self.by_source["shopify_orders"]["this"]
        # ana's #1004 is a repeat of #1000 (last week); ben and cy are new.
        self.assertEqual(this["new_customer_orders"], 2)
        self.assertEqual(this["returning_customer_orders"], 1)

    def test_shopify_last_week_and_top_products(self):
        entry = self.by_source["shopify_orders"]
        self.assertEqual(entry["last"]["orders"], 1)
        self.assertEqual(entry["this"]["top_products"][0][0], "Espresso Kit")

    def test_four_week_average_needs_five_weeks(self):
        self.assertIsNone(self.by_source["shopify_orders"]["avg4"])
        self.assertIn("n/a (needs at least 5 weeks", se.render(self.report))

    def test_ga4_meta_gsc(self):
        ga4 = self.by_source["ga4"]["this"]
        self.assertEqual(ga4["sessions"], 1000)
        self.assertAlmostEqual(ga4["revenue"], 560.0)
        self.assertAlmostEqual(ga4["key_event_rate"], 14 / 1000)
        self.assertAlmostEqual(self.report["blended"]["store_conversion_rate"], 3 / 1000)
        meta = self.by_source["meta"]["this"]
        self.assertAlmostEqual(meta["roas"], 3.0)
        self.assertAlmostEqual(meta["cpa"], 300 / 9)
        gsc = self.by_source["gsc"]["this"]
        self.assertAlmostEqual(gsc["ctr"], 80 / 4000)
        self.assertAlmostEqual(gsc["avg_position"], (10 * 1000 + 20 * 3000) / 4000)

    def test_undated_export_shows_totals(self):
        klaviyo = self.by_source["klaviyo"]
        self.assertFalse(klaviyo["dated"])
        self.assertAlmostEqual(klaviyo["totals"]["revenue"], 750.0)
        self.assertEqual(list(klaviyo["breakdown"][1])[0], "Abandoned Checkout")

    def test_blended_and_double_counting(self):
        b = self.report["blended"]
        self.assertAlmostEqual(b["mer"], 1060.0 / 300.0)
        self.assertAlmostEqual(b["email_claimed_share"], 750.0 / 1060.0)
        # Meta 900 + Klaviyo 750 > store 1060: flagged.
        self.assertTrue(any("credited twice" in n for n in self.report["notes"]))
        self.assertTrue(any("small sample" in n for n in self.report["notes"]))
        # The Klaviyo fixture has no dates, so the share rests on an assumption: say so.
        self.assertTrue(any("no date column" in n for n in self.report["notes"]))

    def test_unknown_file_reported(self):
        self.assertEqual(self.by_source["unknown"]["headers"], ["foo", "bar"])

    def test_missing_column_is_na(self):
        path = self.dir / "meta.csv"
        path.write_text("Day,Campaign name,Amount spent (USD)\n2026-11-17,A,100\n", encoding="utf-8")
        report = se.summarize(self.dir, WEEK_END)
        meta = {s["source"]: s for s in report["sources"]}["meta"]["this"]
        self.assertIsNone(meta["roas"])
        self.assertIn("n/a", se.render(report))

    def test_four_week_average_with_enough_history(self):
        rows = ["Day,Campaign name,Amount spent (USD),Purchases,Purchases conversion value"]
        for days_back, spend in ((0, 100), (7, 80), (14, 60), (21, 40), (34, 20)):
            day = WEEK_END - dt.timedelta(days=days_back)
            rows.append(f"{day},A,{spend},1,{spend * 2}")
        folder = self.dir / "long"
        folder.mkdir()
        (folder / "meta.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
        report = se.summarize(folder, WEEK_END)
        entry = report["sources"][0]
        self.assertAlmostEqual(entry["avg4"]["spend"], (80 + 60 + 40 + 20) / 4)
        self.assertAlmostEqual(entry["last"]["spend"], 80)


class TestMessyExports(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_blank_line_inside_quoted_field_keeps_later_orders(self):
        content = (
            "Name,Email,Created at,Total,Notes,Lineitem quantity,Lineitem name,Lineitem price\n"
            '#2001,a@example.com,2026-11-17,19.00,"Leave at the door.\n\nThanks",1,Ethiopia Guji,19.00\n'
            "#2002,b@example.com,2026-11-18,38.00,,2,Ethiopia Guji,19.00\n")
        write(self.dir, {"orders.csv": content})
        report = se.summarize(self.dir, WEEK_END)
        self.assertEqual(report["sources"][0]["this"]["orders"], 2)

    def test_two_files_from_one_source_are_combined_and_flagged(self):
        campaigns = ("Campaign Name,Total Recipients,Unique Placed Order,Revenue\n"
                     "Black Friday early access,2000,8,$400.00\n")
        write(self.dir, {"orders.csv": SHOPIFY_ORDERS, "flows.csv": KLAVIYO,
                         "campaigns.csv": campaigns})
        report = se.summarize(self.dir, WEEK_END)
        self.assertAlmostEqual(report["blended"]["email_claimed_share"], 1150.0 / 1060.0)
        self.assertTrue(any("2 klaviyo files" in n for n in report["notes"]))

    def test_unreadable_dates_are_reported(self):
        content = ("Day,Campaign name,Amount spent (USD)\n"
                   "2026-11-17,A,100\nsometime,B,50\n")
        write(self.dir, {"meta.csv": content})
        report = se.summarize(self.dir, WEEK_END)
        self.assertTrue(any("couldn't read" in n for n in report["notes"]))

    def test_meta_range_rows_are_treated_as_undated(self):
        content = ("Reporting starts,Reporting ends,Campaign name,Amount spent (USD)\n"
                   "2026-10-20,2026-11-22,A,900\n")
        write(self.dir, {"meta.csv": content})
        entry = se.summarize(self.dir, WEEK_END)["sources"][0]
        self.assertFalse(entry["dated"])
        self.assertAlmostEqual(entry["totals"]["spend"], 900)


class TestCommandLine(unittest.TestCase):
    def test_runs_and_defaults_week_to_latest_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(Path(tmp), {"orders.csv": SHOPIFY_ORDERS})
            result = subprocess.run([sys.executable, str(SCRIPT), tmp],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("2026-11-15 to 2026-11-21", result.stdout)

    def test_empty_folder_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, str(SCRIPT), tmp],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
