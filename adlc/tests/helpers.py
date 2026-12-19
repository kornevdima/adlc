"""Shared test helpers: a temporary vault and a way to run the command in-process."""
import contextlib
import io
import json
import os
import tempfile
import unittest

from adlc import cli

TODAY = "2026-12-19"

FULL = [
    "phase", "iteration", "autonomy", "orchestrated",
    "risk", '{"tier": "medium", "touches": ["the loans API"], "note": "members\' data"}',
    "discovery", '{"baseline": "12 loans an hour at the desk", "target": "30 an hour by March", '
                 '"constraints": ["no change to the card format"], "owner": "the head librarian"}',
    "services.desk", '{"path": "services/desk", "layers": ["unit"], "gates": {"unit": {"run": "true"}}}',
    "access.local", '{"read": "any", "write": "service source and tests", "identity": "the session"}',
    "workspace.ports", "[4100, 4199]",
    "review", '{"contract": "operator", "commit": "check", "release": "operator"}',
    "stop", '{"conditions": ["three failed fix rounds"], "how": "the operator stops the run", "tell": "the operator"}',
    "models", '{"default": "inherit"}',
]


def run(*argv, cwd=None):
    """(exit code, stdout, stderr) of `adlc <argv>`; argparse's own exit is returned as a code."""
    out, err = io.StringIO(), io.StringIO()
    old = os.getcwd()
    try:
        if cwd:
            os.chdir(cwd)
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = cli.main(list(argv))
            except SystemExit as e:
                code = e.code
    finally:
        os.chdir(old)
    return code, out.getvalue(), err.getvalue()


class VaultCase(unittest.TestCase):
    """A fresh vault per test, with the clock fixed at TODAY."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        self._today = os.environ.get("ADLC_TODAY")
        os.environ["ADLC_TODAY"] = TODAY
        code, _, err = run("init", "--vault", self.root, "--project", "library")
        self.assertEqual(code, 0, err)

    def tearDown(self):
        if self._today is None:
            os.environ.pop("ADLC_TODAY", None)
        else:
            os.environ["ADLC_TODAY"] = self._today
        self._tmp.cleanup()

    def adlc(self, *argv):
        return run(*argv, "--vault", self.root)

    def ok(self, *argv):
        code, out, err = self.adlc(*argv)
        self.assertEqual(code, 0, out + err)
        return out

    def json(self, *argv):
        code, out, _ = self.adlc(*argv, "--json")
        return code, json.loads(out)

    def path(self, *parts):
        return os.path.join(self.root, *parts)

    def write(self, rel, text):
        full = self.path(rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)
        return full

    def profile(self):
        with open(self.path(".adlc", "profile.json"), encoding="utf-8") as f:
            return json.load(f)

    def fill(self):
        """A profile with every required field, one service and its folder; the gate is not yet run."""
        os.makedirs(self.path("services", "desk"), exist_ok=True)
        self.ok("profile", "set", *FULL)


FIXTURE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "evals", "_fixtures", "v3-library")


class FixtureCase(VaultCase):
    """A copy of the lending-library fixture vault per test: three capabilities, an open epic
    with two stories that both change FR-101, and one closed, archived epic."""

    def setUp(self):
        import shutil
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(os.path.realpath(self._tmp.name), "vault")
        shutil.copytree(FIXTURE, self.root, ignore=lambda folder, names: ["local"] if folder.endswith(".adlc") else [])
        self._today = os.environ.get("ADLC_TODAY")
        os.environ["ADLC_TODAY"] = TODAY

    def read(self, rel):
        with open(self.path(rel), encoding="utf-8") as f:
            return f.read()

    def edit(self, rel, old, new):
        text = self.read(rel)
        self.assertEqual(text.count(old), 1, f"{old!r} in {rel}")
        self.write(rel, text.replace(old, new))
