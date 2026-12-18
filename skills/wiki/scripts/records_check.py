#!/usr/bin/env python3
"""Check that the roll-ups of a Mode ADLC vault agree with its planning records.

    python3 records_check.py --vault .                # every check
    python3 records_check.py --vault . --log-days 30  # read 30 days of log.md (default 14)

The story, epic, release and sprint pages are the planning records. A run ledger
(`wiki/sprints/_run *.md`), mission control, `hot.md` and `log.md` are roll-ups: they
point at the records and go stale when a record changes. This script lists where a
roll-up has drifted, so nobody acts on the stale copy:

    marker        a ledger line whose marker disagrees with the story's `status:`
                  ([ ] draft or ready, [→] in-progress, [✓] done, [!] blocked)
    ledger-state  a ledger story line that says what the story waits for; that text
                  belongs on the story page, the ledger line only points at it
    no-page       a work-item id named in a ledger, mission control, hot.md or a
                  recent log.md entry that has no page and no glossary entry

A work-item id is one whose prefix is used by a page in `user-stories/`, `epics/`,
`features/`, `bugs/`, `decisions/`, `releases/` or `sprints/` (so `UTF-8` or `SHA-256`
are never read as ids). Frontmatter, code blocks and inline code are skipped. `log.md`
is append-only: only its entries of the last `--log-days` days are read, and a finding
there is fixed by filing the page, never by editing the entry.

Writes nothing. Standard library only. Exit 0 when clean, 1 on findings, 2 on bad input.
"""
import argparse
import datetime
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ID = r"[A-Z]{1,5}(?:-(?:[A-Z]{1,5}|\d{2,4}))*-\d{2,4}"  # the same grammar as glossary.py
PAGE_ID = re.compile(rf"^({ID})(?=\s|-|$)")
MENTION = re.compile(rf"(?<![A-Za-z0-9\-_/#])({ID})(?![A-Za-z0-9_]|-\d)")
LEDGER_LINE = re.compile(rf"^\s*[-*]\s+\[(.)\]\s+\**({ID})\**(.*)$")
MARKERS = {" ": ("draft", "ready"), "→": ("in-progress",), ">": ("in-progress",),
           "✓": ("done",), "x": ("done",), "X": ("done",), "!": ("blocked",)}
WAITS = re.compile(r"\b(wait(s|ing)? (for|on)|pending (ruling|decision|answer|sign-off)|blocked (on|by)|"
                   r"needs? (a |the )?(ruling|decision|answer)|awaiting)\b", re.I)
WORK_FOLDERS = ("user-stories", "epics", "features", "bugs", "decisions", "releases", "sprints")
LOG_ENTRY = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})\]")


def fail(msg):
    print(f"records_check: {msg}", file=sys.stderr)
    sys.exit(2)


def prefix(ident):
    return re.match(r"^((?:[A-Z]{1,5}-)+)", ident).group(1)


def status_of(path):
    m = re.match(r"﻿?---\s*\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
    s = re.search(r"^status:\s*[\"']?([A-Za-z-]+)", m.group(1), re.M) if m else None
    return s.group(1) if s else ""


def body_lines(text, since=None):
    """(line number, line) outside frontmatter and code, inline code blanked.

    With `since` (a date), only the lines of log entries dated on or after it.
    """
    lines = text.splitlines()
    in_fm = bool(lines) and lines[0].strip() == "---"
    in_code, live = False, since is None
    for n, line in enumerate(lines, 1):
        if in_fm:
            in_fm = not (n > 1 and line.strip() == "---")
            continue
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code:
            continue
        if since is not None:
            entry = LOG_ENTRY.match(line)
            if entry:
                live = entry.group(1) >= since.isoformat()
            elif line.startswith("## "):
                live = False
            if not live:
                continue
        yield n, re.sub(r"`[^`]*`", "", line)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", default=".", help="vault root (the directory holding wiki/)")
    ap.add_argument("--log-days", type=int, default=14, help="how many days of log.md to read (default 14)")
    args = ap.parse_args()
    root = pathlib.Path(args.vault).resolve()
    wiki = root / "wiki"
    if not wiki.is_dir():
        fail(f"no wiki/ under {root}")

    # The records: every page whose filename starts with an id, and the glossary's entries.
    pages, known, work_prefixes = {}, set(), set()
    for p in wiki.rglob("*.md"):
        if p.name.startswith("_"):
            continue
        m = PAGE_ID.match(p.stem)
        if not m:
            continue
        ident = m.group(1)
        parts = ident.split("-")
        # ADR-005-404-page.md may be ADR-005 with a title that opens with a number: every
        # leading form counts as having a page, so the check never invents a missing one.
        for k in range(2, len(parts) + 1):
            if parts[k - 1].isdigit():
                known.add("-".join(parts[:k]))
        pages.setdefault(ident, p)
        if p.relative_to(wiki).parts[0] in WORK_FOLDERS:
            work_prefixes.add(prefix(ident))
    glossary = wiki / "glossary.md"
    if glossary.is_file():
        known.update(re.findall(r"^### (\S+)", glossary.read_text(encoding="utf-8"), re.M))

    findings = []
    rel = lambda p: p.relative_to(root).as_posix()

    ledgers = sorted((wiki / "sprints").glob("_run *.md")) if (wiki / "sprints").is_dir() else []
    for ledger in ledgers:
        for n, line in body_lines(ledger.read_text(encoding="utf-8")):
            m = LEDGER_LINE.match(line)
            if not m:
                continue
            marker, ident, rest = m.group(1), m.group(2), m.group(3)
            page = pages.get(ident)
            if page is not None and marker in MARKERS:
                status = status_of(page)
                if status and status not in MARKERS[marker]:
                    findings.append((rel(ledger), n, "marker",
                                     f"{ident} is [{marker}] here and `status: {status}` on {rel(page)}; "
                                     "the page wins, correct the marker or the page"))
            if WAITS.search(rest):
                findings.append((rel(ledger), n, "ledger-state",
                                 f"{ident}: the line says what the story waits for; write that on the "
                                 "story page and leave a pointer here"))

    since = datetime.date.today() - datetime.timedelta(days=args.log_days)
    rollups = [(p, None) for p in ledgers]
    rollups += [(wiki / "meta" / "mission-control.md", None), (wiki / "hot.md", None), (wiki / "log.md", since)]
    for path, window in rollups:
        if not path.is_file():
            continue
        seen = set()
        for n, line in body_lines(path.read_text(encoding="utf-8"), window):
            for m in MENTION.finditer(line):
                ident = m.group(1)
                if ident in known or ident in seen or prefix(ident) not in work_prefixes:
                    continue
                seen.add(ident)
                findings.append((rel(path), n, "no-page",
                                 f"{ident} is named here and has no page; file the page "
                                 "(a draft story, a feature, a question or a decision) or correct the id"))

    for path, n, kind, text in findings:
        print(f"{path}:{n}: [{kind}] {text}")
    counts = {k: sum(1 for f in findings if f[2] == k) for k in ("marker", "ledger-state", "no-page")}
    print(f"records_check: {len(ledgers)} run ledger(s); {counts['marker']} marker, "
          f"{counts['ledger-state']} ledger-state, {counts['no-page']} no-page")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
