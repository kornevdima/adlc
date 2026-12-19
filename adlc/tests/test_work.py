"""Workspace tests. The refusal of a path outside the workspace is tested on `clean_target`,
which only reads paths; `clean` itself is run only on folders inside the test's temporary vault."""
import os
import unittest

from adlc import vault, work
from adlc.tests.helpers import VaultCase
from adlc.vault import AdlcError


class Work(VaultCase):
    def work(self, *parts):
        return self.path(".adlc", "local", "work", *parts)

    def target(self, **kw):
        return work.clean_target(vault.Vault(self.root), **kw)

    def test_path_creates_and_prints_the_story_folder(self):
        code, data = self.json("work", "path", "US-901")
        self.assertEqual((code, data["path"]), (0, self.work("US-901")))
        self.assertTrue(os.path.isdir(self.work("US-901")))
        self.assertEqual(self.ok("work", "path", "US-901"), self.work("US-901") + "\n")
        for bad in ("../x", "a/b", "..", ""):
            self.assertEqual(self.adlc("work", "path", bad)[0], 2, bad)

    def test_clean_empties_the_story_folder_and_keeps_it(self):
        self.write(".adlc/local/work/US-901/probe/a.txt", "12345")
        self.write(".adlc/local/work/US-901/b.log", "1")
        self.write(".adlc/local/work/US-902/keep.txt", "1")
        code, data = self.json("work", "clean", "US-901")
        self.assertEqual((code, data["files"], data["bytes"]), (0, 2, 6))
        self.assertEqual(os.listdir(self.work("US-901")), [])
        self.assertTrue(os.path.exists(self.work("US-902", "keep.txt")))
        self.assertIn("nothing to clean", self.ok("work", "clean", "US-999"))

    def test_the_target_check_refuses_every_path_outside_the_workspace(self):
        os.makedirs(self.work("US-901"))
        os.makedirs(self.path("services", "desk"))
        for path in (self.path("services", "desk"), self.root, os.path.dirname(self.root), self.path(".adlc"),
                     self.path(".adlc", "local"), self.work("US-901", "..", "..", ".."), os.sep,
                     self.work() + "-other"):
            with self.assertRaises(AdlcError, msg=path) as caught:
                self.target(path=path)
            self.assertIn("outside the workspace", str(caught.exception))
        self.assertEqual(self.target(path=self.work("US-901")), self.work("US-901"))
        self.assertEqual(self.target(story="US-901"), self.work("US-901"))

    def test_the_target_check_refuses_a_link_and_a_story_folder_that_points_out(self):
        os.makedirs(self.work("US-901"))
        os.makedirs(self.path("services", "desk"))
        os.symlink(self.path("services", "desk"), self.work("US-901", "desk"))
        os.symlink(self.path("services", "desk"), self.work("US-903"))
        with self.assertRaises(AdlcError):
            self.target(path=self.work("US-901", "desk"))
        with self.assertRaises(AdlcError):
            self.target(story="US-903")

    def test_the_target_check_takes_exactly_one_of_story_path_and_all(self):
        with self.assertRaises(AdlcError):
            self.target()
        with self.assertRaises(AdlcError):
            self.target(story="US-901", everything=True)
        with self.assertRaises(AdlcError) as caught:
            self.target(path=self.work())
        self.assertIn("pass --all", str(caught.exception))
        self.assertEqual(self.target(everything=True), self.work())

    def test_the_command_reports_a_refusal_as_bad_input_and_removes_nothing(self):
        kept = self.write(".adlc/local/work/US-901/a.txt", "1")
        code, _, err = self.adlc("work", "clean", "--path", self.path(".adlc", "local", "readiness"))
        self.assertEqual(code, 2)
        self.assertIn("outside the workspace", err)
        self.assertEqual(self.adlc("work", "clean")[0], 2)
        self.assertTrue(os.path.exists(kept))
        self.assertTrue(os.path.isdir(self.path(".adlc", "local", "readiness")))

    def test_clean_removes_a_link_inside_the_folder_without_following_it(self):
        target = self.write(".adlc/local/work/US-902/kept.txt", "1")
        os.makedirs(self.work("US-901"))
        os.symlink(self.work("US-902"), self.work("US-901", "other"))
        self.ok("work", "clean", "US-901")
        self.assertEqual(os.listdir(self.work("US-901")), [])
        self.assertTrue(os.path.exists(target))

    def test_clean_takes_a_folder_inside_the_workspace_and_all_only_on_request(self):
        self.write(".adlc/local/work/US-901/probe/a.txt", "1")
        self.write(".adlc/local/work/US-901/b.txt", "1")
        self.write(".adlc/local/work/US-902/c.txt", "1")
        self.ok("work", "clean", "--path", self.work("US-901", "probe"))
        self.assertEqual(sorted(os.listdir(self.work("US-901"))), ["b.txt", "probe"])
        self.ok("work", "clean", "--all")
        self.assertEqual(os.listdir(self.work()), [])
        self.assertTrue(os.path.exists(self.path(".adlc", "profile.json")))

    def test_size_per_story_and_in_total(self):
        self.write(".adlc/local/work/US-901/a.txt", "x" * 1500)
        self.write(".adlc/local/work/US-902/b.txt", "x" * 10)
        code, data = self.json("work", "size")
        self.assertEqual(data, {"stories": [{"story": "US-901", "files": 1, "bytes": 1500},
                                            {"story": "US-902", "files": 1, "bytes": 10}], "bytes": 1510})
        self.assertIn("US-901: 1 file(s), 1.5 KB", self.ok("work", "size", "US-901"))

    def test_copy_leaves_out_cache_folders_and_env_files(self):
        for rel in ("src/loans.ts", "node_modules/pkg/index.js", "packages/web/node_modules/x.js", ".git/HEAD",
                    ".next/cache/a", ".env", ".env.local", ".env.example", "packages/web/.env.production", "dist/app.js"):
            self.write(f"services/desk/{rel}", "x")
        code, data = self.json("work", "copy", self.path("services", "desk"), "US-901")
        self.assertEqual(code, 0)
        copied = sorted(os.path.relpath(os.path.join(d, f), data["path"]) for d, _, fs in os.walk(data["path"]) for f in fs)
        self.assertEqual(copied, [".env.example", "dist/app.js", "src/loans.ts"])
        self.assertEqual(data["path"], self.work("US-901", "desk"))
        self.assertEqual(data["left_out"], [".git", ".next", "node_modules", "packages/web/node_modules"])
        self.assertEqual((data["files"], data["env_files_left_out"]), (3, 3))

    def test_copy_takes_a_name_and_an_extra_exclude_and_refuses_to_overwrite(self):
        self.write("services/desk/src/loans.ts", "x")
        self.write("services/desk/dist/app.js", "x")
        self.ok("work", "copy", self.path("services", "desk"), "US-901")
        self.assertEqual(self.adlc("work", "copy", self.path("services", "desk"), "US-901")[0], 2)
        code, data = self.json("work", "copy", self.path("services", "desk"), "US-901", "--name", "desk-2",
                               "--exclude", "dist")
        self.assertEqual((code, data["files"], data["left_out"]), (0, 1, ["dist"]))
        self.assertEqual(self.adlc("work", "copy", self.path("nope"), "US-901")[0], 2)
        self.assertEqual(self.adlc("work", "copy", self.path("services", "desk"), "US-901", "--name", "../x")[0], 2)

    def test_copying_the_vault_itself_leaves_out_the_adlc_folder(self):
        self.write("services/desk/src/loans.ts", "x")
        code, data = self.json("work", "copy", self.root, "US-901", "--name", "vault")
        self.assertEqual(code, 0)
        self.assertIn(".adlc", data["left_out"])
        self.assertFalse(os.path.exists(os.path.join(data["path"], ".adlc")))
        self.assertTrue(os.path.exists(os.path.join(data["path"], "services", "desk", "src", "loans.ts")))


if __name__ == "__main__":
    unittest.main()
