#!/usr/bin/env python3
"""Tests for commercial_check.py: python3 skills/wiki/scripts/test_commercial_check.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("commercial_check.py")


class Case(unittest.TestCase):
    def run_check(self, text, *args):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        page = Path(tmp.name) / "page.md"
        page.write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), *args, str(page)], text=True, capture_output=True)

    def cats(self, text, *args):
        out = self.run_check(text, *args)
        return [line.split("] ")[1].split(":")[0] for line in out.stdout.splitlines() if ": [" in line], out

    def test_scope_without_terms_is_clean(self):
        cats, out = self.cats("# Plan\n\nPhase 1 delivers sign-in. Phase 2 depends on the export API.\n"
                              "The page loads within 2 hours of the nightly job. The crew list shows 3 roles.\n")
        self.assertEqual((cats, out.returncode), ([], 0), out.stdout)

    def test_effort_team_hiring_and_rates_are_fix_findings(self):
        text = ("# Plan\n\nPhase 1 takes 45 person-days.\nThe estimate is 120 hours of development.\n"
                "A team of 4 builds it; 2 senior developers and 1 QA.\n"
                "Phase 3 starts once the second developer joins.\nWe plan hiring a new tester.\n"
                "The blended rate is 55 EUR per hour.\nAllocation: 0.5 FTE.\n")
        cats, out = self.cats(text)
        self.assertEqual(out.returncode, 1)
        for cat in ("effort", "team", "hiring", "rate"):
            self.assertIn(cat, cats)
        self.assertIn("page.md:3: [fix] effort: 45 person-days", out.stdout)
        self.assertIn("[fix] hiring: once the second developer joins", out.stdout)

    def test_money_and_budget_words_are_review_only(self):
        cats, out = self.cats("# Shop\n\nThe basket shows a discount and a total of $1,250.\n")
        self.assertEqual((sorted(set(cats)), out.returncode), (["money"], 0))
        self.assertEqual(self.run_check("Total: €900.\n", "--strict").returncode, 1)

    def test_frontmatter_and_code_are_skipped(self):
        text = "---\neffort_estimate: 3 person-days\n---\n\n`team of 5`\n\n```\n40 person-days\n```\n\nScope only.\n"
        self.assertEqual(self.cats(text)[0], [])

    def test_allow_waives_and_pattern_adds(self):
        self.assertEqual(self.cats("The product assigns a team of 3 to each vessel.\n", "--allow", "team of 3")[0], [])
        cats, out = self.cats("Оцінка: 30 людино-днів.\n", "--pattern", r"людино-дн\w+")
        self.assertEqual((cats, out.returncode), (["custom"], 1))

    def test_missing_path_is_bad_input(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "/nonexistent/page.md"], text=True, capture_output=True)
        self.assertEqual(out.returncode, 2)


if __name__ == "__main__":
    unittest.main()
