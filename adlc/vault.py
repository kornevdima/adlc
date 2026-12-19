"""Where a vault's `.adlc/` folder is, and the only code that reads and writes its files."""
import datetime
import json
import os
import tempfile

LOCAL_DIRS = ("runs", "readiness", "exports", "spikes", "reflection", "work")
WIKI_DIRS = ("product", "capabilities", "changes", "changes/archive", "decisions", "guides",
             "sources", "meta")
IGNORE_LINE = ".adlc/local/"
# One line ending on every machine, so a tree compared across worktrees shows only real changes;
# and the log, which every session writes at its top, keeps both sides of a merge.
ATTRIBUTE_LINES = ("* text=auto eol=lf", "wiki/meta/log.md merge=union")


class AdlcError(Exception):
    """Bad input: the command stops with exit code 2 and this message."""


def today():
    """Today's date. ADLC_TODAY (YYYY-MM-DD) replaces the clock, for tests and replays."""
    fixed = os.environ.get("ADLC_TODAY")
    if fixed:
        try:
            return datetime.date.fromisoformat(fixed)
        except ValueError:
            raise AdlcError(f"ADLC_TODAY is not a date: {fixed!r}")
    return datetime.date.today()


class Vault:
    def __init__(self, root):
        self.root = os.path.realpath(root)
        self.adlc = os.path.join(self.root, ".adlc")
        self.profile = os.path.join(self.adlc, "profile.json")
        self.workflows = os.path.join(self.adlc, "workflows")
        self.local = os.path.join(self.adlc, "local")
        self.readiness = os.path.join(self.local, "readiness")
        self.facts = os.path.join(self.local, "facts.jsonl")
        self.work = os.path.join(self.local, "work")
        self.wiki = os.path.join(self.root, "wiki")

    def rel(self, path):
        return os.path.relpath(path, self.root)


def find(explicit=None, start=None):
    """The vault: `--vault` when given, else the nearest folder upward that holds `.adlc/`."""
    if explicit:
        if not os.path.isdir(os.path.join(explicit, ".adlc")):
            raise AdlcError(f"no .adlc folder in {explicit}: run `adlc init` there first")
        return Vault(explicit)
    here = os.path.realpath(start or os.getcwd())
    while True:
        if os.path.isdir(os.path.join(here, ".adlc")):
            return Vault(here)
        parent = os.path.dirname(here)
        if parent == here:
            raise AdlcError("no .adlc folder here or above: run `adlc init`, or pass --vault")
        here = parent


def read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise AdlcError(f"missing file: {path}")
    except json.JSONDecodeError as e:
        raise AdlcError(f"{path} is not JSON: {e}")


def _write_atomic(path, text):
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".tmp-", suffix=".adlc")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def write_text(path, text):
    """Replace a page in one step."""
    _write_atomic(path, text)


def write_json(path, data):
    """Write the whole file in one step, so a reader never sees half of it."""
    _write_atomic(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def write_jsonl(path, rows):
    _write_atomic(path, "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows))
