#!/usr/bin/env python3
"""Tests for upstream_redact_check.py: python3 adlc/checks/test_upstream_redact_check.py"""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("upstream_redact_check.py")
spec = importlib.util.spec_from_file_location("upstream_redact_check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


class Names(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "lendwell"
        (self.root / ".adlc").mkdir(parents=True)
        (self.root / "wiki").mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def profile(self, services):
        (self.root / ".adlc" / "profile.json").write_text(json.dumps({"services": services}), encoding="utf-8")

    def test_the_services_of_the_profile_are_names_by_key_and_by_folder(self):
        self.profile({"desk": {"path": "apps/frontdesk"}, "api": {"path": "services/catalogue"}})
        names = check.vault_names(self.root)
        self.assertTrue({"lendwell", "desk", "frontdesk", "catalogue"} <= names, names)
        self.assertNotIn("api", names)  # a generic word names nothing

    def test_a_missing_or_broken_profile_changes_nothing(self):
        self.assertEqual(check.vault_names(self.root), {"lendwell"})
        (self.root / ".adlc" / "profile.json").write_text("{not json", encoding="utf-8")
        self.assertEqual(check.vault_names(self.root), {"lendwell"})
        self.profile(["not", "a", "map"])
        self.assertEqual(check.vault_names(self.root), {"lendwell"})


class Report(unittest.TestCase):
    def run_on(self, text, *args):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "report.md"
            page.write_text(text, encoding="utf-8")
            r = subprocess.run([sys.executable, str(SCRIPT), *args, str(page)], capture_output=True, text=True)
        return r.returncode, r.stdout

    def test_a_run_id_and_a_decision_id_are_flagged_and_a_role_is_not(self):
        code, out = self.run_on("The run 2026-12-19-US-901-1 stopped at its gate, as DEC-0007 says.\n")
        self.assertEqual(code, 1)
        self.assertIn("ID: US-901", out)
        self.assertIn("ID: DEC-0007", out)
        self.assertEqual(self.run_on("The run stopped at its gate, as a decision record says.\n")[0], 0)

    def test_a_name_passed_on_the_command_line_is_flagged(self):
        code, out = self.run_on("The frontdesk service printed a secret.\n", "--names", "frontdesk")
        self.assertEqual(code, 1)
        self.assertIn("NAME: frontdesk", out)


if __name__ == "__main__":
    unittest.main()
