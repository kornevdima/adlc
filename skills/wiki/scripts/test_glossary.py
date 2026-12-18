#!/usr/bin/env python3
"""Vault tests for glossary.py: python3 skills/wiki/scripts/test_glossary.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("glossary.py")

GLOSSARY = """---
type: glossary
updated: 2026-01-01
---

# Glossary

## Registers

| Section | Lead-in | Owner | ID pattern | Entry |
|---|---|---|---|---|
{rows}
"""


def page(type_, body=""):
    return f"---\ntype: {type_}\n---\n\n{body}\n"


class VaultCase(unittest.TestCase):
    def make(self, files, rows=""):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        files = {"glossary.md": GLOSSARY.format(rows=rows), **files}
        for rel, text in files.items():
            path = root / "wiki" / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return root

    def run_cmd(self, root, *args):
        return subprocess.run([sys.executable, str(SCRIPT), "--vault", str(root), *args],
                              text=True, capture_output=True)

    def read(self, root, rel):
        return (root / "wiki" / rel).read_text(encoding="utf-8")


class OwnPages(VaultCase):
    STORIES = {f"user-stories/US-00{n} Story {n}.md": page("user-story", f"# US-00{n} Story {n}")
               for n in range(1, 4)}

    def test_work_page_does_not_take_the_id(self):
        root = self.make({**self.STORIES,
                          "planning/US-002 Census 2026-10-22.md": page("census", "Blocked until US-002 ships."),
                          "notes.md": page("note", "See US-002.")})
        out = self.run_cmd(root, "link", "--apply")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("id-clash: US-002 -> user-stories/US-002 Story 2.md", out.stdout)
        self.assertIn("[[US-002 Story 2|US-002]]", self.read(root, "notes.md"))
        self.assertIn("[[US-002 Story 2|US-002]]", self.read(root, "planning/US-002 Census 2026-10-22.md"))

    def test_unresolved_clash_is_not_linked(self):
        root = self.make({"a/US-001 One.md": page("user-story"), "b/US-001 Other.md": page("user-story"),
                          "notes.md": page("note", "See US-001.")})
        out = self.run_cmd(root, "link", "--apply")
        self.assertEqual(out.returncode, 1)
        self.assertIn("id-clash: US-001 unresolved", out.stdout)
        self.assertNotIn("[[", self.read(root, "notes.md"))

    def test_slug_filenames_are_own_pages(self):
        root = self.make({"decisions/ADR-005-short-title.md": page("decision", "# ADR-005 — Short title"),
                          "notes.md": page("note", "Per ADR-005.")})
        self.assertEqual(self.run_cmd(root, "build").returncode, 0)
        self.assertIn("| [[ADR-005-short-title\\|ADR-005]] | Short title |", self.read(root, "glossary.md"))
        self.run_cmd(root, "link", "--apply")
        self.assertIn("[[ADR-005-short-title|ADR-005]]", self.read(root, "notes.md"))

    def test_stories_numbered_inside_an_epic_are_a_family_not_a_clash(self):
        stories = {f"user-stories/US-012-00{n} Story {n}.md": page("user-story", f"# US-012-00{n} Story {n}")
                   for n in range(1, 4)}
        root = self.make({**stories, "epics/EPIC-012 Sign-in.md": page("epic"),
                          "notes.md": page("note", "See US-012-002 in EPIC-012.")})
        out = self.run_cmd(root, "build")
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertNotIn("id-clash", out.stdout)
        self.assertIn("| US | Title |", self.read(root, "glossary.md"))
        out = self.run_cmd(root, "link", "--apply")
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertNotIn("id-clash", out.stdout)
        self.assertIn("[[US-012-002 Story 2|US-012-002]] in [[EPIC-012 Sign-in|EPIC-012]]",
                      self.read(root, "notes.md"))

    def test_test_cases_named_after_a_story_and_a_type_keep_their_whole_id(self):
        cases = {f"test-cases/TC-US-012-001-{t}-001 Case {t}.md": page("test-case") for t in ("HP", "NP", "BC")}
        root = self.make({**cases, "user-stories/US-012-001 Story.md": page("user-story"),
                          "notes.md": page("note", "TC-US-012-001-NP-001 covers US-012-001.")})
        out = self.run_cmd(root, "link", "--apply")
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertNotIn("id-clash", out.stdout)
        self.assertIn("[[TC-US-012-001-NP-001 Case NP|TC-US-012-001-NP-001]] covers "
                      "[[US-012-001 Story|US-012-001]].", self.read(root, "notes.md"))
        self.run_cmd(root, "build")
        self.assertIn("| TC-US | Title |", self.read(root, "glossary.md"))

    def test_two_pages_with_the_same_full_id_still_clash(self):
        root = self.make({"a/US-012-001 One.md": page("user-story"), "b/US-012-001 Other.md": page("user-story")})
        out = self.run_cmd(root, "build")
        self.assertEqual(out.returncode, 1)
        self.assertIn("id-clash: US-012-001 unresolved", out.stdout)
        self.assertNotIn("id-clash: US-012 ", out.stdout)

    def test_two_part_letter_prefix_is_an_own_page(self):
        root = self.make({"decisions/ADR-WEB-05 Cache.md": page("decision", "# ADR-WEB-05 Cache"),
                          "notes.md": page("note", "Per ADR-WEB-05.")})
        self.assertEqual(self.run_cmd(root, "build").returncode, 0)
        self.assertIn("| [[ADR-WEB-05 Cache\\|ADR-WEB-05]] | Cache |", self.read(root, "glossary.md"))
        self.run_cmd(root, "link", "--apply")
        self.assertIn("[[ADR-WEB-05 Cache|ADR-WEB-05]]", self.read(root, "notes.md"))

    def test_number_that_opens_a_slug_title_is_not_part_of_the_id(self):
        root = self.make({"decisions/ADR-005-404-page.md": page("decision"),
                          "notes.md": page("note", "Per ADR-005.")})
        self.run_cmd(root, "build")
        self.run_cmd(root, "link", "--apply")
        self.assertIn("[[ADR-005-404-page|ADR-005]]", self.read(root, "notes.md"))

    def test_slug_stories_of_one_epic_keep_their_whole_id(self):
        root = self.make({"user-stories/US-012-001-first.md": page("user-story"),
                          "user-stories/US-012-002-second.md": page("user-story"),
                          "notes.md": page("note", "See US-012-002.")})
        out = self.run_cmd(root, "link", "--apply")
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertIn("[[US-012-002-second|US-012-002]]", self.read(root, "notes.md"))


class PluginIssues(VaultCase):
    LEDGER = "# ADLC upstream log\n\n## Entries\n\n### UP-001 A script fails\n- **Status:** proposed\n"

    def test_listed_by_default(self):
        root = self.make({"meta/adlc-upstream.md": self.LEDGER})
        self.run_cmd(root, "build")
        self.assertIn("## Plugin issues", self.read(root, "glossary.md"))

    def test_left_out_when_git_ignores_the_ledger(self):
        root = self.make({"meta/adlc-upstream.md": self.LEDGER})
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        (root / ".gitignore").write_text("wiki/meta/\n", encoding="utf-8")
        self.run_cmd(root, "build")
        self.assertNotIn("## Plugin issues", self.read(root, "glossary.md"))

    def test_left_out_when_the_glossary_opts_out(self):
        root = self.make({"meta/adlc-upstream.md": self.LEDGER})
        g = root / "wiki" / "glossary.md"
        g.write_text(g.read_text(encoding="utf-8").replace("type: glossary", "type: glossary\nplugin_issues: false"),
                     encoding="utf-8")
        self.run_cmd(root, "build")
        self.assertNotIn("## Plugin issues", self.read(root, "glossary.md"))


class Owners(VaultCase):
    def test_owner_resolves_by_path_and_alias(self):
        register = "| ID | Name |\n|---|---|\n| OQ-001 | Which region? |\n"
        root = self.make({"architecture/_index.md": page("index"),
                          "decisions/_index.md": page("index", register)},
                         rows="| Questions | Open ones. | [[decisions/_index\\|catalog]] | OQ-\\d{3} | {1} |")
        out = self.run_cmd(root, "build")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("### OQ-001\n\nWhich region?", self.read(root, "glossary.md"))

    def test_ambiguous_basename_fails(self):
        root = self.make({"architecture/_index.md": page("index"), "decisions/_index.md": page("index")},
                         rows="| Questions | Open ones. | [[_index]] | OQ-\\d{3} | {1} |")
        out = self.run_cmd(root, "build")
        self.assertEqual(out.returncode, 2)
        self.assertIn("matches 2 pages", out.stderr)


if __name__ == "__main__":
    unittest.main()
