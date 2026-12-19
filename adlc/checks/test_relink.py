#!/usr/bin/env python3
"""Tests for relink.py: python3 skills/wiki/scripts/test_relink.py"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("relink.py")
spec = importlib.util.spec_from_file_location("relink", SCRIPT)
relink = importlib.util.module_from_spec(spec)
spec.loader.exec_module(relink)


class LinkForms(unittest.TestCase):
    def new(self, text):
        return relink.relink_text(text, "Old page", "New page")

    def test_plain_alias_anchor_embed_and_path(self):
        text = "[[Old page]] [[Old page|alias]] [[Old page#Part]] ![[Old page]] [[sprints/Old page.md]]\n"
        out, n, anchors = self.new(text)
        self.assertEqual(n, 5)
        self.assertEqual(out, "[[New page]] [[New page|alias]] [[New page#Part]] ![[New page]] [[New page]]\n")
        self.assertEqual(anchors, ["#Part"])

    def test_escaped_pipe_in_a_table_cell(self):
        text = "| [[Old page\\|the story]] | done |\n| [[Old page#Part\\|part]] | open |\n"
        out, n, _ = self.new(text)
        self.assertEqual(n, 2)
        self.assertEqual(out, "| [[New page\\|the story]] | done |\n| [[New page#Part\\|part]] | open |\n")

    def test_other_pages_code_and_fences_are_left_alone(self):
        text = "[[Old page two]] `[[Old page]]`\n```\n[[Old page]]\n```\n"
        out, n, _ = self.new(text)
        self.assertEqual((out, n), (text, 0))


class Cli(unittest.TestCase):
    def test_dry_run_writes_nothing_and_apply_skips_the_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            wiki = Path(tmp) / "wiki"
            wiki.mkdir()
            (wiki / "epic.md").write_text("| [[Old page\\|story]] |\n", encoding="utf-8")
            (wiki / "log.md").write_text("[[Old page]]\n", encoding="utf-8")
            cmd = [sys.executable, str(SCRIPT), "--from", "Old page", "--to", "New page", "--vault", str(wiki)]
            dry = subprocess.run(cmd, text=True, capture_output=True)
            self.assertIn("would rewrite 1 link(s) in 1 file(s)", dry.stdout)
            self.assertIn("Old page", (wiki / "epic.md").read_text(encoding="utf-8"))
            done = subprocess.run(cmd + ["--apply"], text=True, capture_output=True)
            self.assertIn("left as history (1): log.md", done.stdout)
            self.assertEqual((wiki / "epic.md").read_text(encoding="utf-8"), "| [[New page\\|story]] |\n")
            self.assertEqual((wiki / "log.md").read_text(encoding="utf-8"), "[[Old page]]\n")


if __name__ == "__main__":
    unittest.main()
