"""The run engine, on copies of the fixture vault. Worker and skill steps are stubs: the test
records their results. Script steps and check gates run their real commands."""
import json
import os
import re
import shlex
import subprocess
import unittest

from adlc import cli, expr, pages, run, schema
from adlc.tests.helpers import TODAY, FixtureCase

STORY = "wiki/changes/EPIC-901/US-901"
EPIC = "wiki/changes/EPIC-901/EPIC-901.md"
CODE_WIKI = "services/desk/wiki/changes/EPIC-901/US-901"
WHO = "the head librarian"


class RunCase(FixtureCase):
    def setUp(self):
        super().setUp()
        subprocess.run(["git", "init", "-q", self.path("services", "desk")], check=True)
        self.ok("profile", "verify-gates")

    def start(self, *extra):
        code, data = self.json("run", "start", "--epic", "EPIC-901", "--story", "US-901", *extra)
        self.assertEqual(code, 0, data)
        return data

    def keys(self, data):
        return [d["key"] for d in data["ready"]]

    def step(self, *argv):
        code, data = self.json("run", *argv)
        return data

    def state(self, rid=None):
        rid = rid or os.listdir(self.path(".adlc", "local", "runs"))[0]
        with open(self.path(".adlc", "local", "runs", rid, "state.json")) as f:
            return json.load(f)

    def to_build(self):
        """Walk the head of the delivery workflow: open, contract, the two gates."""
        self.start()
        self.step("exec", "open")
        self.step("record", "contract")
        self.step("exec", "delta-check")
        return self.step("gate", "contract-gate", "approve", "--by", WHO)

    def review(self, verdict, *sets):
        self.write(f"{CODE_WIKI}/review.md", "# US-901 review\n")
        return self.step("record", "review[desk]", "--set", f"verdict={verdict}", *sets)


