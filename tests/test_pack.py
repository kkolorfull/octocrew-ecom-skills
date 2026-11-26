"""Pack-level tests. Run: python3 -m unittest discover -s tests -v"""
import datetime as dt
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRAND_CONTEXT = ROOT / "skills" / "start-here" / "scripts" / "brand_context.py"


def run(args, cwd=ROOT):
    return subprocess.run([sys.executable, *map(str, args)], cwd=cwd,
                          capture_output=True, text=True)


class TestConventions(unittest.TestCase):
    def test_skills_validate(self):
        result = run([ROOT / "scripts" / "validate_skills.py"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_facts_are_fresh(self):
        result = run([ROOT / "scripts" / "check_freshness.py"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_skill_has_a_whats_next(self):
        for skill_md in ROOT.glob("skills/*/SKILL.md"):
            text = skill_md.read_text(encoding="utf-8")
            self.assertIn("## What's next", text, skill_md)

    def test_no_live_actions_promised(self):
        """Skills draft; they never publish, send or spend on their own."""
        risky = ("we publish it for you", "auto-publish", "sends it automatically")
        for skill_md in ROOT.glob("skills/*/SKILL.md"):
            text = skill_md.read_text(encoding="utf-8").lower()
            for phrase in risky:
                self.assertNotIn(phrase, text, skill_md)


class TestFreshnessScript(unittest.TestCase):
    def test_expired_file_fails(self):
        result = run([ROOT / "scripts" / "check_freshness.py", "--today", "2099-01-01"])
        facts = list(ROOT.glob("skills/*/references/*-facts.md"))
        if facts:
            self.assertEqual(result.returncode, 1)


class TestBrandContext(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_standalone_without_brand(self):
        result = run([BRAND_CONTEXT, "--for", "start-here"], cwd=self.cwd)
        self.assertIn("No brand folder", result.stdout)

    def test_reads_single_brand(self):
        brand = self.cwd / "brand"
        brand.mkdir()
        (brand / "voice.md").write_text("# Voice\n\n## Summary\nWarm and plain.\n")
        result = run([BRAND_CONTEXT, "--for", "product-pages"], cwd=self.cwd)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Warm and plain", result.stdout)

    def test_active_brand_wins(self):
        (self.cwd / "brand").mkdir()
        other = self.cwd / "brands" / "loom-and-lane"
        other.mkdir(parents=True)
        (self.cwd / "brands" / "active").write_text("loom-and-lane\n")
        result = run([BRAND_CONTEXT, "--dir"], cwd=self.cwd)
        self.assertTrue(result.stdout.strip().endswith("loom-and-lane"))


if __name__ == "__main__":
    unittest.main()
