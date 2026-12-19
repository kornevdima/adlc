"""`adlc lint`: the writing check, the check that a page holds no history, and the check that
a link written as an id resolves.

The first two reuse the checkers in `adlc/checks/` (`tells_check.py`, `page_history_check.py`),
which also run on their own as scripts, so there is one copy of each rule.
"""
import importlib.util
import os
import re

from . import index, pages
from .out import Out
from .vault import AdlcError

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKERS = {
    "writing": os.path.join(PLUGIN, "adlc", "checks", "tells_check.py"),
    "history": os.path.join(PLUGIN, "adlc", "checks", "page_history_check.py"),
    "commercial": os.path.join(PLUGIN, "adlc", "checks", "commercial_check.py"),
}
CHECKS = ("writing", "history", "links")  # what runs by default
ON_REQUEST = ("commercial", "questions")  # only with --only: a product may carry prices of its own,
                                          # and a story may carry an open point into its build
BLOCKING = re.compile(r"^\s*[-*]\s*\**blocking\b", re.I)
# History is what these hold: a closed epic, a decision that supersedes another, a source as of its date.
HISTORY_SKIP = ("changes/archive/", "decisions/", "sources/", "meta/")
LINK_SKIP = ("changes/archive/", "sources/")
WIKILINK = re.compile(r"!?\[\[([^\]\n]+?)\]\]")
_modules = {}


def _checker(name):
    if name not in _modules:
        path = CHECKERS[name]
        if not os.path.isfile(path):
            raise AdlcError(f"the {name} check needs {os.path.relpath(path, PLUGIN)}, which is missing")
        spec = importlib.util.spec_from_file_location(f"adlc_lint_{name}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _modules[name] = module
    return _modules[name]


def files(v, paths):
    """Wiki pages to check: the paths given (files or folders), or the whole wiki."""
    roots = [os.path.realpath(p) for p in paths] or [v.wiki]
    out = []
    for root in roots:
        if os.path.isfile(root):
            out.append(root)
        elif os.path.isdir(root):
            for folder, dirs, names in os.walk(root):
                dirs[:] = sorted(d for d in dirs if not d.startswith("."))
                out += [os.path.join(folder, n) for n in sorted(names) if n.endswith(".md")]
        else:
            raise AdlcError(f"no such file or folder: {root}")
    return [f for f in out if os.path.basename(f) != "log.md"]


def _rel(v, path):
    rel = os.path.relpath(path, v.wiki)
    return None if rel.startswith("..") else rel.replace(os.sep, "/")


def check_writing(v, paths, strict):
    import pathlib
    tells = _checker("writing")
    found = []
    for path in paths:
        for _, line, level, category, match, fix in tells.check_file(pathlib.Path(path)):
            if level == "fix" or strict:
                found.append({"check": "writing", "file": v.rel(path), "line": line,
                              "text": f"{category}: {match}" + (f" -> {fix}" if fix else "")})
    return found


def check_history(v, paths):
    history = _checker("history")
    found = []
    for path in paths:
        rel = _rel(v, path)
        if rel is None or rel.startswith(HISTORY_SKIP) or os.path.basename(path).startswith("_"):
            continue
        for n, line in history.body_lines(index.read(path)):
            if any(m.search(line) for m in history.MARKERS):
                found.append({"check": "history", "file": v.rel(path), "line": n,
                              "text": "history kept in the page: " + line.strip()[:100]})
    return found


def check_commercial(v, paths, strict):
    import pathlib
    commercial = _checker("commercial")
    found = []
    for path in paths:
        for _, line, level, category, match in commercial.check_file(pathlib.Path(path), [], []):
            if level == "fix" or strict:
                found.append({"check": "commercial", "file": v.rel(path), "line": line,
                              "text": f"{category}: {match} -> a term of the statement of work, not scope: remove it"})
    return found


def check_links(v, paths, ids):
    found = []
    for path in paths:
        rel = _rel(v, path)
        if rel is None or rel.startswith(LINK_SKIP):
            continue
        lines = index.read(path).split("\n")
        in_code = False
        for n in range(pages.body_start(lines), len(lines)):
            line = lines[n]
            if line.lstrip().startswith(pages.FENCE):
                in_code = not in_code
                continue
            if in_code:
                continue
            for m in WIKILINK.finditer(re.sub(r"`[^`]*`", "", line)):
                target = re.split(r"\\?\||#", m.group(1), maxsplit=1)[0].strip()
                if pages.ID.match(target) and target not in ids:
                    found.append({"check": "links", "file": v.rel(path), "line": n + 1,
                                  "text": f"[[{target}]] is not in the index: no page or section has that id"})
    return found


def check_questions(v, paths):
    """A story of an open epic whose `## Open` section holds a line marked as blocking."""
    found = []
    for path in paths:
        rel = _rel(v, path)
        parts = rel.split("/") if rel else []
        if len(parts) != 4 or parts[0] != "changes" or parts[1] == "archive" or parts[3] != parts[2] + ".md":
            continue
        lines = index.read(path).split("\n")
        span = pages.section(lines, "Open")
        for n in range(span[0] + 1, span[1]) if span else ():
            if BLOCKING.match(lines[n]):
                found.append({"check": "questions", "file": v.rel(path), "line": n + 1,
                              "text": "a blocking question is open: " + lines[n].strip()[:120]})
    return found


def cmd_lint(v, a):
    checks = a.only or list(CHECKS)
    paths = files(v, a.paths)
    found = []
    if "writing" in checks:
        found += check_writing(v, paths, a.strict)
    if "history" in checks:
        found += check_history(v, paths)
    if "commercial" in checks:
        found += check_commercial(v, paths, a.strict)
    if "questions" in checks:
        found += check_questions(v, paths)
    if "links" in checks:
        found += check_links(v, paths, index.refresh(v)[0]["ids"])
    found.sort(key=lambda f: (f["file"], f["line"], f["check"]))
    lines = [f"{f['file']}:{f['line']}: [{f['check']}] {f['text']}" for f in found]
    counts = {c: sum(1 for f in found if f["check"] == c) for c in checks}
    lines.append(f"{len(paths)} page(s): " + ", ".join(f"{n} {c}" for c, n in counts.items()) + " finding(s)")
    return Out(1 if found else 0, {"pages": len(paths), "counts": counts, "findings": found}, lines)


def register(sub, common):
    p = sub.add_parser("lint", parents=[common],
                       help="check pages: the writing check, no history in a page, a link by id resolves")
    p.add_argument("paths", nargs="*", help="files or folders (default: the whole wiki)")
    p.add_argument("--only", action="append", choices=CHECKS + ON_REQUEST,
                   help="run one check (repeatable); `commercial` and `questions` run only when named")
    p.add_argument("--strict", action="store_true", help="writing check: report the findings marked for review too")
    p.set_defaults(run=cmd_lint)
