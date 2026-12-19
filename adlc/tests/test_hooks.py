import contextlib
import importlib.util
import io
import json
import os
import socket
import tempfile
import unittest

from adlc import handback, hooks, vault
from adlc.tests.helpers import TODAY, FixtureCase, run

GUARD_TESTS = os.path.join(hooks.PLUGIN, "adlc", "checks", "test_guard_env.py")
HOOKS_JSON = os.path.join(hooks.PLUGIN, "hooks", "hooks.json")
WHO = "the head librarian"


def fire(event_name, **event):
    """(exit code, stdout, stderr) of one hook on one event."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = hooks.main(event_name, io.StringIO(json.dumps(event)))
    return code, out.getvalue(), err.getvalue()


def load_guard_tests(loader, tests, pattern):
    """Every payload case of the env guard, run against the new hook."""
    spec = importlib.util.spec_from_file_location("adlc_guard_cases", GUARD_TESTS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory() as nowhere:
        pass
    module.run = lambda tool, **tool_input: fire("pre-tool-use", tool_name=tool, tool_input=tool_input, cwd=nowhere)[0]
    return loader.loadTestsFromModule(module)


def load_tests(loader, tests, pattern):
    tests.addTests(load_guard_tests(loader, tests, pattern))
    return tests


class HookCase(FixtureCase):
    def tool(self, tool, agent=None, **tool_input):
        event = {"tool_name": tool, "tool_input": tool_input, "cwd": self.root}
        if agent:
            event.update(agent_type=agent, agent_id="a1")
        code, _, err = fire("pre-tool-use", **event)
        return code, err

    def bash(self, command, agent=None):
        return self.tool("Bash", agent, command=command)

    def refused(self, result, text):
        self.assertEqual(result[0], 2, result)
        self.assertIn(text, result[1])


class Access(HookCase):
    def test_env_files_and_resolved_configuration_are_refused_with_and_without_a_vault(self):
        self.refused(self.bash("cat services/desk/.env.local"), "names an env file")
        self.refused(self.bash("docker compose config"), "prints resolved configuration")
        self.refused(self.tool("Read", file_path=self.path("services/desk/.env")), "Read of an env file")
        self.assertEqual(self.tool("Read", file_path=self.path("services/desk/.env.example"))[0], 0)
        self.assertEqual(self.bash('git commit -m "docs: never read .env.local"')[0], 0)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(fire("pre-tool-use", tool_name="Bash", tool_input={"command": "cat .env"}, cwd=d)[0], 2)
            self.assertEqual(fire("pre-tool-use", tool_name="Bash", tool_input={"command": "rm -rf x"}, cwd=d, agent_type="builder")[0], 0)

    def test_a_command_the_profile_keeps_for_the_operator_is_refused_in_any_form(self):
        self.ok("profile", "set", "access.production", '{"read": "none", "operator_commands": ["gcloud run deploy", "git push"]}')
        for command in ("gcloud run deploy desk --region x", "cd services/desk && git push origin main",
                        "CLOUDSDK_CORE_PROJECT=p gcloud  run   deploy desk", "sudo git push", "(git push)"):
            self.refused(self.bash(command), "is the operator's in production")
        for command in ("gcloud run services list", "git pushd", "echo git push", "git status",
                        'git commit -m "the operator runs git push"'):
            self.assertEqual(self.bash(command)[0], 0, command)

    def test_a_worker_does_not_call_rm_and_the_main_session_is_left_to_its_permission_rule(self):
        for command in ("rm -rf probe", "cd x && rm a.txt", "find . -name '*.log' | xargs rm", "sudo rm x", "/bin/rm x"):
            self.refused(self.bash(command, agent="adlc:verifier"), "a worker does not call `rm`")
            self.assertEqual(self.bash(command)[0], 0, command)
        for command in ("adlc work clean US-901", "git rm --cached x", "echo rm", "npm run rm-cache", "ls format"):
            self.assertEqual(self.bash(command, agent="adlc:verifier")[0], 0, command)

    def test_only_the_adlc_command_writes_under_the_adlc_folder(self):
        for command in ("echo '{}' > .adlc/profile.json", "cat x >> .adlc/local/facts.jsonl", "sed -i '' s/a/b/ .adlc/profile.json",
                        "cp /tmp/p.json .adlc/profile.json", "mv .adlc/local/runs /tmp/", "tee .adlc/local/index.json < x",
                        f"touch {self.root}/.adlc/local/stop", "mkdir -p .adlc/local/runs/x", "rm -rf .adlc"):
            self.refused(self.bash(command), "only the `adlc` command writes under `.adlc/`")
        for command in ("adlc profile set phase design", "cat .adlc/profile.json", "ls .adlc/local/runs", "jq .phase .adlc/profile.json",
                        "git add .adlc/profile.json", "echo x > .adlc/local/work/US-901/probe.txt", "mkdir -p .adlc/local/work/US-901/shots",
                        "cp -R services/desk .adlc/local/work/US-901/", "grep -r adlc .",
                        "pandoc x.md -o .adlc/local/exports/prd.docx", "tee .adlc/local/spikes/SPK-1.log < out", "mkdir -p .adlc/local/reflection", "adlc run record build --set note=.adlc/x"):
            self.assertEqual(self.bash(command)[0], 0, command)
        self.refused(self.tool("Write", file_path=self.path(".adlc/profile.json"), content="{}"), "only the `adlc` command")
        self.refused(self.tool("Edit", file_path=".adlc/local/facts.jsonl"), "only the `adlc` command")
        self.assertEqual(self.tool("Write", file_path=self.path(".adlc/local/work/US-901/notes.md"), content="x")[0], 0)
        self.assertEqual(self.tool("Write", file_path=self.path(".adlc/local/exports/prd.md"), content="x")[0], 0)
        self.refused(self.tool("Write", file_path=self.path(".adlc/local/runs/x/state.json"), content="{}"), "only the `adlc` command")
        self.assertEqual(self.tool("Read", file_path=self.path(".adlc/profile.json"))[0], 0)

    def test_only_the_builder_writes_app_code(self):
        app = self.path("services/desk/src/loans.ts")
        for worker in ("reviewer", "adlc:verifier", "tester", "census", "method-worker", "deployer", "design-reviewer"):
            self.refused(self.tool("Edit", agent=worker, file_path=app), "does not change app code")
        self.assertEqual(self.tool("Edit", agent="adlc:builder", file_path=app)[0], 0)
        self.assertEqual(self.tool("Edit", file_path=app)[0], 0)                      # the main session
        self.assertEqual(self.tool("Edit", agent="Explore", file_path=app)[0], 0)     # not one of the plugin's workers
        for path in ("wiki/changes/EPIC-901/US-901/review.md", "services/desk/wiki/changes/EPIC-901/US-901/review.md",
                     ".adlc/local/work/US-901/probe.ts"):
            self.assertEqual(self.tool("Write", agent="reviewer", file_path=self.path(path))[0], 0, path)
        with tempfile.TemporaryDirectory() as outside:
            self.assertEqual(self.tool("Write", agent="reviewer", file_path=os.path.join(outside, "x.ts"))[0], 0)

    def test_the_tester_writes_test_files_and_nothing_else_in_a_service(self):
        for path, code in (("services/desk/src/loans.test.ts", 0), ("services/desk/e2e/loans.ts", 0),
                           ("services/desk/src/__fixtures__/book.json", 0), ("services/desk/src/loans.ts", 2),
                           ("services/desk/package.json", 2)):
            self.assertEqual(self.tool("Write", agent="tester", file_path=self.path(path))[0], code, path)
        self.refused(self.tool("Write", agent="reviewer", file_path=self.path("services/desk/src/loans.test.ts")), "the reviewer")
        self.ok("profile", "set", "services.desk.test_globs", '["**/*.check.*"]')
        self.assertEqual(self.tool("Write", agent="tester", file_path=self.path("services/desk/src/loans.check.ts"))[0], 0)
        self.assertEqual(self.tool("Write", agent="tester", file_path=self.path("services/desk/src/loans.test.ts"))[0], 2)

    def test_a_stop_file_refuses_every_tool_call(self):
        self.write(".adlc/local/stop", "a secret was printed\n")
        for result in (self.bash("ls"), self.tool("Read", file_path=self.path("wiki/product/prd.md")), self.bash("adlc run status")):
            self.refused(result, "the run is stopped")
        self.assertIn("a stop file exists", fire("session-start", cwd=self.root)[1])

    def test_a_broken_profile_or_a_broken_event_does_not_block_every_tool(self):
        self.write(".adlc/profile.json", "{broken")
        self.assertEqual(self.bash("ls")[0], 0)
        self.refused(self.bash("cat .env"), "env file")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(hooks.main("pre-tool-use", io.StringIO("not json")), 0)
            self.assertEqual(hooks.main("stop", io.StringIO("[1, 2]")), 0)


REPORT = """The limit check is in place.

