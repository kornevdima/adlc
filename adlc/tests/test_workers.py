"""The eight worker definitions: within their size budget, each saying why it is separate,
each ending its report with the lines the hand-back check reads, and none repeating a rule
that the shared rules or a hook already hold."""
import json
import os
import re
import tempfile
import unittest

from adlc import handback, hooks, pages, run, vault

PLUGIN = hooks.PLUGIN
AGENTS = os.path.join(PLUGIN, "agents")
RULES = os.path.join(PLUGIN, "skills", "worker-rules", "SKILL.md")
WORKERS = ("builder", "tester", "reviewer", "verifier", "deployer", "census", "design-reviewer", "method-worker")
BUDGET = 6 * 1024          # a worker definition
SKILL_BUDGET = 12 * 1024   # a technical skill
# Said once, in the shared rules or by a hook: a definition that repeats it will drift from it.
ONE_COPY = (".env", "`rm`", ".adlc/", "hot.md", "log.md", "never commit", "No commits", "pkill", "resolved config")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Definitions(unittest.TestCase):
    def test_the_eight_exist_and_the_hooks_and_the_hand_back_check_know_the_same_eight(self):
        for name in WORKERS:
            self.assertTrue(os.path.isfile(os.path.join(AGENTS, f"{name}.md")), name)
        self.assertEqual(set(handback.FIELDS), set(WORKERS))
        self.assertEqual(set(hooks.WORKERS), set(WORKERS))

    def test_each_is_within_its_budget_and_preloads_the_shared_rules(self):
        for name in WORKERS:
            text = read(os.path.join(AGENTS, f"{name}.md"))
            fm = pages.frontmatter(text)
            self.assertLessEqual(len(text.encode("utf-8")), BUDGET, name)
            self.assertEqual(fm["name"], name)
            self.assertEqual(fm["skills"], "worker-rules", name)
            self.assertTrue(fm["description"].startswith("INTERNAL worker"), name)
            self.assertIn("Skill", fm["tools"], name)

    def test_each_says_in_its_first_lines_why_it_is_separate(self):
        for name in WORKERS:
            body = read(os.path.join(AGENTS, f"{name}.md")).split("---", 2)[2]
            self.assertIn("**Why this worker is separate.**", body[:400], name)

    def test_each_report_ends_with_the_lines_the_hand_back_check_reads(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, ".adlc"))
            with open(os.path.join(root, "record.md"), "w") as f:
                f.write("# record\n")
            v = vault.Vault(root)
            for name in WORKERS:
                text = read(os.path.join(AGENTS, f"{name}.md"))
                block = re.findall(r"```\n(.*?)```", text, re.S)[-1]
                fields = [line.split(":")[0] for line in block.strip().splitlines()]
                self.assertEqual(tuple(fields), handback.FIELDS[name], name)
                self.assertTrue(text.rstrip().endswith("```"), name)
                filled = (block.replace("done | blocked | failed", "done").replace("approved | changes-requested", "approved")
                          .replace("pass | fail", "pass"))
                filled = re.sub(r"Records: .*", "Records: record.md", filled)
                filled = re.sub(r"Changed: .*", "Changed: src/a.ts", filled)
                filled = re.sub(r"Gates: .*", "Gates: unit exit 0, lint exit 0", filled)
                self.assertEqual(handback.check(v, name, filled), [], name)

    def test_no_definition_repeats_a_rule_held_in_one_copy(self):
        for name in WORKERS:
            text = read(os.path.join(AGENTS, f"{name}.md")).split("---", 2)[2]
            for phrase in ONE_COPY:
                self.assertNotIn(phrase, text, f"{name} repeats {phrase!r}")

    def test_the_shared_rules_are_a_hidden_skill_within_its_budget(self):
        text = read(RULES)
        fm = pages.frontmatter(text)
        self.assertEqual((fm["name"], fm["user-invocable"]), ("worker-rules", False))
        self.assertLessEqual(len(text.encode("utf-8")), SKILL_BUDGET)
        self.assertLess(len(text.splitlines()), 500)
        for phrase in ("`rm`", "env file", "`.adlc/`", "adlc work path", "exit <code>"):
            self.assertIn(phrase, text)

    def test_every_worker_a_shipped_workflow_names_has_a_definition(self):
        named = set()
        for wid in run.shipped_ids():
            with open(os.path.join(run.SHIPPED, f"{wid}.json")) as f:
                for step, _, _ in run.all_steps(json.load(f)):
                    if step["type"] == "worker":
                        named.add(step["worker"])
        self.assertTrue(named)
        self.assertLessEqual(named, set(WORKERS))

    def test_every_adlc_command_a_definition_or_the_rules_name_exists(self):
        from adlc import cli
        commands = set()
        for path in [os.path.join(AGENTS, f"{n}.md") for n in WORKERS] + [RULES]:
            commands |= set(re.findall(r"`adlc ([a-z-]+(?: [a-z-]+)?)", read(path)))
        self.assertGreaterEqual(len(commands), 8)
        parser = cli.parser()
        top = parser._subparsers._group_actions[0].choices
        for command in sorted(commands):
            words = command.split()
            self.assertIn(words[0], top, command)
            sub = [a for a in top[words[0]]._actions if getattr(a, "choices", None) and isinstance(a.choices, dict)]
            if sub and len(words) > 1:
                self.assertIn(words[1], sub[0].choices, command)


if __name__ == "__main__":
    unittest.main()
