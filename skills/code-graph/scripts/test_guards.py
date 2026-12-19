#!/usr/bin/env python3
"""Tests for guards.py: python3 skills/graphify-update/scripts/test_guards.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import guards  # noqa: E402


class Ignored(unittest.TestCase):
    def repo(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        for rel in ("src/app.ts", "ios/Pods/Lib/lib.m", "vendor-kit/tokens.md", "docs/guide.md",
                    "e2e/test-results/trace.md", "generated/api.ts"):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text("x", encoding="utf-8")
        return root

    def test_gitignored_and_listed_folders_are_dropped(self):
        root = self.repo()
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        (root / ".gitignore").write_text("vendor-kit/\ngenerated/\n", encoding="utf-8")
        paths = [str(root / r) for r in ("src/app.ts", "ios/Pods/Lib/lib.m", "vendor-kit/tokens.md",
                                         "docs/guide.md", "e2e/test-results/trace.md", "generated/api.ts")]
        kept, listed, ignored = guards.filter_changed(paths, root)
        self.assertEqual(kept, [str(root / "src/app.ts"), str(root / "docs/guide.md")])
        self.assertEqual((listed, ignored), (2, 2))

    def test_a_tracked_file_under_an_ignored_pattern_stays(self):
        root = self.repo()
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run(["git", "-C", str(root), "add", "generated/api.ts"], check=True)
        (root / ".gitignore").write_text("generated/\n", encoding="utf-8")
        kept, _, ignored = guards.filter_changed([str(root / "generated/api.ts")], root)
        self.assertEqual((len(kept), ignored), (1, 0))

    def test_outside_a_repository_only_the_folder_list_applies(self):
        root = self.repo()
        kept, listed, ignored = guards.filter_changed(
            ["src/app.ts", "ios/Pods/Lib/lib.m", "vendor-kit/tokens.md"], root)
        self.assertEqual((kept, listed, ignored), (["src/app.ts", "vendor-kit/tokens.md"], 1, 0))

    def test_top_folders_names_where_a_large_scan_comes_from(self):
        root = self.repo()
        paths = ["ios/Pods/A/a.m", "ios/Pods/B/b.m", "src/app.ts"]
        self.assertEqual(guards.top_folders(paths, root)[0], ("ios/Pods", 2))


class Shrink(unittest.TestCase):
    def test_a_normal_update_passes(self):
        reasons, emptied = guards.shrink_verdict(1000, 1010, 2000, 2020,
                                                 {"a.py": 10, "b.py": 5}, {"a.py": 12, "b.py": 5}, [])
        self.assertEqual((reasons, emptied), ([], []))

    def test_deleted_files_explain_their_own_loss(self):
        reasons, _ = guards.shrink_verdict(1000, 700, 2000, 1300, {"gone.py": 300}, {}, ["gone.py"])
        self.assertEqual(reasons, [])

    def test_changed_files_that_come_back_empty_are_refused(self):
        old = {f"f{n}.kt": 6 for n in range(40)}
        reasons, emptied = guards.shrink_verdict(4000, 3760, 8000, 7000, old, {}, [])
        self.assertEqual(len(emptied), 40)
        self.assertTrue(any("gave none now" in r for r in reasons))

    def test_an_unexplained_loss_of_a_fifth_of_the_graph_is_refused(self):
        old = {f"f{n}.ts": 6 for n in range(450)}
        new = {f"f{n}.ts": 4 for n in range(450)}
        reasons, emptied = guards.shrink_verdict(4453, 3506, 8866, 3934, old, new, [])
        self.assertEqual(emptied, [])
        self.assertEqual(len(reasons), 2)


if __name__ == "__main__":
    unittest.main()