class Walk(RunCase):
    def test_a_delivery_run_reaches_the_end(self):
        data = self.start()
        self.assertEqual((data["workflow"], data["status"], self.keys(data), data["readiness"]),
                         ("delivery@1.0.0", "running", ["open"], "yes"))
        self.assertEqual(self.keys(self.step("exec", "open")), ["contract"])
        self.assertEqual(pages.frontmatter(self.read(f"{STORY}/US-901.md"))["status"], "in-progress")
        data = self.step("record", "contract")
        self.assertEqual((self.keys(data), data["ready"][0]["check"]), (["delta-check"], "adlc delta check US-901"))
        data = self.step("exec", "delta-check")
        self.assertEqual((data["status"], self.keys(data), data["ready"][0]["who"]), ("paused", ["contract-gate"], "operator"))
        data = self.step("gate", "contract-gate", "approve", "--by", WHO)
        self.assertEqual(data["ready"][0], {"key": "build[desk]", "id": "build", "type": "worker", "item": "desk",
                                            "description": "Build the contract's rows in this service.", "worker": "builder",
                                            "action": "dispatch the worker and wait for its report", "model": "inherit"})
        self.assertEqual(self.keys(self.step("record", "build[desk]")), ["snapshot[desk]"])
        data = self.step("exec", "snapshot[desk]")
        self.assertEqual((self.keys(data), data["ready"][0]["produces"]), (["review[desk]"], [f"{CODE_WIKI}/review.md"]))
        data = self.review("approved")
        self.assertEqual(self.keys(data), ["cheap-gates[desk]"])
        self.assertEqual(self.keys(self.step("exec", "cheap-gates[desk]")), ["all-gates[desk]"])
        self.assertEqual(self.keys(self.step("exec", "all-gates[desk]")), ["commit"])
        self.assertEqual(self.keys(self.step("record", "commit")), ["delta-merge"])
        self.assertEqual(self.keys(self.step("exec", "delta-merge")), ["close"])
        data = self.step("exec", "close")
        self.assertEqual((data["status"], data["ready"], data["at"]), ("completed", [], None))
        fm = pages.frontmatter(self.read(f"{STORY}/US-901.md"))
        self.assertEqual((fm["status"], fm["merged"]), ("done", TODAY))
        self.assertIn("up to five loans at once", self.read("wiki/capabilities/Borrow a book.md"))
        state = self.state()
        self.assertEqual(schema.check(state, "run"), [])
        by = {k: e.get("status") for k, e in state["steps"].items()}
        self.assertEqual({k for k, s in by.items() if s == "skipped"},
                         {"census", "design-brief", "test[desk]", "footprint[desk]", "design-review[desk]", "design-gate[desk]",
                          "verify[desk]", "verify-gate[desk]", "reconcile"})
        self.assertTrue(all(s in ("completed", "skipped") for s in by.values()))
        self.assertEqual(state["steps"]["commit-gate"]["by"], "check")
        self.assertEqual(self.adlc("run", "next")[0], 2)  # no open run is left

    def test_a_service_without_an_end_to_end_layer_skips_test_with_the_condition_recorded(self):
        self.to_build()
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        steps = self.state()["steps"]
        self.assertEqual(steps["test[desk]"], {"status": "skipped", "why": "'e2e' in service.layers"})
        self.assertEqual(steps["footprint[desk]"]["status"], "skipped")
        self.assertIn("  skip test[desk]: 'e2e' in service.layers", self.ok("run", "status"))

    def test_a_service_with_the_layer_runs_the_tester_and_the_footprint_check(self):
        self.ok("profile", "set", "services.desk.layers", '["unit", "e2e"]', "services.desk.gates.e2e.run", "true",
                "services.desk.runnable", "true")
        self.ok("profile", "verify-gates")
        self.to_build()
        self.step("record", "build[desk]")
        self.assertEqual(self.keys(self.step("exec", "snapshot[desk]")), ["test[desk]"])
        self.write("services/desk/src/loans.test.ts", "test('x', () => {});\n")
        self.assertEqual(self.keys(self.step("record", "test[desk]")), ["footprint[desk]"])
        self.assertEqual(self.keys(self.step("exec", "footprint[desk]")), ["review[desk]"])
        self.review("approved")
        data = self.step("exec", "cheap-gates[desk]")
        self.assertEqual((self.keys(data), data["ready"][0]["produces"]), (["verify[desk]"], [f"{CODE_WIKI}/verification.md"]))

    def test_a_footprint_violation_stops_the_run_and_resume_runs_the_check_again(self):
        self.ok("profile", "set", "services.desk.layers", '["unit", "e2e"]', "services.desk.gates.e2e.run", "true")
        self.ok("profile", "verify-gates")
        self.to_build()
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.write("services/desk/src/loans.ts", "export const due = 21;\n")  # the tester touched app code
        self.step("record", "test[desk]")
        code, data = self.json("run", "exec", "footprint[desk]")
        self.assertEqual((code, data["status"], data["at"], data["exit_code"]), (1, "failed", "footprint[desk]", 1))
        self.assertIn("VIOLATION A src/loans.ts", "\n".join(self.state()["steps"]["footprint[desk]"]["output_tail"]))
        self.assertEqual(self.json("run", "next")[0], 1)
        os.remove(self.path("services", "desk", "src", "loans.ts"))
        data = self.step("resume")
        self.assertEqual((data["status"], self.keys(data)), ("running", ["footprint[desk]"]))
        self.assertEqual(self.keys(self.step("exec", "footprint[desk]")), ["review[desk]"])

    def runnable(self):
        self.ok("profile", "set", "services.desk.runnable", "true")
        self.ok("profile", "verify-gates")
        self.to_build()

    def to_verify(self):
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.review("approved")
        return self.step("exec", "cheap-gates[desk]")

    def verify(self, verdict):
        self.write(f"{CODE_WIKI}/verification.md", "# US-901 verification\n")
        return self.step("record", "verify[desk]", "--set", f"verdict={verdict}")

    def test_a_failed_verification_returns_to_build_and_a_pass_goes_on(self):
        self.runnable()
        self.assertEqual(self.keys(self.to_verify()), ["verify[desk]"])
        data = self.verify("fail")
        self.assertEqual((data["status"], self.keys(data)), ("running", ["build[desk]"]))
        self.assertEqual(self.state()["rounds"], {"verify-gate[desk]": 2})
        self.assertEqual(self.keys(self.to_verify()), ["verify[desk]"])
        self.assertEqual(self.keys(self.verify("pass")), ["all-gates[desk]"])
        self.assertEqual(self.state()["steps"]["verify-gate[desk]"]["verdict"], "pass")

    def test_a_third_failed_verification_stops_for_the_operator_and_no_verdict_stops_at_the_gate(self):
        self.runnable()
        for _ in (1, 2):
            self.to_verify()
            self.verify("fail")
        self.to_verify()
        data = self.verify("fail")
        self.assertEqual((data["status"], data["at"]), ("failed", "verify-gate[desk]"))
        self.assertEqual(data["why"], "fail in round 3 of 3: stopped for the operator")

    def test_a_verification_with_no_verdict_stops_the_run_at_the_gate(self):
        self.runnable()
        self.to_verify()
        self.write(f"{CODE_WIKI}/verification.md", "# verification\n")
        code, data = self.json("run", "record", "verify[desk]")
        self.assertEqual((data["status"], data["at"]), ("failed", "verify-gate[desk]"))
        self.assertIn("steps.verify.verdict is None, not one of: pass, fail", data["why"])

    def test_a_design_review_that_asks_for_changes_returns_to_build(self):
        self.edit(f"{STORY}/US-901.md", "kind: feature\n", "kind: feature\nui: true\n")
        self.ok("profile", "set", "design", '{"system": "design-system"}')
        self.start()
        self.step("exec", "open")
        self.step("record", "contract")
        self.step("exec", "delta-check")
        data = self.step("gate", "contract-gate", "approve", "--by", WHO)
        self.assertEqual(self.keys(data), ["design-brief"])
        self.write(f"{STORY}/design-brief.md", "# US-901 design brief\n")
        self.assertEqual(self.keys(self.step("record", "design-brief")), ["build[desk]"])
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.assertEqual(self.keys(self.review("approved")), ["design-review[desk]"])
        data = self.step("record", "design-review[desk]", "--set", "verdict=changes-requested")
        self.assertEqual((data["status"], self.keys(data)), ("running", ["build[desk]"]))
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.review("approved")
        data = self.step("record", "design-review[desk]", "--set", "verdict=approved")
        self.assertEqual(self.keys(data), ["cheap-gates[desk]"])

    def test_a_rejected_review_returns_to_build_and_stops_after_three_rounds(self):
        self.to_build()
        for round_no in (1, 2):
            self.step("record", "build[desk]")
            self.step("exec", "snapshot[desk]")
            data = self.review("changes-requested")
            self.assertEqual((data["status"], self.keys(data)), ("running", ["build[desk]"]), round_no)
            self.assertEqual(data["ready"][0].get("round"), None)
            self.assertEqual(self.state()["rounds"], {"review-gate[desk]": round_no + 1})
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        code, data = self.json("run", "record", "review[desk]", "--set", "verdict=changes-requested")
        self.assertEqual((code, data["status"], data["at"]), (0, "failed", "review-gate[desk]"))
        self.assertEqual(data["why"], "changes-requested in round 3 of 3: stopped for the operator")
        self.assertEqual(self.keys(self.step("next")), [])
        # one more round is the operator's call, with a name
        code, _, err = self.adlc("run", "resume")
        self.assertEqual(code, 2)
        self.assertIn("one more round is the operator's call", err)
        data = self.step("resume", "--by", WHO)
        self.assertEqual((data["status"], self.keys(data)), ("running", ["build[desk]"]))
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.assertEqual(self.keys(self.review("approved")), ["cheap-gates[desk]"])
        self.assertEqual(self.state()["steps"]["review-gate[desk]"]["round"], 4)

    def test_a_review_with_no_verdict_stops_the_run_at_the_gate(self):
        self.to_build()
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.write(f"{CODE_WIKI}/review.md", "# review\n")
        code, data = self.json("run", "record", "review[desk]")
        self.assertEqual((data["status"], data["at"]), ("failed", "review-gate[desk]"))
        self.assertIn("steps.review.verdict is None, not one of: approved, changes-requested", data["why"])

    def test_a_run_interrupted_at_a_gate_resumes_at_that_gate(self):
        self.start()
        self.step("exec", "open")
        self.step("record", "contract")
        self.step("exec", "delta-check")
        before = self.state()
        self.assertEqual((before["status"], before["at"]), ("paused", "contract-gate"))
        for action in ("next", "resume"):  # a new session: nothing but the run folder remembers
            code, data = self.json("run", action)
            self.assertEqual((code, data["status"], self.keys(data)), (0, "paused", ["contract-gate"]), action)
        after = self.state()
        self.assertEqual({k: e["status"] for k, e in after["steps"].items()}, {k: e["status"] for k, e in before["steps"].items()})
        self.assertEqual(after["steps"]["open"]["ended"], before["steps"]["open"]["ended"])  # nothing ran again
        self.assertEqual(self.keys(self.step("gate", "contract-gate", "approve", "--by", WHO)), ["build[desk]"])

    def test_status_reads_nothing_but_the_run_folder(self):
        self.to_build()
        self.write(".adlc/profile.json", "{broken")
        os.rename(self.path("wiki"), self.path("wiki-gone"))
        code, data = self.json("run", "status")
        self.assertEqual((code, data["status"], data["at"]), (0, "running", "build[desk]"))
        self.assertEqual([(s["key"], s["status"]) for s in data["steps"]][:8],
                         [("open", "completed"), ("census", "skipped"), ("contract", "completed"), ("delta-check", "completed"),
                          ("contract-gate", "completed"), ("design-brief", "skipped"), ("services", "running"), ("build[desk]", "running")])
        self.assertEqual(data["steps"][4]["by"], WHO)
        self.assertEqual(self.adlc("run", "next")[0], 2)  # and everything else does need the project

    def test_the_gate_verdict_is_written_on_the_epic_page(self):
        self.to_build()
        self.assertIn(f"- Gate contract-gate [[US-901]]: approve by {WHO} on {TODAY}\n", self.read(EPIC))
        self.assertEqual(self.json("lint")[0], 0)


