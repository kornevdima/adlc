"""The plugin's prompts as a whole: the menu, the budgets, and that nothing a prompt names
is missing (a skill, a worker, an `adlc` command, a file of the plugin) or was removed."""
import importlib.util
import json
import os
import re
import unittest

from adlc import cli, pages, run

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILLS = os.path.join(PLUGIN, "skills")
OPERATOR = ("init", "discover", "deliver", "assist", "ask", "write", "research", "close", "export", "govern", "check", "help")
TECHNICAL = ("page-dialect", "locate", "contract", "ba-method", "architecture-method", "design-method", "writing-method",
             "spike-method", "ingest-source", "scan-config", "lint-vault", "answer-question", "render-export", "code-graph",
             "reader-obsidian", "worker-rules")
FORKED = ("ingest-source", "scan-config", "lint-vault", "answer-question", "render-export")
# Version 1.3 names. A prompt that still says one of these sends an agent to something that is gone.
REMOVED = ("wiki-query", "obsidian-markdown", "obsidian-bases", "technical-writer", "wiki-ingest", "wiki-lint", "wiki-faq",
           "wrap-up", "autoresearch", "project-profile", "ba-export", "product-management-layer", "graphify-ingest",
           "graphify-update", "graphify-query", "graphify-path", "graphify-explain", "feature-builder", "feature-tester",
           "feature-reviewer", "feature-verifier", "feature-designer", "scope-analyst", "doc-writer", "-subagent",
           "hot.md", "mission control", "mission-control", "toolset.py", "skills/wiki/", "skills/adlc/", "run ledger",
           "_changelog.md", ".manifest.json", ".raw/exports", "Toolset:")


def prompt_files():
    """Every file an agent is given as instructions: skills, workers, the vault's rules template."""
    out = []
    for folder, dirs, names in os.walk(SKILLS):
        dirs[:] = sorted(d for d in dirs if d not in ("scripts", "__pycache__"))
        out += [os.path.join(folder, n) for n in sorted(names) if n.endswith(".md")]
    agents = os.path.join(PLUGIN, "agents")
    out += [os.path.join(agents, n) for n in sorted(os.listdir(agents)) if n.endswith(".md")]
    out.append(os.path.join(PLUGIN, "templates", "AGENTS.md"))
    out.append(os.path.join(PLUGIN, "references", "permissions.md"))
    return out


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Skills(unittest.TestCase):
    def test_the_budget_script_passes(self):
        spec = importlib.util.spec_from_file_location("adlc_budgets", os.path.join(PLUGIN, "adlc", "checks", "budgets.py"))
        budgets = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(budgets)
        findings, rows = budgets.check()
        self.assertEqual(findings, [])
        self.assertGreater(len(rows), 30)
        self.assertEqual(budgets.OPERATOR, OPERATOR)

    def test_the_menu_is_the_twelve_operator_skills_and_the_rest_are_hidden(self):
        self.assertEqual(sorted(n for n in os.listdir(SKILLS) if not n.startswith(".")), sorted(OPERATOR + TECHNICAL))
        for name in OPERATOR + TECHNICAL:
            fm = pages.frontmatter(read(os.path.join(SKILLS, name, "SKILL.md")))
            self.assertEqual(fm["name"], name)
            self.assertEqual(fm.get("user-invocable") is False, name in TECHNICAL, name)
            self.assertEqual(fm.get("context") == "fork", name in FORKED, name)
            self.assertGreater(len(fm["description"]), 40, name)
            allowed = {"name", "description", "user-invocable", "context"}
            self.assertLessEqual(set(fm), allowed, name)

    def test_every_skill_and_worker_a_workflow_or_a_worker_names_exists(self):
        skills, workers = set(os.listdir(SKILLS)), {n[:-3] for n in os.listdir(os.path.join(PLUGIN, "agents"))}
        for wid in run.shipped_ids():
            with open(os.path.join(run.SHIPPED, f"{wid}.json")) as f:
                for step, _, _ in run.all_steps(json.load(f)):
                    if step["type"] == "skill":
                        self.assertIn(step["skill"], skills, f"{wid}.{step['id']}")
                    if step["type"] == "worker":
                        self.assertIn(step["worker"], workers, f"{wid}.{step['id']}")
        for name in workers:
            preloaded = pages.frontmatter(read(os.path.join(PLUGIN, "agents", f"{name}.md"))).get("skills", "")
            for skill in [s.strip() for s in str(preloaded).split(",") if s.strip()]:
                self.assertIn(skill, skills, name)

    def test_a_skill_named_in_backticks_after_load_or_run_exists(self):
        skills = set(os.listdir(SKILLS))
        for path in prompt_files():
            for name in re.findall(r"(?:[Ll]oad|[Rr]un|hand the page to|by) `([a-z][a-z-]+)`", read(path)):
                if name in ("adlc",) or name.startswith("adlc"):
                    continue
                self.assertIn(name, skills, f"{os.path.relpath(path, PLUGIN)} names the skill {name}")

    def test_every_adlc_command_a_prompt_names_exists(self):
        top = cli.parser()._subparsers._group_actions[0].choices
        seen = set()
        for path in prompt_files():
            for command in re.findall(r"\badlc ([a-z][a-z-]+(?: [a-z][a-z-]+)?)", read(path)):
                words = command.split()
                if words[0] not in top:
                    # `adlc` followed by an ordinary word in a sentence, not a command
                    self.assertNotRegex(read(path), rf"`adlc {re.escape(words[0])}\b", f"{os.path.relpath(path, PLUGIN)}: adlc {words[0]}")
                    continue
                seen.add(words[0])
                sub = [a for a in top[words[0]]._actions if isinstance(getattr(a, "choices", None), dict)]
                if sub and len(words) > 1 and re.search(rf"`adlc {re.escape(command)}\b", read(path)):
                    self.assertIn(words[1], sub[0].choices, f"{os.path.relpath(path, PLUGIN)}: adlc {command}")
        self.assertGreaterEqual(len(seen), 9)

    def test_every_file_of_the_plugin_a_prompt_points_at_exists(self):
        for path in prompt_files():
            for rel in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./-]+)", read(path)):
                rel = rel.rstrip("./")
                if "<" in rel:
                    continue
                full = os.path.join(PLUGIN, rel)
                self.assertTrue(os.path.exists(full), f"{os.path.relpath(path, PLUGIN)} points at {rel}")

    def test_no_prompt_names_something_version_3_removed(self):
        for path in prompt_files():
            text = read(path)
            for name in REMOVED:
                self.assertNotIn(name, text, f"{os.path.relpath(path, PLUGIN)} still says {name!r}")


if __name__ == "__main__":
    unittest.main()