Status: done
Changed: services/desk/src/loans.ts
Gates: unit exit 0, lint exit 0
Left running: none
"""
REVIEW = "Reviewed the diff.\n\n- **Status:** done\n- **Verdict:** approved\n- **Records:** `{record}`\n- **Left running:** none\n"


class Handback(HookCase):
    RECORD = "services/desk/wiki/changes/EPIC-901/US-901/review.md"

    def check(self, worker, text):
        return handback.check(vault.Vault(self.root), worker, text)

    def test_a_complete_report_passes(self):
        self.assertEqual(self.check("builder", REPORT), [])
        self.write(self.RECORD, "# review\n")
        self.assertEqual(self.check("adlc:reviewer", REVIEW.format(record=self.RECORD)), [])
        self.assertEqual(self.check("some-other-agent", "Status: done"), [])

    def test_what_is_missing_is_named(self):
        self.assertEqual(self.check("builder", "All done, everything is green."),
                         ["the report has no `Status:` line", "the report has no `Changed:` line", "the report has no `Gates:` line",
                          "the report has no `Left running:` line"])
        for old, new, text in (("unit exit 0, lint exit 0", "unit passed", "the gate `unit passed` has no exit code"),
                               ("unit exit 0, lint exit 0", "none", "`Changed:` names files and `Gates:` names no gate"),
                               ("lint exit 0", "lint exit 1", "the gate lint exited 1, and the report says done"),
                               ("Status: done", "Status: finished", "`Status: finished` is not one of"),
                               ("Left running: none", "Left running:", "`Left running:` is empty")):
            self.assertIn(text, "\n".join(self.check("builder", REPORT.replace(old, new))), new)
        self.assertEqual(self.check("builder", REPORT.replace("Status: done", "Status: blocked").replace("lint exit 0", "lint exit 1")), [])

    def test_a_record_that_does_not_exist_is_refused(self):
        report = REVIEW.format(record=self.RECORD)
        self.assertEqual(self.check("reviewer", report), [f"the record {self.RECORD} does not exist"])
        self.write(self.RECORD, "")
        self.assertEqual(self.check("reviewer", report), [f"the record {self.RECORD} is empty"])
        self.assertEqual(self.check("reviewer", REVIEW.format(record="../outside.md")), ["the record ../outside.md is outside the vault"])
        self.assertEqual(self.check("reviewer", REVIEW.format(record="none")), ["`Records:` names no record, and the report says done"])
        self.assertIn("`Verdict: looks fine` is not one of", self.check("reviewer", report.replace("approved", "looks fine"))[0])

    def test_the_command_reads_a_file_or_standard_input(self):
        path = self.write(".adlc/local/work/US-901/report.txt", REPORT)
        code, data = self.json("handback", "check", "--worker", "builder", "--file", path)
        self.assertEqual((code, data["complete"], data["fields"]["Gates"]), (0, True, "unit exit 0, lint exit 0"))
        self.write(".adlc/local/work/US-901/report.txt", "done")
        code, data = self.json("handback", "check", "--worker", "builder", "--file", path)
        self.assertEqual((code, len(data["findings"])), (1, 4))
        self.assertEqual(self.adlc("handback", "check", "--worker", "builder", "--file", self.path("nope.txt"))[0], 2)

    def handback(self, agent_type="adlc:reviewer", agent_id="r1", message=None):
        return fire("pre-tool-use", cwd=self.root, agent_type=agent_type, agent_id=agent_id, tool_name="SubagentHandback",
                    tool_input={"message": REVIEW.format(record=self.RECORD) if message is None else message})

    def test_an_incomplete_report_is_refused_at_the_hand_back_with_the_reason_and_the_hook_gives_way_after_three(self):
        for attempt in (1, 2, 3):
            code, _, err = self.handback()
            self.assertEqual(code, 2, attempt)
            self.assertIn("your report is not complete, so it is not handed back yet", err)
            self.assertIn(f"- the record {self.RECORD} does not exist", err)
        self.assertEqual(self.handback()[0], 0)                      # the fourth passes: the dispatcher checks it
        self.assertEqual(self.handback(agent_id="r2")[0], 2)         # another worker starts its own count
        self.write(self.RECORD, "# review\n")
        self.assertEqual(self.handback(agent_id="r2")[0], 0)
        self.assertEqual(self.handback(agent_id="r2", message="done")[0], 2)  # and a clean report had reset the count
        self.assertEqual(self.handback(agent_type="Explore", message="hi")[0], 0)  # not one of the plugin's workers
        self.assertEqual(self.handback(agent_type="general-purpose", message="hi")[0], 0)

    def test_a_stopped_run_still_lets_a_worker_hand_back(self):
        self.write(".adlc/local/stop", "stopped\n")
        self.write(self.RECORD, "# review\n")
        self.assertEqual(self.handback()[0], 0)
        self.assertEqual(self.handback(agent_id="r3", message="x")[0], 2)

    def test_the_stop_event_checks_a_report_only_when_the_host_gives_one(self):
        event = dict(cwd=self.root, agent_type="adlc:reviewer", agent_id="r1")
        self.assertEqual(fire("subagent-stop", **event), (0, "", ""))   # no message: the hand-back hook did the check
        code, out, _ = fire("subagent-stop", last_assistant_message=REVIEW.format(record=self.RECORD), **event)
        self.assertEqual(json.loads(out)["decision"], "block")

    def test_the_stop_hook_also_wants_the_files_the_runs_waiting_step_must_leave(self):
        import subprocess
        subprocess.run(["git", "init", "-q", self.path("services", "desk")], check=True)
        self.ok("profile", "verify-gates")
        self.ok("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        for argv in (("exec", "open"), ("record", "contract"), ("exec", "delta-check"),
                     ("gate", "contract-gate", "approve", "--by", WHO), ("record", "build[desk]"), ("exec", "snapshot[desk]")):
            self.ok("run", *argv)
        other = self.write("wiki/changes/EPIC-901/US-901/notes.md", "# notes\n")
        report = REVIEW.format(record="wiki/changes/EPIC-901/US-901/notes.md")
        code, _, err = self.handback(agent_type="reviewer", agent_id="r9", message=report)
        self.assertEqual(code, 2)
        self.assertIn(f"the step review[desk] must leave {self.RECORD}, which does not exist", err)
        self.assertTrue(os.path.exists(other))


class Session(HookCase):
    def test_session_start_prints_the_run_the_readiness_and_the_facts_due(self):
        out = fire("session-start", cwd=self.root)[1].splitlines()
        self.assertEqual(out[1:], ["ADLC: no run is open."])
        self.assertRegex(out[0], r"^ADLC: the `adlc` command is /.+/bin/adlc\. If the shell says")
        self.ok("profile", "verify-gates")
        self.ok("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        self.ok("facts", "add", "--subject", "testing", "--fact", "x", "--reason", "y", "--cite", "session:s1")
        os.environ["ADLC_TODAY"] = "2027-06-01"
        out = fire("session-start", cwd=os.path.join(self.root, "services", "desk"), session_id="s1")[1]
        self.assertIn(f"ADLC run {TODAY}-US-901-1: delivery@1.0.0, running at open.", out)
        self.assertIn("readiness at its start: yes", out)
        self.assertIn("ADLC facts: 1 of 1 to confirm or expire", out)
        self.assertNotIn("ADLC approvals", out)
        self.write("wiki/decisions/DEC-0008 Shelfmark prints the overdue letters.md",
                   "---\ntype: decision\nid: DEC-0008\nstatus: accepted\nscope: governance\ntool: Shelfmark\n"
                   "use_case: Print the overdue letters\nexpires: 2027-03-01\n---\n\n# DEC-0008 Shelfmark prints the overdue letters\n")
        out = fire("session-start", cwd=self.root, session_id="s1")[1]
        self.assertIn("ADLC approvals: 1 past its review date (DEC-0008). See `adlc index register approvals`.", out)

    def test_session_start_names_the_skills_for_the_tools_the_profile_names(self):
        self.assertNotIn("ADLC tools", fire("session-start", cwd=self.root)[1])
        self.ok("profile", "set", "toolset", '{"reader": "Obsidian", "graph": true, "code_nav": ["Semble", "Serena"]}')
        out = fire("session-start", cwd=self.root)[1]
        self.assertIn("ADLC tools: the reader is Obsidian: load `reader-obsidian`", out)
        self.assertIn("load `code-graph` before asking what calls or touches a piece of code", out)
        self.assertIn("for finding code, use Semble, Serena before a text search.", out)
        self.ok("profile", "set", "toolset", '{"reader": "wiki-renderer"}')
        self.assertNotIn("ADLC tools", fire("session-start", cwd=self.root)[1])

    def test_another_host_gets_one_json_object_in_its_own_shape(self):
        def other(event_name, host, **event):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = hooks.main(event_name, io.StringIO(json.dumps(event)), host=host)
            return code, json.loads(out.getvalue())
        code, data = other("session-start", "cursor", cwd=self.root)
        self.assertEqual((code, list(data)), (0, ["additional_context"]))
        self.assertIn("ADLC: no run is open.", data["additional_context"])
        self.assertEqual(list(other("session-start", "copilot", cwd=self.root)[1]), ["additionalContext"])
        self.assertEqual(other("stop", "cursor", cwd=self.root), (0, {}))
        with tempfile.TemporaryDirectory() as nowhere:
            self.assertEqual(other("session-start", "copilot", cwd=nowhere), (0, {}))
        for name in ("cursor-hooks.json", "copilot-hooks.json"):
            with open(os.path.join(os.path.dirname(HOOKS_JSON), name)) as f:
                text = f.read()
            self.assertNotIn("hot.md", text)
            self.assertEqual(text.count(" hook session-start --host "), 2, name)
            self.assertEqual(text.count(" hook stop --host "), 2, name)
        self.assertEqual(run("hook", "pre-tool-use", "--host", "cursor", cwd=self.root)[0], 2)

    def test_stop_is_refused_once_for_a_port_that_opened_during_the_session(self):
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        self.ok("profile", "set", "workspace.ports", f"[{port}, {port + 1}]")
        fire("session-start", cwd=self.root, session_id="s1")
        self.assertEqual(fire("stop", cwd=self.root, session_id="s1")[1], "")
        with socket.socket() as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("127.0.0.1", port))
            server.listen(1)
            answer = json.loads(fire("stop", cwd=self.root, session_id="s1")[1])
            self.assertEqual(answer["decision"], "block")
            self.assertIn(f"something listens on port {port}", answer["reason"])
            self.assertEqual(fire("stop", cwd=self.root, session_id="s1", stop_hook_active=True)[1], "")
            fire("session-start", cwd=self.root, session_id="s2")   # it was already up when this session started
            self.assertEqual(fire("stop", cwd=self.root, session_id="s2")[1], "")

    def test_session_start_puts_the_command_on_the_shell_path_once(self):
        env_file = os.path.join(self.root, "env-file")
        old = os.environ.get("CLAUDE_ENV_FILE")
        os.environ["CLAUDE_ENV_FILE"] = env_file
        try:
            fire("session-start", cwd=self.root)
            fire("session-start", cwd=self.root)
        finally:
            if old is None:
                del os.environ["CLAUDE_ENV_FILE"]
            else:
                os.environ["CLAUDE_ENV_FILE"] = old
        with open(env_file) as f:
            lines = f.read().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertRegex(lines[0], r'^export PATH="/.+/bin:\$PATH"$')
        import subprocess
        r = subprocess.run(["bash", "-c", f". {env_file}; adlc --version"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        self.assertEqual((r.returncode, r.stdout.startswith("adlc ")), (0, True), r.stderr)

    def test_a_worker_is_told_its_workspace_and_its_report_lines(self):
        out = fire("subagent-start", cwd=self.root, agent_type="adlc:reviewer", agent_id="r1")[1]
        text = json.loads(out)["hookSpecificOutput"]["additionalContext"]
        self.assertIn(".adlc/local/work/<story>/", text)
        self.assertIn("`Status:`, `Verdict:`, `Records:`, `Left running:`", text)
        self.assertEqual(fire("subagent-start", cwd=self.root, agent_type="Explore")[1], "")

    def test_outside_a_vault_every_other_event_passes_in_silence(self):
        with tempfile.TemporaryDirectory() as d:
            for event in ("stop", "subagent-start", "subagent-stop"):
                self.assertEqual(fire(event, cwd=d, agent_type="reviewer", last_assistant_message="x"), (0, "", ""), event)
            code, out, err = fire("session-start", cwd=d)   # only where the command is: `init` needs it
            self.assertEqual((code, len(out.splitlines()), err), (0, 1, ""))
            self.assertIn("bin/adlc", out)
            self.assertEqual(fire("pre-tool-use", cwd=d, agent_type="reviewer", tool_name="SubagentHandback",
                                  tool_input={"message": "x"}), (0, "", ""))


class HookFile(unittest.TestCase):
    def test_every_adlc_hook_tests_for_its_script_first_and_names_an_event_that_exists(self):
        with open(HOOKS_JSON) as f:
            config = json.load(f)["hooks"]
        seen = {}
        for name, groups in config.items():
            for group in groups:
                for hook in group["hooks"]:
                    if "adlc\" hook " in hook["command"]:
                        event = hook["command"].split("adlc\" hook ")[1].split(";")[0]
                        seen[name] = event
                        self.assertIn(event, hooks.EVENTS)
                        self.assertTrue(hook["command"].startswith('if [ -f "${CLAUDE_PLUGIN_ROOT}/bin/adlc" ]; then '))
                        self.assertIn("else echo", hook["command"])
        self.assertEqual(seen, {"SessionStart": "session-start", "Stop": "stop", "SubagentStart": "subagent-start",
                                "SubagentStop": "subagent-stop", "PreToolUse": "pre-tool-use"})

    def test_the_command_line_entry_runs_a_hook(self):
        import sys
        real = sys.stdin
        sys.stdin = io.StringIO(json.dumps({"tool_name": "Bash", "tool_input": {"command": "cat .env"}}))
        try:
            with tempfile.TemporaryDirectory() as d:
                code, _, err = run("hook", "pre-tool-use", cwd=d)
        finally:
            sys.stdin = real
        self.assertEqual(code, 2)
        self.assertIn("env file", err)
        self.assertEqual(run("hook", "nope")[0], 2)


if __name__ == "__main__":
    unittest.main()
