#!/usr/bin/env python3
"""Tests for references_check.py: python3 adlc/checks/test_references_check.py"""
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("references_check.py")
spec = importlib.util.spec_from_file_location("references_check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


class Plugin(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, rel, text=""):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def findings(self):
        return check.check(self.root)[1]

    def test_a_reference_is_loaded_by_its_path_by_its_folder_or_through_a_loaded_reference(self):
        self.write("skills/write/SKILL.md", "Read `references/style.md`, and the methods in `references/ba/`.")
        self.write("references/style.md", "The list of tells is in `tells.md`.")
        self.write("references/tells.md")
        self.write("references/ba/one.md", "Its tables are in `references/ba/tables/rubric.md`.")
        self.write("references/ba/tables/rubric.md")
        self.assertEqual(self.findings(), [])

    def test_a_reference_nothing_names_is_a_finding(self):
        self.write("skills/write/SKILL.md", "Read `references/style.md`.")
        self.write("references/style.md")
        self.write("references/old-routes.md", "See `style.md`.")
        self.write("references/ba/deep/table.md")
        self.assertEqual([f.split(":")[0] + ":" + f.split(": ")[1] for f in self.findings()],
                         ["references/ba/deep/table.md:UNLOADED", "references/old-routes.md:UNLOADED"])

    def test_a_folder_named_with_a_slash_does_not_load_its_subfolders_or_a_longer_name(self):
        self.write("README.md", "The methods are in `references/ba/`.")
        self.write("references/ba/one.md")
        self.write("references/ba/tables/rubric.md")
        self.write("references/bake/two.md")
        unloaded = sorted(f.split(":")[0] for f in self.findings())
        self.assertEqual(unloaded, ["references/ba/tables/rubric.md", "references/bake/two.md"])

    def test_a_test_file_or_a_cache_does_not_load_a_reference(self):
        self.write("adlc/tests/test_x.py", "references/style.md")
        self.write("adlc/checks/test_y.py", "references/style.md")
        self.write("references/style.md")
        self.assertEqual(len(self.findings()), 1)

    def test_a_dead_relative_link_is_a_finding_and_a_web_link_is_not(self):
        self.write("AGENTS.md", "`references/style.md`")
        self.write("references/style.md", "See [the modes](modes.md), [tells](sub/tells.md#top) and [a site](https://example.invalid/x.md).")
        self.write("references/sub/tells.md")
        self.assertEqual(self.findings(), ["references/style.md: DEAD: link to modes.md"])

    def test_the_command_exits_1_on_a_finding_and_2_without_a_references_folder(self):
        self.write("references/orphan.md")
        r = subprocess.run([sys.executable, str(SCRIPT), self.root], capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout.splitlines()[-1]), (1, "1 reference(s), 1 finding(s)"))
        with tempfile.TemporaryDirectory() as empty:
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), empty], capture_output=True).returncode, 2)

    def test_the_plugin_itself_is_clean(self):
        self.assertEqual(check.check(str(SCRIPT.parent.parent.parent))[1], [])


if __name__ == "__main__":
    unittest.main()