class Records(RunCase):
    def test_a_step_is_not_complete_until_its_files_exist(self):
        self.start()
        self.step("exec", "open")
        os.remove(self.path(STORY, "contract.md"))
        code, data = self.json("run", "record", "contract")
        self.assertEqual((code, data["recorded"], data["missing"]), (1, False, [f"{STORY}/contract.md"]))
        self.assertEqual(self.keys(self.step("next")), ["contract"])
        self.write(f"{STORY}/contract.md", "# contract\n")
        self.assertEqual(self.keys(self.step("record", "contract")), ["delta-check"])
        self.assertEqual(self.state()["steps"]["contract"]["produced"], [f"{STORY}/contract.md"])

    def test_each_kind_of_step_is_closed_only_by_its_own_command(self):
        self.start()
        for argv, text in ((("record", "open"), "is a script"), (("record", "contract"), "is not what the run waits for"),
                           (("gate", "open", "approve", "--by", WHO), "is not a gate"), (("record", "nope"), "it waits for: open")):
            code, _, err = self.adlc("run", *argv)
            self.assertEqual(code, 2, argv)
            self.assertIn(text, err)
        self.step("exec", "open")
        self.assertIn("has no command to run", self.adlc("run", "exec", "contract")[2])
        self.step("record", "contract")
        self.assertIn("decided by its check", self.adlc("run", "gate", "delta-check", "pass", "--by", WHO)[2])
        self.assertIn("is a gate", self.adlc("run", "record", "delta-check")[2])
        self.step("exec", "delta-check")
        self.assertIn("the operator's gate", self.adlc("run", "exec", "contract-gate")[2])
        self.assertIn("takes one of: approve, reject", self.adlc("run", "gate", "contract-gate", "maybe", "--by", WHO)[2])
        self.assertEqual(self.adlc("run", "gate", "contract-gate", "approve")[0], 2)  # no name, no verdict

    def test_a_failing_check_returns_to_the_step_that_can_fix_it(self):
        self.start()
        self.step("exec", "open")
        self.edit(f"{STORY}/US-901.md", "base: e11e86", "base: 000000")
        self.step("record", "contract")
        code, data = self.json("run", "exec", "delta-check")
        self.assertEqual((code, data["status"], self.keys(data), data["exit_code"]), (0, "running", ["contract"], 1))
        self.assertEqual(data["ready"][0]["round"] if "round" in data["ready"][0] else 1, 1)
        self.edit(f"{STORY}/US-901.md", "base: 000000", "base: e11e86")
        self.step("record", "contract")
        data = self.step("exec", "delta-check")
        self.assertEqual(self.keys(data), ["contract-gate"])
        self.assertEqual(self.state()["steps"]["delta-check"]["round"], 2)

    def test_an_operator_rejection_returns_to_the_contract_and_a_failed_step_runs_again_on_resume(self):
        self.start()
        self.step("exec", "open")
        self.step("record", "contract")
        self.step("exec", "delta-check")
        data = self.step("gate", "contract-gate", "reject", "--by", WHO, "--note", "the limit is per branch")
        self.assertEqual(self.keys(data), ["contract"])
        self.assertIn(f"- Gate contract-gate [[US-901]]: reject by {WHO}", self.read(EPIC))
        code, data = self.json("run", "record", "contract", "--status", "failed", "--why", "the spec contradicts itself")
        self.assertEqual((code, data["status"], data["why"]), (1, "failed", "the spec contradicts itself"))
        data = self.step("resume")
        self.assertEqual((data["status"], self.keys(data)), ("running", ["contract"]))
        log = [json.loads(line)["event"] for line in self.read(f".adlc/local/runs/{data['run']}/log.jsonl").splitlines()]
        for event in ("started", "reached", "exec", "completed", "verdict", "returned", "failed", "retry", "resumed"):
            self.assertIn(event, log)

    def test_values_a_step_records_are_read_by_later_conditions(self):
        self.to_build()
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.review("approved", "--set", "plan_impact=true")
        self.assertEqual(self.state()["steps"]["review[desk]"]["out"], {"verdict": "approved", "plan_impact": True})
        self.step("exec", "cheap-gates[desk]")
        self.step("exec", "all-gates[desk]")
        self.step("record", "commit")
        self.step("exec", "delta-merge")
        data = self.step("exec", "close")
        self.assertEqual((data["status"], data["ready"][0]["key"], data["ready"][0]["packet"]), ("running", "reconcile", ["reconcile"]))
        self.assertEqual(self.step("record", "reconcile")["status"], "completed")

    def test_abort_and_list(self):
        self.start()
        self.assertEqual(self.adlc("run", "abort")[0], 2)
        data = self.step("abort", "--by", WHO, "--why", "the epic was dropped")
        self.assertEqual((data["status"], data["why"]), ("aborted", f"aborted by {WHO}: the epic was dropped"))
        self.assertEqual(self.adlc("run", "resume", "--run", data["run"])[0], 2)
        second = self.start()
        self.assertEqual(second["run"], f"{TODAY}-US-901-2")
        code, listing = self.json("run", "list")
        self.assertEqual([(r["run"], r["status"]) for r in listing["runs"]],
                         [(f"{TODAY}-US-901-1", "aborted"), (f"{TODAY}-US-901-2", "running")])
        self.assertEqual(self.json("run", "status", "--run", f"{TODAY}-US-901-1")[1]["status"], "aborted")


