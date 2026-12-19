import json
import os
import tempfile
import unittest

from adlc.tests.helpers import TODAY, VaultCase, run


class Init(VaultCase):
    def test_init_in_an_empty_folder_then_validate_passes(self):
        for rel in (".adlc/profile.json", ".adlc/workflows", ".adlc/local/runs", ".adlc/local/work",
                    "wiki/capabilities", "wiki/changes/archive", "wiki/decisions"):
            self.assertTrue(os.path.exists(self.path(rel)), rel)
        self.assertEqual(self.profile(), {"schema": "adlc.profile/1", "project": "library"})
        self.assertIn("is valid", self.ok("profile", "validate"))
        with open(self.path(".gitignore")) as f:
            self.assertEqual(f.read(), ".adlc/local/\n")

    def test_init_twice_keeps_the_profile_and_adds_no_second_ignore_line(self):
        self.ok("profile", "set", "phase", "design")
        code, data = run("init", "--vault", self.root, "--json")[:2]
        data = json.loads(data)
        self.assertEqual(code, 0)
        self.assertEqual(data["created"], [])
        self.assertEqual(self.profile()["phase"], "design")
        with open(self.path(".gitignore")) as f:
            self.assertEqual(f.read().count(".adlc/local"), 1)

    def test_ignore_line_is_appended_to_an_existing_file_and_a_whole_folder_ignore_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, ".gitignore"), "w") as f:
                f.write("node_modules")
            self.assertEqual(run("init", "--vault", d, "--no-wiki")[0], 0)
            with open(os.path.join(d, ".gitignore")) as f:
                self.assertEqual(f.read(), "node_modules\n.adlc/local/\n")
            self.assertFalse(os.path.exists(os.path.join(d, "wiki")))
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, ".gitignore"), "w") as f:
                f.write(".adlc/\n")
            code, _, err = run("init", "--vault", d)
            self.assertEqual(code, 2)
            self.assertIn("hides the committed profile", err)

    def test_init_writes_the_git_attributes_once_and_keeps_what_is_there(self):
        with open(self.path(".gitattributes")) as f:
            self.assertEqual(f.read(), "* text=auto eol=lf\nwiki/meta/log.md merge=union\n")
        self.assertEqual(json.loads(run("init", "--vault", self.root, "--json")[1])["created"], [])
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, ".gitattributes"), "w") as f:
                f.write("*.png binary\n*   text=auto  eol=lf")
            self.assertEqual(run("init", "--vault", d, "--no-wiki")[0], 0)
            with open(os.path.join(d, ".gitattributes")) as f:
                self.assertEqual(f.read(), "*.png binary\n*   text=auto  eol=lf\nwiki/meta/log.md merge=union\n")

    def test_the_vault_is_found_from_a_folder_below_it_and_missing_one_is_bad_input(self):
        os.makedirs(self.path("services", "desk", "src"))
        code, out, _ = run("profile", "show", "project", cwd=self.path("services", "desk", "src"))
        self.assertEqual((code, out), (0, "library\n"))
        with tempfile.TemporaryDirectory() as d:
            code, _, err = run("profile", "show", cwd=d)
            self.assertEqual(code, 2)
            self.assertIn("no .adlc folder", err)

    def test_bad_arguments_exit_2(self):
        self.assertEqual(run("profile", "frobnicate")[0], 2)
        self.assertEqual(run()[0], 2)


