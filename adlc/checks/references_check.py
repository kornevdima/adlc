#!/usr/bin/env python3
"""Check the plugin's references/ folder: every file is loaded by something, and no relative link is dead.

    python3 adlc/checks/references_check.py            # the plugin this script is in
    python3 adlc/checks/references_check.py <plugin root>

A reference is loaded when a live file names it: a skill, a worker, a workflow, a template, a hook
file, a helper script, the `adlc` package, README.md or AGENTS.md. Naming its folder with a trailing
slash (`references/ba/`) loads every file directly in that folder. A reference that a loaded
reference names, by path or by file name, is loaded too.

Findings (each printed as `file: RULE: detail`):

  UNLOADED   nothing names the file. It describes something no session will read: delete it,
             or name it where it is used
  DEAD       a relative Markdown link to a file that does not exist

Run in the release steps. Exit code: 0 clean, 1 findings, 2 bad input. Standard library only.
"""
import os
import re
import sys

LIVE_DIRS = ("skills", "agents", "workflows", "templates", "hooks", "bin", "adlc")
LIVE_FILES = ("README.md", "AGENTS.md")
LIVE_TYPES = (".md", ".py", ".json", ".sh", "")
LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
# A link that is an example inside a document kept as received.
DEAD_ALLOW = {("references/llm-wiki-pattern-spec.md", "path/to/file.md")}


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def live_text(root):
    parts = [read(os.path.join(root, name)) for name in LIVE_FILES]
    for folder in LIVE_DIRS:
        for d, dirs, files in os.walk(os.path.join(root, folder)):
            dirs[:] = [x for x in dirs if x not in ("__pycache__", "tests")]
            for name in files:
                if os.path.splitext(name)[1] in LIVE_TYPES and not name.startswith("test_"):
                    parts.append(read(os.path.join(d, name)))
    return "\n".join(parts)


def references(root):
    out = []
    for d, _, files in os.walk(os.path.join(root, "references")):
        out += [os.path.relpath(os.path.join(d, n), root).replace(os.sep, "/") for n in files if n.endswith(".md")]
    return sorted(out)


def named_in(text, ref):
    """Whether `text` names the reference: by its path, or by its folder with a trailing slash."""
    folder = ref.rsplit("/", 1)[0] + "/"
    return ref in text or re.search(re.escape(folder) + r"(?![\w.<-])", text) is not None


def check(root):
    refs = references(root)
    texts = {r: read(os.path.join(root, r)) for r in refs}
    live = live_text(root)
    loaded = {r for r in refs if named_in(live, r)}
    grew = True
    while grew:  # a reference named by a loaded reference is loaded too
        grew = False
        for r in refs:
            if r in loaded:
                continue
            name = r.rsplit("/", 1)[1]
            if any(named_in(texts[l], r) or re.search(r"(?<![\w-])" + re.escape(name), texts[l]) for l in loaded):
                loaded.add(r)
                grew = True
    findings = [f"{r}: UNLOADED: no skill, worker, workflow, script or loaded reference names it" for r in refs if r not in loaded]
    for r in refs:
        for target in LINK.findall(texts[r]):
            if target.startswith(("http://", "https://")) or (r, target) in DEAD_ALLOW:
                continue
            if not os.path.exists(os.path.normpath(os.path.join(root, os.path.dirname(r), target))):
                findings.append(f"{r}: DEAD: link to {target}")
    return refs, findings


def main(argv):
    if len(argv) > 1 or (argv and argv[0] in ("-h", "--help")):
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    root = os.path.abspath(argv[0]) if argv else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isdir(os.path.join(root, "references")):
        print(f"no references/ folder in {root}", file=sys.stderr)
        return 2
    refs, findings = check(root)
    for line in findings:
        print(line)
    print(f"{len(refs)} reference(s), {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