class Start(RunCase):
    def test_a_run_does_not_start_on_a_no_and_starts_on_an_accepted_yes_if(self):
        self.ok("profile", "set", "services.desk.gates.unit.run", "sh check.sh && true")  # changed: unverified again
        code, data = self.json("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        self.assertEqual((code, data["started"], data["readiness"]), (1, False, "no"))
        self.assertFalse(os.path.isdir(self.path(".adlc", "local", "runs")))
        self.ok("profile", "verify-gates")
        self.ok("profile", "set", "--unset", "models")
        code, data = self.json("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        self.assertEqual((code, data["readiness"]), (1, "yes-if, not accepted"))
        self.ok("ready", "--epic", "EPIC-901", "--accept", WHO)
        self.assertEqual(self.start()["readiness"], f"yes-if, accepted by {WHO}")

    def test_the_manual_workflow_warns_and_starts(self):
        self.ok("profile", "set", "autonomy", "assisted", "services.desk.gates.unit.run", "sh check.sh && true")
        code, out, _ = self.adlc("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        self.assertEqual(code, 0)
        self.assertIn("workflow manual 1.0.0, chosen from the profile", out)
        self.assertIn("warning: the readiness verdict is no; this workflow starts anyway", out)
        self.assertEqual(self.keys(self.step("record", "context")), ["work"])
        data = self.step("gate", "work", "dropped", "--by", WHO)
        self.assertEqual(data["status"], "aborted")

    def test_the_profile_chooses_the_workflow_and_the_operator_may_name_another(self):
        self.assertEqual(self.start()["workflow"], "delivery@1.0.0")
        self.assertEqual(self.state()["chosen_by"], "profile")
        self.step("abort", "--by", WHO)
        self.assertEqual(self.start("--workflow", "manual")["workflow"], "manual@1.0.0")
        self.assertEqual(self.state(f"{TODAY}-US-901-2")["chosen_by"], "operator")
        self.ok("profile", "set", "phase", "monitoring")
        self.step("abort", "--by", WHO)
        code, _, err = self.adlc("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        self.assertEqual(code, 2)
        self.assertIn("no workflow applies to phase 'monitoring' and autonomy 'delegated'", err)

    def test_bad_starts(self):
        self.start()
        for argv, text in ((("--epic", "EPIC-901", "--story", "US-901"), "already has an open run"),
                           (("--epic", "EPIC-901", "--story", "US-999"), "no open story folder for US-999"),
                           (("--epic", "EPIC-900", "--story", "US-902"), "US-902 is in EPIC-901, not EPIC-900"),
                           (("--epic", "EPIC-901"), "needs --story"),
                           (("--epic", "EPIC-901", "--story", "US-902", "--input", "colour=blue"), "takes no input colour"),
                           (("--workflow", "nope"), "no workflow 'nope'"),
                           (("--workflow", "research", "--input", "topic=fines", "--input", "broad=maybe"), "input broad must be boolean")):
            code, _, err = self.adlc("run", "start", *argv)
            self.assertEqual(code, 2, argv)
            self.assertIn(text, err)

    def test_a_story_on_two_services_has_a_lane_each(self):
        os.makedirs(self.path("services", "web"))
        self.ok("profile", "set", "services.web", '{"path": "services/web", "layers": ["unit"], "gates": {"unit": {"run": "true"}}}')
        self.ok("profile", "verify-gates")
        self.edit(f"{STORY}/US-901.md", "services: [desk]", "services: [desk, web]")
        data = self.to_build()
        self.assertEqual(self.keys(data), ["build[desk]", "build[web]"])
        data = self.step("record", "build[2]")  # the second item, by its number
        self.assertEqual(self.keys(data), ["build[desk]", "snapshot[web]"])
        self.assertEqual(self.state()["fanout"], {"services": ["desk", "web"]})

    def test_a_high_risk_story_makes_the_commit_gate_the_operators(self):
        self.edit(f"{STORY}/US-901.md", "kind: feature", "kind: feature\nrisk: high")
        self.to_build()
        self.step("record", "build[desk]")
        self.step("exec", "snapshot[desk]")
        self.review("approved")
        self.step("exec", "cheap-gates[desk]")
        data = self.step("exec", "all-gates[desk]")
        self.assertEqual((data["status"], self.keys(data), data["ready"][0]["who"]), ("paused", ["commit-gate"], "operator"))
        data = self.step("gate", "commit-gate", "reject", "--by", WHO)
        self.assertEqual((data["status"], data["at"]), ("failed", "commit-gate"))


class Research(RunCase):
    def test_a_fan_out_over_what_an_earlier_step_recorded(self):
        code, data = self.json("run", "start", "--workflow", "research", "--input", "topic=late fines")
        self.assertEqual((code, self.keys(data), data["readiness"]), (0, ["plan"], "not asked for"))
        data = self.step("record", "plan", "--set", 'questions=["how are fines capped", "who waives a fine"]')
        self.assertEqual(self.keys(data), ["answer[how are fines capped]", "answer[who waives a fine]"])
        self.assertEqual(self.state()["steps"]["plan-gate"], {"status": "skipped", "why": "inputs.broad"})
        self.assertTrue(data["ready"][0]["fork"])
        self.step("record", "answer[1]")
        data = self.step("record", "answer[who waives a fine]")
        self.assertEqual(self.keys(data), ["verify"])
        self.step("record", "verify")
        self.assertEqual(self.step("record", "synthesize")["status"], "completed")

    def test_a_broad_topic_gets_the_gate_and_an_empty_list_skips_the_fan_out(self):
        self.json("run", "start", "--workflow", "research", "--input", "topic=fines", "--input", "broad=true")
        data = self.step("record", "plan", "--set", "questions=[]")
        self.assertEqual((data["status"], self.keys(data)), ("paused", ["plan-gate"]))
        data = self.step("gate", "plan-gate", "approve", "--by", WHO)
        self.assertEqual(self.keys(data), ["verify"])
        self.assertEqual(self.state()["steps"]["answers"], {"status": "skipped", "why": "steps.plan.questions is empty"})


class Workflows(RunCase):
    def override(self, changes, base="1.0.0"):
        self.write(".adlc/workflows/delivery.json", json.dumps(
            {"schema": "adlc.workflow-override/1", "id": "delivery", "base": base, "why": "a small library", "changes": changes}))

    def test_the_shipped_workflows_are_sound_and_name_only_commands_that_exist(self):
        self.assertEqual(run.shipped_ids(), ["delivery", "discovery", "manual", "research"])
        ctx = {"inputs": {"story": "US-901", "epic": "EPIC-901", "old_vault": "/an old/vault"}, "service": {"name": "desk"}}
        commands = 0
        for wid in run.shipped_ids():
            with open(os.path.join(run.SHIPPED, f"{wid}.json")) as f:
                workflow = json.load(f)
            self.assertEqual(run.problems(workflow), [], wid)
            for step, _, _ in run.all_steps(workflow):
                command = step.get("run") or step.get("check")
                if not command:
                    continue
                commands += 1
                words = shlex.split(expr.fill(command, ctx))
                self.assertEqual(words[0], "adlc", command)
                parsed = cli.parser().parse_args(words[1:])  # exits when the subcommand or an option does not exist
                self.assertTrue(hasattr(parsed, "run"), command)
        self.assertEqual(commands, 20)

    def test_problems_names_what_a_schema_cannot_see(self):
        with open(os.path.join(run.SHIPPED, "delivery.json")) as f:
            wf = json.load(f)
        wf["steps"][3]["on_reject"] = "commit"                      # a later step
        wf["steps"][2]["if"] = "story.scope =="
        wf["steps"][6]["steps"][0]["id"] = "open"                   # used twice
        wf["steps"][6]["steps"][5].pop("verdict_from")              # a check gate with no check
        wf["steps"][8]["max_rounds"] = 2                            # with on_reject stop
        text = "\n".join(run.problems(wf))
        for part in ("delta-check: on_reject names commit, which is not an earlier step", "contract.if: condition",
                     "step id open is used twice", "review-gate: a gate decided by a check needs",
                     "review-gate: on_reject names build", "commit-gate: max_rounds needs an on_reject that returns"):
            self.assertIn(part, text)

    def test_a_project_override_is_applied_on_top_of_the_shipped_workflow(self):
        self.override([{"op": "remove", "step": "design-brief"},
                       {"op": "set", "step": "contract-gate", "fields": {"max_rounds": None, "on_reject": "stop"}},
                       {"op": "set", "step": "review-gate", "fields": {"max_rounds": 2}},
                       {"op": "insert", "after": "contract", "new": {"id": "glossary", "type": "skill", "skill": "page-dialect"}},
                       {"op": "insert", "before": "build", "new": {"id": "plan-build", "type": "skill", "skill": "contract"}}])
        code, data = self.json("run", "workflow", "delivery")
        ids = [s["id"] for s in data["workflow"]["steps"]]
        self.assertEqual((data["overridden"], ids[:5]), (True, ["open", "census", "contract", "glossary", "delta-check"]))
        self.assertNotIn("design-brief", ids)
        self.assertEqual([s["id"] for s in data["workflow"]["steps"][6]["steps"]][:2], ["plan-build", "build"])
        gate = data["workflow"]["steps"][5]
        self.assertEqual((gate["id"], gate["on_reject"], "max_rounds" in gate), ("contract-gate", "stop", False))
        self.assertIn("(edited in this project)", self.ok("run", "workflow"))
        self.ok("profile", "set", "review.contract", "check")
        started = self.start()
        self.assertTrue(self.state()["overridden"])
        self.step("exec", "open")
        self.assertEqual(self.keys(self.step("record", "contract")), ["glossary"])
        self.step("record", "glossary")
        data = self.step("exec", "delta-check")  # the contract gate is a check with none of its own: it passes
        self.assertEqual(self.keys(data), ["plan-build[desk]"])
        self.assertEqual(self.state()["steps"]["contract-gate"]["note"], "no check of its own: the gates before it stand")
        self.assertEqual(started["workflow"], "delivery@1.0.0")

    def test_a_run_keeps_the_workflow_it_started_with(self):
        self.start()
        self.override([{"op": "remove", "step": "contract"}])
        self.step("exec", "open")
        self.assertEqual(self.keys(self.step("next")), ["contract"])
        with open(self.path(".adlc", "local", "runs", f"{TODAY}-US-901-1", "workflow.json")) as f:
            self.assertIn("contract", [s["id"] for s in json.load(f)["steps"]])

    def test_an_override_that_does_not_fit_stops_the_start(self):
        for changes, base, text in (([{"op": "remove", "step": "contract"}], "0.9.0", "was written for delivery 0.9.0 and the plugin ships 1.0.0"),
                                    ([{"op": "remove", "step": "nope"}], "1.0.0", "names step nope"),
                                    ([{"op": "set", "step": "contract", "fields": {"type": "loop"}}], "1.0.0", "is not usable"),
                                    ([{"op": "remove", "step": "build"}], "1.0.0", "review-gate: on_reject names build"),
                                    ([{"op": "rename", "step": "build"}], "1.0.0", "does not validate"),
                                    ([{"op": "set", "step": "contract-gate", "fields": {"who": "check"}}], "1.0.0",
                                     "a gate decided by a check needs `check` or `verdict_from`"),
                                    ([{"op": "insert", "new": {"id": "x", "type": "skill", "skill": "y"}}], "1.0.0", "one of `after` and `before`")):
            self.override(changes, base)
            code, _, err = self.adlc("run", "start", "--epic", "EPIC-901", "--story", "US-901")
            self.assertEqual(code, 2, changes)
            self.assertIn(text, err)
        self.assertFalse(os.path.isdir(self.path(".adlc", "local", "runs")))


class Supporting(RunCase):
    def test_footprint_takes_the_service_folder_and_globs_from_the_profile(self):
        self.assertRegex(self.ok("footprint", "snapshot", "--service", "desk", "--story", "US-901"), r"^refs/adlc/US-901/build-1 ")
        self.write("services/desk/src/loans.spec.ts", "x\n")
        self.assertEqual(self.json("footprint", "check", "--service", "desk", "--story", "US-901")[0], 0)
        self.write("services/desk/src/loans.ts", "x\n")
        code, data = self.json("footprint", "check", "--service", "desk", "--story", "US-901")
        self.assertEqual((code, data["clean"]), (1, False))
        self.assertIn("  VIOLATION A src/loans.ts", data["output"])
        self.assertEqual(self.ok("footprint", "diff", "--service", "desk", "--story", "US-901", "--name-only"),
                         "A\tsrc/loans.spec.ts\nA\tsrc/loans.ts\n")
        self.ok("profile", "set", "services.desk.test_globs", '["**/*.spec.*", "src/**"]')
        self.assertEqual(self.adlc("footprint", "check", "--service", "desk", "--story", "US-901")[0], 0)
        self.assertEqual(self.adlc("footprint", "check", "--service", "web", "--story", "US-901")[0], 2)
        self.assertEqual(self.adlc("footprint", "check", "--service", "desk", "--story", "US-999")[0], 2)
        self.assertEqual(self.adlc("footprint", "restore", "--service", "desk", "--story", "US-901")[0], 2)
        self.assertIn("deleted 1 snapshot ref(s)", self.ok("footprint", "clean", "--service", "desk", "--story", "US-901"))

    def test_verify_gates_takes_several_gates_and_can_skip_the_ones_a_service_lacks(self):
        code, data = self.json("profile", "verify-gates", "--service", "desk", "--gate", "lint", "--gate", "unit", "--skip-missing")
        self.assertEqual((code, [g["gate"] for g in data["gates"]]), (0, ["unit"]))
        self.assertEqual(self.json("profile", "verify-gates", "--service", "desk", "--gate", "lint", "--skip-missing")[0], 0)
        self.assertEqual(self.adlc("profile", "verify-gates", "--service", "desk", "--gate", "lint")[0], 2)
        self.assertEqual(self.adlc("profile", "verify-gates", "--service", "web", "--skip-missing")[0], 2)

    def test_index_status_sets_the_status_on_the_page(self):
        code, data = self.json("index", "status", "US-902", "blocked")
        self.assertEqual((data["was"], data["status"]), ("planned", "blocked"))
        self.assertEqual(self.json("index", "resolve", "US-902")[1]["status"], "blocked")
        self.ok("index", "status", "EPIC-901", "done")
        for argv in (("FR-101", "done"), ("US-900", "planned"), ("US-902", "Not A Status"), ("US-999", "done")):
            self.assertEqual(self.adlc("index", "status", *argv)[0], 2, argv)

    def test_the_last_story_done_closes_its_epic_and_moves_it_to_the_archive_in_every_wiki(self):
        self.write(f"{CODE_WIKI}/review.md", "# US-901 review\n")
        code, data = self.json("index", "status", "US-901", "done")
        self.assertNotIn("epic_closed", data)  # US-902 is still planned
        self.assertTrue(os.path.isdir(self.path("wiki/changes/EPIC-901")))
        code, data = self.json("index", "status", "US-902", "done")
        self.assertEqual(code, 0)
        self.assertEqual(data["epic_closed"], {"id": "EPIC-901", "stories": ["US-901", "US-902"],
                                               "moved": ["wiki/changes/archive/EPIC-901", "services/desk/wiki/changes/archive/EPIC-901"]})
        self.assertEqual(data["page"], "changes/archive/EPIC-901/US-902/US-902.md")
        self.assertFalse(os.path.exists(self.path("wiki/changes/EPIC-901")))
        self.assertTrue(os.path.isfile(self.path("services/desk/wiki/changes/archive/EPIC-901/US-901/review.md")))
        epic = self.json("index", "resolve", "EPIC-901")[1]
        self.assertEqual((epic["status"], epic["archived"], epic["page"]), ("done", True, "changes/archive/EPIC-901/EPIC-901.md"))
        self.assertEqual(self.json("index", "resolve", "US-901")[1]["service_records"],
                         {"desk": ["services/desk/wiki/changes/archive/EPIC-901/US-901/review.md"]})
        self.assertEqual(self.json("index", "board")[1]["epics"], [])
        self.assertEqual(self.json("index", "build")[1]["problems"], [])
        # a new story for the archived epic is a problem the index names, and it cannot be started
        self.write("wiki/changes/EPIC-901/EPIC-901.md", "---\ntype: epic\nid: EPIC-901\nstatus: planned\n---\n\n# EPIC-901 Again\n")
        code, data = self.json("index", "build")
        self.assertEqual(code, 1)
        self.assertIn("EPIC-901 is on two pages", data["problems"][0])

    def test_an_epic_is_not_archived_over_a_folder_that_is_already_there(self):
        self.ok("index", "status", "US-901", "done")
        os.makedirs(self.path("services/desk/wiki/changes/archive/EPIC-901"))
        os.makedirs(self.path(CODE_WIKI), exist_ok=True)
        code, _, err = self.adlc("index", "status", "US-902", "done")
        self.assertEqual(code, 2)
        self.assertIn("EPIC-901 cannot be archived: services/desk/wiki/changes/archive/EPIC-901 already exists", err)
        self.assertTrue(os.path.isdir(self.path("wiki/changes/EPIC-901")))

    def test_the_commercial_check_runs_only_when_named(self):
        self.edit(f"{STORY}/US-901.md", "Nothing open.", "The team is 2 developers for 40 person-days.")
        self.assertEqual(self.json("lint")[0], 0)
        code, data = self.json("lint", "--only", "commercial")
        self.assertEqual(code, 1)
        self.assertEqual({f["check"] for f in data["findings"]}, {"commercial"})


if __name__ == "__main__":
    unittest.main()