class Profile(VaultCase):
    def test_set_takes_json_and_bare_words_and_records_who_gave_the_value(self):
        self.ok("profile", "set", "phase", "iteration", "workspace.ports", "[4100, 4199]")
        self.ok("profile", "set", "risk.tier", "low", "--by", "measured")
        p = self.profile()
        self.assertEqual((p["phase"], p["workspace"]["ports"], p["risk"]["tier"]), ("iteration", [4100, 4199], "low"))
        self.assertEqual(p["set_by"]["phase"], {"by": "operator", "on": TODAY})
        self.assertEqual(p["set_by"]["risk.tier"], {"by": "measured", "on": TODAY})

    def test_a_value_the_schema_refuses_is_not_written(self):
        before = self.profile()
        for pairs, text in ((("phase", "someday"), "phase must be one of"),
                            (("workspace.ports", "[4199, 4100]"), "first port must not be above"),
                            (("colour", "blue"), "colour is not a known field"),
                            (("services.desk.gates.unit.run", "true"), "services.desk.path is required"),
                            (("services.my.desk", '{"path": "x"}'), "services.my.desk is not a known field")):
            code, _, err = self.adlc("profile", "set", *pairs)
            self.assertEqual(code, 2, pairs)
            self.assertIn(text, err)
        self.assertEqual(self.profile(), before)

    def test_set_refuses_the_fields_a_script_owns(self):
        self.fill()
        for path in ("schema", "set_by", "set_by.phase", "services.desk.gates.unit.verified"):
            self.assertEqual(self.adlc("profile", "set", path, '"x"')[0], 2, path)
        self.assertEqual(self.adlc("profile", "set", "phase")[0], 2)

    def test_verified_cannot_be_written_through_a_parent_and_is_reset_when_the_command_changes(self):
        self.fill()
        self.ok("profile", "set", "services.desk.gates.unit", '{"run": "true", "verified": "2026-01-01"}')
        self.assertIsNone(self.profile()["services"]["desk"]["gates"]["unit"]["verified"])
        self.ok("profile", "verify-gates")
        self.assertEqual(self.profile()["services"]["desk"]["gates"]["unit"]["verified"], TODAY)
        self.ok("profile", "set", "phase", "design")  # another field: the stamp stays
        self.assertEqual(self.profile()["services"]["desk"]["gates"]["unit"]["verified"], TODAY)
        out = self.ok("profile", "set", "services.desk.gates.unit.run", "true && true")
        self.assertIn("unverified again", out)
        self.assertIsNone(self.profile()["services"]["desk"]["gates"]["unit"]["verified"])

    def test_unset_removes_the_field_and_its_set_by_entries(self):
        self.fill()
        self.ok("profile", "set", "risk.tier", "high")
        self.ok("profile", "set", "--unset", "risk")
        p = self.profile()
        self.assertNotIn("risk", p)
        self.assertFalse([k for k in p["set_by"] if k.startswith("risk")])
        self.assertEqual(self.adlc("profile", "set", "--unset", "risk")[0], 2)

    def test_show_prints_fields_one_path_and_what_is_not_set(self):
        self.ok("profile", "set", "phase", "design")
        out = self.ok("profile", "show")
        self.assertIn(f'phase = "design"   (operator, {TODAY})', out)
        self.assertIn("not set: autonomy, risk", out)
        self.assertIn("design, toolset", out)
        self.assertEqual(self.ok("profile", "show", "phase"), "design\n")
        code, data = self.json("profile", "show", "risk.tier")
        self.assertEqual((code, data), (1, {"path": "risk.tier", "set": False}))
        code, data = self.json("profile", "show")
        self.assertEqual(data["profile"]["phase"], "design")
        self.assertIn("services", data["not_set"])

    def test_validate_reports_each_problem_with_its_path(self):
        self.write(".adlc/profile.json", json.dumps({"schema": "adlc.profile/1", "project": "library", "phase": "soon",
                                                    "services": {"desk": {"layers": ["unit", "smoke"]}}}))
        code, data = self.json("profile", "validate")
        self.assertEqual(code, 1)
        fields = [e["field"] for e in data["errors"]]
        self.assertEqual(fields, ["phase", "services.desk.path", "services.desk.layers[1]"])
        self.write(".adlc/profile.json", "{not json")
        self.assertEqual(self.adlc("profile", "validate")[0], 2)

    def test_verify_gates_runs_in_the_service_folder_with_the_gate_env_and_stamps_only_exit_0(self):
        self.fill()
        self.ok("profile", "set", "services.desk.gates",
                json.dumps({"unit": {"run": "test \"$(basename \"$PWD\")\" = desk"},
                            "e2e": {"run": "test \"$PORT\" = 4110", "env": {"PORT": "4110"}},
                            "lint": {"run": "echo two problems >&2; exit 3"}}))
        code, data = self.json("profile", "verify-gates")
        self.assertEqual(code, 1)
        by = {g["gate"]: g for g in data["gates"]}
        self.assertEqual((by["unit"]["exit_code"], by["e2e"]["exit_code"], by["lint"]["exit_code"]), (0, 0, 3))
        self.assertEqual(by["lint"]["output_tail"], ["two problems"])
        gates = self.profile()["services"]["desk"]["gates"]
        self.assertEqual((gates["unit"]["verified"], gates["e2e"]["verified"], gates["lint"]["verified"]), (TODAY, TODAY, None))
        self.assertEqual((data["verified"], data["failed"]), (2, 1))

    def test_verify_gates_can_be_narrowed_and_a_failing_run_removes_an_old_stamp(self):
        self.fill()
        self.ok("profile", "verify-gates", "--service", "desk", "--gate", "unit")
        self.write("services/desk/fail", "")
        self.ok("profile", "set", "services.desk.gates.lint.run", "true")  # a bare `true` is a command here
        self.assertEqual(self.profile()["services"]["desk"]["gates"]["lint"]["run"], "true")
        code, data = self.json("profile", "verify-gates", "--gate", "lint")
        self.assertEqual((code, len(data["gates"])), (0, 1))
        self.assertEqual(self.adlc("profile", "verify-gates", "--gate", "nope")[0], 2)
        os.remove(self.path("services", "desk", "fail"))
        os.rmdir(self.path("services", "desk"))
        code, out, _ = self.adlc("profile", "verify-gates")
        self.assertEqual(code, 1)
        self.assertIn("the service path does not exist", out)
        self.assertIsNone(self.profile()["services"]["desk"]["gates"]["unit"]["verified"])

    def test_a_command_that_does_not_end_is_a_failure(self):
        self.fill()
        self.ok("profile", "set", "services.desk.gates.unit.run", "sleep 5")
        code, data = self.json("profile", "verify-gates", "--timeout", "1")
        self.assertEqual(code, 1)
        self.assertEqual(data["gates"][0]["why"], "no exit after 1 s")


if __name__ == "__main__":
    unittest.main()
