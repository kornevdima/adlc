#!/usr/bin/env python3
"""Vault tests for records_check.py: python3 skills/wiki/scripts/test_records_check.py"""
import datetime
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("records_check.py")
TODAY = datetime.date.today().isoformat()


def story(status):
    return f"---\ntype: user-story\nstatus: {status}\n---\n\n# Story\n"


LEDGER = """---
type: delivery-run
---

# Run

- [✓] US-012-001: first
- [→] US-012-002: second
- [!] US-012-003: third
- [ ] US-012-004: fourth
"""

STORIES = {
    "user-stories/US-012-001 First.md": story("done"),
    "user-stories/US-012-002 Second.md": story("in-progress"),
    "user-stories/US-012-003 Third.md": story("blocked"),
    "user-stories/US-012-004 Fourth.md": story("ready"),
    "epics/EPIC-012 Sign-in.md": "---\ntype: epic\nstatus: active\n---\n",
}


class Case(unittest.TestCase):
    def run_check(self, files, *args):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for rel, text in files.items():
            path = root / "wiki" / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), "--vault", str(root), *args],
                              text=True, capture_output=True)

    def test_a_ledger_in_step_with_the_stories_is_clean(self):
        out = self.run_check({**STORIES, "sprints/_run EPIC-012.md": LEDGER,
                              "hot.md": "# Recent context\n\nUS-012-002 is in review (EPIC-012). UTF-8, SHA-256.\n"})
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("1 run ledger(s); 0 marker, 0 ledger-state, 0 no-page", out.stdout)

    def test_marker_that_disagrees_with_the_story_status(self):
        files = {**STORIES, "sprints/_run EPIC-012.md": LEDGER,
                 "user-stories/US-012-003 Third.md": story("ready")}
        out = self.run_check(files)
        self.assertEqual(out.returncode, 1)
        self.assertIn("[marker] US-012-003 is [!] here and `status: ready`", out.stdout)
        self.assertEqual(out.stdout.count("[marker]"), 1)

    def test_ledger_line_that_states_what_a_story_waits_for(self):
        ledger = LEDGER.replace("US-012-003: third", "US-012-003: third, waiting for the ruling on roles")
        out = self.run_check({**STORIES, "sprints/_run EPIC-012.md": ledger})
        self.assertEqual(out.returncode, 1)
        self.assertIn("sprints/_run EPIC-012.md:9: [ledger-state] US-012-003", out.stdout)

    def test_work_item_named_in_a_rollup_without_a_page(self):
        files = {**STORIES,
                 "sprints/_run EPIC-012.md": LEDGER + "\n## Notes\n- follow-up US-012-009 for the export\n",
                 "hot.md": "---\ntype: meta\n---\n\nNext: US-013-001 and `US-014-001`. See [[EPIC-013 Export]].\n",
                 "meta/mission-control.md": "| US-012-002 | build |\n| US-015-001 | spec |\n",
                 "glossary.md": "## Bugs\n\n### BUG-004\n\nA bug.\n"}
        out = self.run_check(files)
        self.assertEqual(out.returncode, 1)
        for ident in ("US-012-009", "US-013-001", "EPIC-013", "US-015-001"):
            self.assertIn(f"[no-page] {ident} is named here", out.stdout)
        self.assertNotIn("US-014-001", out.stdout)
        self.assertEqual(out.stdout.count("[no-page]"), 4)

    def test_only_recent_log_entries_are_read(self):
        log = (f"# Log\n\n## [{TODAY}] wrap-up | today\n- planned US-012-020\n\n"
               "## [2020-01-01] wrap-up | long ago\n- planned US-012-030\n")
        out = self.run_check({**STORIES, "log.md": log})
        self.assertIn("[no-page] US-012-020", out.stdout)
        self.assertNotIn("US-012-030", out.stdout)

    def test_slug_page_counts_for_its_short_and_long_id(self):
        out = self.run_check({"decisions/ADR-005-404-page.md": "---\ntype: decision\n---\n",
                              "hot.md": "Per ADR-005 and ADR-005-404; ADR-006 is next.\n"})
        self.assertEqual(out.stdout.count("[no-page]"), 1)
        self.assertIn("[no-page] ADR-006", out.stdout)

    def test_no_wiki_is_bad_input(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = subprocess.run([sys.executable, str(SCRIPT), "--vault", tmp.name], text=True, capture_output=True)
        self.assertEqual(out.returncode, 2)


if __name__ == "__main__":
    unittest.main()
