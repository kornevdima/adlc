"""`adlc facts add | list | check | confirm | expire`: learned facts with a citation and a re-check date.

One JSON object per line in `.adlc/local/facts.jsonl`. A fact is dropped or confirmed at its
re-check date; confirming it in use gives it a new date, reading it does not.
"""
import datetime
import json
import os
import re

from . import schema, vault
from .out import Out
from .vault import AdlcError

DEFAULT_RECHECK_DAYS = 90
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def read(v):
    """(facts, problems): every line that parses and fits the schema, and what is wrong with the rest."""
    facts, bad = [], []
    if not os.path.exists(v.facts):
        return facts, bad
    with open(v.facts, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                bad.append(f"line {n}: not JSON ({e.msg})")
                continue
            errors = schema.check(row, "fact")
            if errors:
                bad.append(f"line {n}: " + "; ".join(f"{p} {m}" for p, m in errors))
            else:
                facts.append(row)
    return facts, bad


def _read_for_write(v):
    facts, bad = read(v)
    if bad:  # rewriting the file would drop these lines
        raise AdlcError(f"{v.rel(v.facts)} has {len(bad)} bad line(s), fix them first: {bad[0]}")
    return facts


def recheck_days(v):
    try:
        data = vault.read_json(v.profile)
    except AdlcError:
        return DEFAULT_RECHECK_DAYS
    days = data.get("facts", {}).get("recheck_days") if isinstance(data, dict) else None
    return days if isinstance(days, int) and days > 0 else DEFAULT_RECHECK_DAYS


def parse_citation(text):
    """`file:<path>[:<from>-<to>]`, `page:<page>[#<section>]` or `session:<ref>`."""
    kind, _, rest = text.partition(":")
    if not rest:
        raise AdlcError(f"bad citation {text!r}: use file:<path>[:<from>-<to>], page:<page>[#<section>] or session:<ref>")
    if kind == "file":
        m = re.match(r"^(.*?)(?::(\d+)(?:-(\d+))?)?$", rest)
        cite = {"type": "file", "path": m.group(1)}
        if m.group(2):
            first, last = int(m.group(2)), int(m.group(3) or m.group(2))
            if first < 1 or last < first:
                raise AdlcError(f"bad line range in {text!r}")
            cite["lines"] = [first, last]
        return cite
    if kind == "page":
        page, _, section = rest.partition("#")
        cite = {"type": "page", "page": page.strip()}
        if section.strip():
            cite["section"] = section.strip()
        return cite
    if kind == "session":
        return {"type": "session", "ref": rest}
    raise AdlcError(f"bad citation type {kind!r}: file, page or session")


def _inside(root, path):
    root = os.path.realpath(root)
    full = os.path.realpath(os.path.join(root, path))
    return full if full == root or full.startswith(root + os.sep) else None


def _page_file(v, page):
    """A wiki page by its path under wiki/, or by its file name anywhere in the wiki."""
    if not os.path.isdir(v.wiki):
        return None
    name = page if page.endswith(".md") else page + ".md"
    direct = _inside(v.wiki, name)
    if direct and os.path.isfile(direct):
        return direct
    if "/" in page:
        return None
    for folder, dirs, files in os.walk(v.wiki):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        if name in files:
            return os.path.join(folder, name)
    return None


def unresolved(v, cite):
    """Why a citation no longer resolves; None when it does."""
    if cite["type"] == "session":
        return None  # the operator's words: nothing on disk to check
    if cite["type"] == "file":
        full = _inside(v.root, cite["path"])
        if not full or not os.path.isfile(full):
            return f"no file {cite['path']}"
        if "lines" in cite:
            with open(full, "rb") as f:
                count = sum(1 for _ in f)
            if cite["lines"][1] > count:
                return f"{cite['path']} has {count} lines, the citation names {cite['lines'][0]}-{cite['lines'][1]}"
        return None
    full = _page_file(v, cite["page"])
    if not full:
        return f"no wiki page {cite['page']}"
    if "section" in cite:
        with open(full, encoding="utf-8", errors="replace") as f:
            heads = [m.group(1) for m in map(HEADING.match, f.read().splitlines()) if m]
        if cite["section"] not in heads:
            return f"no section {cite['section']!r} on {cite['page']}"
    return None


def findings(v, fact, today):
    out = []
    if not fact["citations"]:
        out.append("no citation")
    for cite in fact["citations"]:
        why = unresolved(v, cite)
        if why:
            out.append(why)
    if datetime.date.fromisoformat(fact["recheck"]) < today:
        out.append(f"re-check was due on {fact['recheck']}")
    return out


def _show(fact):
    return f"{fact['id']} [{fact['subject']}] {fact['fact']} (re-check {fact['recheck']})"


def cmd_add(v, a):
    facts = _read_for_write(v)
    if not a.cite:
        raise AdlcError("a fact needs a citation: --cite file:<path>[:<from>-<to>], page:<page>[#<section>] or session:<ref>")
    today = vault.today()
    number = max([int(f["id"][2:]) for f in facts] or [0]) + 1
    fact = {
        "schema": "adlc.fact/1", "id": f"f-{number:04d}", "subject": a.subject, "fact": a.fact,
        "reason": a.reason, "citations": [parse_citation(c) for c in a.cite],
        "stored": today.isoformat(),
        "recheck": (today + datetime.timedelta(days=recheck_days(v))).isoformat(), "scope": a.scope,
    }
    errors = schema.check(fact, "fact")
    if errors:
        raise AdlcError("not stored: " + "; ".join(f"{p} {m}" for p, m in errors))
    missing = [w for w in (unresolved(v, c) for c in fact["citations"]) if w]
    if missing:
        raise AdlcError("not stored, a citation does not resolve: " + "; ".join(missing))
    vault.write_jsonl(v.facts, facts + [fact])
    return Out(0, {"fact": fact}, [f"stored {_show(fact)}"])


def cmd_list(v, a):
    facts, bad = read(v)
    rows = [f for f in facts if not a.subject or f["subject"] == a.subject]
    lines = [_show(f) for f in rows] + [f"{len(rows)} fact(s)"]
    return Out(0, {"facts": rows, "bad_lines": bad}, lines)


def cmd_check(v, a):
    facts, bad = read(v)
    today = vault.today()
    rows = []
    for fact in facts:
        found = findings(v, fact, today)
        if found:
            rows.append({"id": fact["id"], "subject": fact["subject"], "fact": fact["fact"], "findings": found})
    lines = [f"{v.rel(v.facts)} {b}" for b in bad]
    for r in rows:
        lines.append(f"{r['id']} [{r['subject']}] {r['fact']}")
        lines += [f"  {w}" for w in r["findings"]]
    lines.append(f"{len(facts)} fact(s), {len(rows)} to confirm or expire" + (f", {len(bad)} bad line(s)" if bad else ""))
    return Out(1 if rows or bad else 0, {"facts": len(facts), "findings": rows, "bad_lines": bad}, lines)


def cmd_confirm(v, a):
    facts = _read_for_write(v)
    by_id = {f["id"]: f for f in facts}
    unknown = [i for i in a.ids if i not in by_id]
    if unknown:
        raise AdlcError("no such fact: " + ", ".join(unknown))
    today = vault.today()
    until = (today + datetime.timedelta(days=recheck_days(v))).isoformat()
    lines = []
    for i in a.ids:
        fact = by_id[i]
        broken = [w for w in (unresolved(v, c) for c in fact["citations"]) if w]
        if broken or not fact["citations"]:
            raise AdlcError(f"{i} not confirmed, its citation does not hold: " + "; ".join(broken or ["no citation"]))
        fact["confirmed"], fact["recheck"] = today.isoformat(), until
        lines.append(f"confirmed {_show(fact)}")
    vault.write_jsonl(v.facts, facts)
    return Out(0, {"confirmed": a.ids, "recheck": until}, lines)


def cmd_expire(v, a):
    facts = _read_for_write(v)
    if bool(a.ids) == bool(a.due):
        raise AdlcError("expire takes fact ids, or --due for every fact past its re-check date")
    today = vault.today()
    if a.due:
        drop = {f["id"] for f in facts if datetime.date.fromisoformat(f["recheck"]) < today}
    else:
        drop = set(a.ids)
        unknown = sorted(drop - {f["id"] for f in facts})
        if unknown:
            raise AdlcError("no such fact: " + ", ".join(unknown))
    gone = [f for f in facts if f["id"] in drop]
    if gone:
        vault.write_jsonl(v.facts, [f for f in facts if f["id"] not in drop])
    lines = [f"expired {_show(f)}" for f in gone] + [f"{len(gone)} fact(s) expired, {len(facts) - len(gone)} kept"]
    return Out(0, {"expired": gone, "kept": len(facts) - len(gone)}, lines)


def register(sub, common):
    p = sub.add_parser("facts", help="the fact store: learned facts with a citation and a re-check date")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("add", parents=[common], help="store a fact with its reason and at least one citation")
    x.add_argument("--subject", required=True)
    x.add_argument("--fact", required=True)
    x.add_argument("--reason", required=True)
    x.add_argument("--cite", action="append", metavar="CITATION",
                   help="file:<path>[:<from>-<to>], page:<page>[#<section>] or session:<ref> (repeatable)")
    x.add_argument("--scope", default="vault", help="vault (default) or service:<name>")
    x.set_defaults(run=cmd_add)
    x = s.add_parser("list", parents=[common], help="print the facts")
    x.add_argument("--subject")
    x.set_defaults(run=cmd_list)
    x = s.add_parser("check", parents=[common],
                     help="list facts with no citation, a citation that no longer resolves, or a re-check date in the past")
    x.set_defaults(run=cmd_check)
    x = s.add_parser("confirm", parents=[common], help="a fact held in use: give it a new re-check date")
    x.add_argument("ids", nargs="+", metavar="id")
    x.set_defaults(run=cmd_confirm)
    x = s.add_parser("expire", parents=[common], help="drop facts by id, or every fact past its date with --due")
    x.add_argument("ids", nargs="*", metavar="id")
    x.add_argument("--due", action="store_true")
    x.set_defaults(run=cmd_expire)
