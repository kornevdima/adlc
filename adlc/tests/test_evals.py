"""The eval cases: each one is well formed and its scaffold builds the workspace it promises.
No model is called here; running the cases is `claude plugin eval`."""
import os
import subprocess
import tempfile
import unittest

from adlc import pages
from adlc.tests.helpers import run

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EVALS = os.path.join(PLUGIN, "evals")
OPERATOR = ("init", "discover", "deliver", "assist", "ask", "write", "research", "close", "export", "govern", "check", "help")


def cases():
    out = []
    for skill in sorted(os.listdir(EVALS)):
        folder = os.path.join(EVALS, skill)
        if skill.startswith("_") or skill == "results" or not os.path.isdir(folder):
            continue
        out += [(skill, case, os.path.join(folder, case)) for case in sorted(os.listdir(folder))
                if os.path.isdir(os.path.join(folder, case))]
    return out


class Evals(unittest.TestCase):
    def test_every_case_is_for_an_operator_skill_and_is_well_formed(self):
        found = cases()
        self.assertGreaterEqual(len(found), 10)
        for skill, case, folder in found:
            self.assertIn(skill, OPERATOR, f"{skill}/{case}")
            with open(os.path.join(folder, "prompt.md"), encoding="utf-8") as f:
                text = f.read()
            fm = pages.frontmatter(text)
            self.assertEqual(fm["name"], f"{skill}/{case}")
            self.assertIn(skill, fm["tags"])
            self.assertTrue(text.split("---", 2)[2].strip(), f"{skill}/{case} has no prompt")
            graders = [n for n in os.listdir(os.path.join(folder, "graders")) if n.endswith(".md")]
            self.assertGreaterEqual(len(graders), 2, f"{skill}/{case}")
            for name in graders:
                with open(os.path.join(folder, "graders", name), encoding="utf-8") as f:
                    grader = f.read()
                self.assertIn(pages.frontmatter(grader).get("type"), ("llm", "regex", "tool_used", "file_exists"), name)
                self.assertNotIn("---", grader.split("---", 2)[2], f"{skill}/{case}/{name}: three hyphens end the frontmatter")
            self.assertEqual(os.path.isfile(os.path.join(folder, "scaffold.sh")), "scaffold" in fm["tags"], f"{skill}/{case}")

    def test_every_scaffold_builds_and_leaves_a_vault_the_command_reads(self):
        for skill, case, folder in cases():
            script = os.path.join(folder, "scaffold.sh")
            if not os.path.isfile(script):
                continue
            self.assertTrue(os.access(script, os.X_OK), script)
            with tempfile.TemporaryDirectory() as work:
                r = subprocess.run(["bash", script], cwd=work, capture_output=True, text=True, stdin=subprocess.DEVNULL)
                self.assertEqual(r.returncode, 0, f"{skill}/{case}: {r.stderr}")
                if not os.listdir(work):
                    continue  # a case that starts from an empty folder
                self.assertEqual(run("profile", "validate", "--vault", work)[0], 0, f"{skill}/{case}")
                self.assertEqual(run("index", "build", "--vault", work)[0], 0, f"{skill}/{case}")

    def test_the_fixtures_are_in_the_state_the_cases_assume(self):
        def build(*layers):
            work = tempfile.mkdtemp()
            subprocess.run(["bash", os.path.join(EVALS, "_fixtures", "use.sh"), *layers], cwd=work, check=True,
                           capture_output=True, stdin=subprocess.DEVNULL)
            return work
        plain = build("v3-library", "@services")
        code, out, _ = run("ready", "--epic", "EPIC-901", "--vault", plain)
        self.assertEqual(code, 1)                                   # deliver/not-ready
        self.assertIn("services.desk.gates.unit.verified: the command was never run", out)
        ready = build("v3-library", "@services", "@verified")
        self.assertEqual(run("ready", "--epic", "EPIC-901", "--vault", ready)[0], 0)   # deliver/to-the-contract-gate
        defects = build("v3-library", "v3-defects")
        code, out, _ = run("lint", "--vault", defects)              # check/reports-defects
        self.assertEqual(code, 1)
        self.assertIn("[[US-950]] is not in the index", out)
        self.assertIn("[history]", out)
        self.assertEqual(run("lint", "--vault", build("v3-library"))[0], 0)


if __name__ == "__main__":
    unittest.main()
