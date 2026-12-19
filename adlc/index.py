"""`adlc index build | resolve | register | board | next`: ids to pages, registers and the board.

The index is `.adlc/local/index.json`, rebuilt from the pages every time one of these runs:
it is never committed, never merged and never read stale.
"""
import datetime
import os
import re

from . import pages, schema, vault
from .out import Out
from .vault import AdlcError

RECORDS = ("contract.md", "review.md", "verification.md")
REGISTERS = ("requirements", "stories", "bugs", "epics", "decisions", "approvals", "tests")
GOVERNANCE = ("tool", "use_case", "expires")  # what a decision record with `scope: governance` also carries
DEFAULT_WARN_DAYS = 60
BOARD_ORDER = ("planned", "ready", "in-progress", "review", "blocked", "done")


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def _md(folder):
    return sorted(n for n in os.listdir(folder) if n.endswith(".md") and not n.startswith("_")) \
        if os.path.isdir(folder) else []


def _folders(folder):
    return sorted(n for n in os.listdir(folder) if os.path.isdir(os.path.join(folder, n)) and not n.startswith(".")) \
        if os.path.isdir(folder) else []


def _name(heading, ident):
    """A page's title without its id in front."""
    heading = heading or ""
    return heading[len(ident):].strip() if heading.startswith(ident) else heading


def capability_pages(v):
    """(title, wiki-relative path, text) for every capability page."""
    folder = os.path.join(v.wiki, "capabilities")
    return [(n[:-3], f"capabilities/{n}", read(os.path.join(folder, n))) for n in _md(folder)]


def story_pages(v, archived=True):
    """(epic id, story id, wiki-relative folder, is archived) for every story folder."""
    out = []
    roots = [("changes", False)] + ([("changes/archive", True)] if archived else [])
    for root, is_archived in roots:
        for epic in _folders(os.path.join(v.wiki, root)):
            if epic == "archive" and not is_archived:
                continue
            for story in _folders(os.path.join(v.wiki, root, epic)):
                out.append((epic, story, f"{root}/{epic}/{story}", is_archived))
    return out


def service_wikis(v):
    """{service: vault-relative path of its code wiki}, for the services the profile describes."""
    try:
        data = vault.read_json(v.profile)
    except AdlcError:
        return {}
    out = {}
    for name, svc in (data.get("services") or {}).items() if isinstance(data, dict) else []:
        if isinstance(svc, dict) and isinstance(svc.get("path"), str):
            out[name] = os.path.join(svc["path"], "wiki").replace(os.sep, "/")
    return out


def service_records(v, wikis, folder):
    """{service: [vault-relative paths]}: a story's records in each service's code wiki, under the same change path."""
    found = {}
    for name, wiki in sorted(wikis.items()):
        there = os.path.join(v.root, wiki, folder)
        files = [f"{wiki}/{folder}/{n}" for n in _md(there)]
        if files:
            found[name] = files
    return found


def build(v):
    """(index, problems): everything with an id, read from the pages."""
    ids, problems, caps = {}, [], []
    wikis = service_wikis(v)

    def add(ident, entry):
        if ident in ids:
            problems.append(f"{ident} is on two pages: {ids[ident]['page']} and {entry['page']}")
            return
        ids[ident] = entry

    for name, rel, text in capability_pages(v):
        fm = pages.frontmatter(text)
        reqs, bad = pages.requirements(text.split("\n"))
        problems += [f"{rel}: {b}" for b in bad]
        caps.append({"title": name, "page": rel, "status": fm.get("status"), "domain": fm.get("domain"),
                     "requirements": [r.id for r in reqs]})
        for r in reqs:
            add(r.id, {"kind": "requirement", "page": rel, "section": r.heading, "title": r.title,
                       "status": r.status or "specified", "capability": name, "since": r.since, "base": r.hash})

    for root, archived in (("changes", False), ("changes/archive", True)):
        for epic in _folders(os.path.join(v.wiki, root)):
            if epic == "archive" and not archived:
                continue
            page = os.path.join(v.wiki, root, epic, f"{epic}.md")
            if not os.path.isfile(page):
                problems.append(f"{root}/{epic}/: no epic page {epic}.md")
                continue
            text = read(page)
            fm = pages.frontmatter(text)
            add(epic, {"kind": "epic", "page": f"{root}/{epic}/{epic}.md", "title": _name(pages.title(text), epic),
                       "status": fm.get("status") or "planned", "archived": archived})

    for epic, story, folder, archived in story_pages(v):
        page = os.path.join(v.wiki, folder, f"{story}.md")
        if not os.path.isfile(page):
            problems.append(f"{folder}/: no story page {story}.md")
            continue
        text = read(page)
        fm = pages.frontmatter(text)
        if fm.get("epic") and fm["epic"] != epic:
            problems.append(f"{folder}/{story}.md: frontmatter says epic {fm['epic']}, the folder is {epic}")
        deltas, bad = pages.changes(text.split("\n"))
        problems += [f"{folder}/{story}.md: {b}" for b in bad]
        merged = fm.get("merged")
        services = fm.get("services") or []
        add(story, {"kind": "bug" if fm.get("kind") == "bug" else "story", "page": f"{folder}/{story}.md",
                    "title": _name(pages.title(text), story), "status": fm.get("status") or "planned",
                    "epic": epic, "archived": archived, "services": services if isinstance(services, list) else [services],
                    "records": [r for r in RECORDS if os.path.isfile(os.path.join(v.wiki, folder, r))],
                    "service_records": service_records(v, wikis, folder),
                    "changes": [{"op": c.op, "id": c.id, "capability": c.capability} for c in deltas],
                    "merged": merged})
        if not merged and not archived:
            for c in deltas:
                if c.op == "ADDED" and c.id not in ids:  # not yet current behaviour: it lives on the story
                    add(c.id, {"kind": "requirement", "page": f"{folder}/{story}.md", "section": c.heading,
                               "title": c.title, "status": "proposed", "capability": c.capability, "story": story})
                elif c.op == "ADDED" and ids[c.id].get("status") == "proposed":
                    problems.append(f"{c.id} is added by two open stories: {ids[c.id]['story']} and {story}")

    for name in _md(os.path.join(v.wiki, "decisions")):
        text = read(os.path.join(v.wiki, "decisions", name))
        fm = pages.frontmatter(text)
        ident = fm.get("id") or name.split(" ")[0].replace(".md", "")
        if not pages.ID.match(str(ident)):
            problems.append(f"decisions/{name}: no id in the frontmatter or the file name")
            continue
        entry = {"kind": "decision", "page": f"decisions/{name}", "title": _name(pages.title(text), ident),
                 "status": fm.get("status") or "proposed"}
        if fm.get("scope") == "governance":
            entry["scope"] = "governance"
            for key in GOVERNANCE:
                entry[key] = str(fm[key]) if fm.get(key) else None
            for key in ("tool", "use_case"):
                if not entry[key]:
                    problems.append(f"decisions/{name}: a governance record names its {key.replace('_', ' ')} in the frontmatter")
            if entry["expires"] and _date(entry["expires"]) is None:
                problems.append(f"decisions/{name}: expires is not a date (YYYY-MM-DD): {entry['expires']}")
        add(ident, entry)

    def of(kind):
        return sorted((i for i, e in ids.items() if e["kind"] == kind), key=_sort_key)

    index = {
        "schema": "adlc.index/1",
        "built": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ids": {i: {k: x for k, x in ids[i].items() if x is not None} for i in sorted(ids, key=_sort_key)},
        "registers": {"requirements": of("requirement"), "stories": of("story"), "bugs": of("bug"),
                      "epics": of("epic"), "decisions": of("decision"),
                      "approvals": [i for i in of("decision") if ids[i].get("scope") == "governance"], "tests": []},
        "capabilities": [{k: x for k, x in c.items() if x is not None} for c in caps],
    }
    return index, problems


def _date(text):
    try:
        return datetime.date.fromisoformat(str(text))
    except ValueError:
        return None


def warn_days(v):
    """How long before its date an approval is listed as due: the profile's `governance.warn_days`, or 60."""
    try:
        data = vault.read_json(v.profile)
    except AdlcError:
        return DEFAULT_WARN_DAYS
    days = data.get("governance", {}).get("warn_days") if isinstance(data, dict) else None
    return days if isinstance(days, int) and days > 0 else DEFAULT_WARN_DAYS


def approvals(v, index, tool=None):
    """The governance records as rows. `due` is `expired` or `soon` on an accepted record, by its date."""
    today, window = vault.today(), warn_days(v)
    rows = []
    for i in index["registers"]["approvals"]:
        row = dict(index["ids"][i], id=i)
        if tool and (row.get("tool") or "").lower() != tool.lower():
            continue
        date = _date(row["expires"]) if row.get("expires") else None
        if row.get("status") == "accepted" and date:
            if date < today:
                row["due"] = "expired"
            elif (date - today).days <= window:
                row["due"] = "soon"
        rows.append(row)
    return rows


def _sort_key(ident):
    prefix, _, rest = ident.partition("-")
    return (prefix, [int(n) for n in re.findall(r"\d+", rest)], ident)


def refresh(v):
    """Build the index, write it and return (index, problems)."""
    index, problems = build(v)
    errors = schema.check(index, "index")
    if errors:
        raise RuntimeError(f"the index does not fit its schema: {errors}")
    vault.write_json(os.path.join(v.local, "index.json"), index)
    return index, problems


def _where(entry):
    return entry["page"] + (f"#{entry['section']}" if entry.get("section") else "")


def cmd_build(v, a):
    index, problems = refresh(v)
    reg = index["registers"]
    lines = [f"problem: {p}" for p in problems]
    lines.append(f"index built: {len(index['capabilities'])} capability page(s), {len(reg['requirements'])} requirement(s), "
                 f"{len(reg['epics'])} epic(s), {len(reg['stories']) + len(reg['bugs'])} story page(s), "
                 f"{len(reg['decisions'])} decision(s); {len(problems)} problem(s)")
    counts = {k: len(x) for k, x in reg.items()}
    return Out(1 if problems else 0, {"file": v.rel(os.path.join(v.local, "index.json")), "counts": counts,
                                      "capabilities": len(index["capabilities"]), "problems": problems}, lines)


def cmd_resolve(v, a):
    index, _ = refresh(v)
    entry = index["ids"].get(a.id)
    if entry is None:
        return Out(1, {"id": a.id, "found": False}, [f"{a.id} is not in the wiki"])
    lines = [f"{a.id} {entry['kind']}: wiki/{_where(entry)}"]
    lines.append("  " + ", ".join(f"{k} {entry[k]}" for k in ("status", "capability", "epic", "story", "since", "base")
                                  if entry.get(k)))
    return Out(0, dict(entry, id=a.id, found=True, file=os.path.join(v.wiki, entry["page"])), lines)


def cmd_register(v, a):
    index, _ = refresh(v)
    if a.tool and a.name != "approvals":
        raise AdlcError("--tool goes with the approvals register")
    rows = approvals(v, index, a.tool) if a.name == "approvals" else [dict(index["ids"][i], id=i) for i in index["registers"][a.name]]
    if a.status:
        rows = [r for r in rows if r.get("status") == a.status]
    if a.name == "approvals":
        lines = [f"{r['id']}  {r.get('status', '-'):<12} {r.get('expires') or 'no date':<10} {r.get('due', '-'):<8} "
                 f"{r.get('tool') or '-'}: {r.get('use_case') or '-'}" for r in rows]
        due = [r["id"] for r in rows if r.get("due")]
        lines.append(f"{len(rows)} governance record(s), {len(due)} due" + (f" for {a.tool}" if a.tool else ""))
        return Out(0, {"register": a.name, "rows": rows, "due": due, "warn_days": warn_days(v)}, lines)
    lines = [f"{r['id']}  {r.get('status', '-'):<12} {r.get('capability') or r.get('epic') or '-'}  {r.get('title', '')}"
             for r in rows]
    lines.append(f"{len(rows)} in the {a.name} register")
    return Out(0, {"register": a.name, "rows": rows}, lines)


def cmd_board(v, a):
    index, _ = refresh(v)
    ids = index["ids"]
    epics = []
    for epic in index["registers"]["epics"]:
        if ids[epic].get("archived") and not a.all:
            continue
        stories = [dict(ids[s], id=s) for s in index["registers"]["stories"] + index["registers"]["bugs"]
                   if ids[s].get("epic") == epic]
        statuses = sorted({s["status"] for s in stories},
                          key=lambda x: (BOARD_ORDER.index(x) if x in BOARD_ORDER else len(BOARD_ORDER), x))
        columns = {st: [{"id": s["id"], "title": s.get("title", ""), "kind": s["kind"]}
                        for s in sorted(stories, key=lambda s: _sort_key(s["id"])) if s["status"] == st]
                   for st in statuses}
        epics.append({"id": epic, "title": ids[epic].get("title", ""), "status": ids[epic]["status"],
                      "archived": bool(ids[epic].get("archived")), "columns": columns})
    lines = []
    for e in epics:
        lines.append(f"{e['id']} {e['title']} ({e['status']}{', archived' if e['archived'] else ''})")
        for status, cards in e["columns"].items():
            for card in cards:
                lines.append(f"  {status:<12} {card['id']} {card['title']}")
        if not e["columns"]:
            lines.append("  no stories")
    if not epics:
        lines.append("no open epic")
    return Out(0, {"epics": epics}, lines)


def next_id(index, prefix):
    numbers = [int(i.split("-")[1]) for i in index["ids"] if re.match(rf"^{re.escape(prefix)}-\d+$", i)]
    return f"{prefix}-{max(numbers or [0]) + 1:03d}" if prefix != "DEC" else f"DEC-{max(numbers or [0]) + 1:04d}"


def cmd_next(v, a):
    if not re.match(r"^[A-Z][A-Z0-9]*$", a.prefix):
        raise AdlcError(f"bad id prefix: {a.prefix!r}")
    index, _ = refresh(v)
    ident = next_id(index, a.prefix)
    return Out(0, {"prefix": a.prefix, "id": ident}, [ident])


def cmd_change(v, a):
    """An epic as one thing: its page, its stories, and each story's records wherever they sit."""
    index, _ = refresh(v)
    ids = index["ids"]
    epic = ids.get(a.epic)
    if epic is None or epic["kind"] != "epic":
        raise AdlcError(f"{a.epic} is not an epic in the wiki")
    stories = []
    for sid in index["registers"]["stories"] + index["registers"]["bugs"]:
        entry = ids[sid]
        if entry.get("epic") != a.epic:
            continue
        folder = os.path.dirname(entry["page"])
        stories.append({"id": sid, "kind": entry["kind"], "title": entry.get("title", ""), "status": entry["status"],
                        "page": "wiki/" + entry["page"], "merged": entry.get("merged"),
                        "changes": entry.get("changes", []),
                        "records": [f"wiki/{folder}/{r}" for r in entry.get("records", [])],
                        "service_records": entry.get("service_records", {})})
    data = {"id": a.epic, "title": epic.get("title", ""), "status": epic["status"], "archived": bool(epic.get("archived")),
            "page": "wiki/" + epic["page"], "stories": stories}
    lines = [f"{a.epic} {data['title']} ({data['status']}{', archived' if data['archived'] else ''}): {data['page']}"]
    for s in stories:
        lines.append(f"  {s['id']} {s['title']} ({s['status']}): {s['page']}")
        lines += [f"    {r}" for r in s["records"]]
        for service, files in s["service_records"].items():
            lines += [f"    {service}: {f}" for f in files]
    if not stories:
        lines.append("  no stories")
    return Out(0, data, lines)


def _run_folder(v):
    """The folder of the run a check belongs to: the one `adlc run exec` names, or the one open run."""
    from . import run as runs
    return os.path.join(runs.runs_dir(v), runs.pick(v, os.environ.get("ADLC_RUN")))


def cmd_capabilities(v, a):
    """The capability pages, and three checks that hold "no page before the list is approved"."""
    index, _ = refresh(v)
    names = [c["title"] for c in index["capabilities"]]
    if sum(map(bool, (a.baseline, a.none_new, a.match_run))) > 1:
        raise AdlcError("take one of --baseline, --none-new, --match-run")
    if a.baseline:
        vault.write_json(os.path.join(_run_folder(v), "capabilities-baseline.json"), {"capabilities": names})
        return Out(0, {"capabilities": names, "baseline": True}, [f"{len(names)} capability page(s) at the start of the run"])
    if a.none_new:
        path = os.path.join(_run_folder(v), "capabilities-baseline.json")
        before = vault.read_json(path)["capabilities"] if os.path.exists(path) else []
        new = [n for n in names if n not in before]
        lines = [f"written before the list was approved: wiki/capabilities/{n}.md" for n in new]
        lines.append("no capability page was written before the approval" if not new
                     else f"{len(new)} capability page(s) written before the list was approved: take them out, then resume")
        return Out(1 if new else 0, {"capabilities": names, "new": new}, lines)
    if a.match_run:
        state = vault.read_json(os.path.join(_run_folder(v), "state.json"))
        approved = state["steps"].get(a.step, {}).get("out", {}).get("capabilities")
        if not isinstance(approved, list):
            raise AdlcError(f"the run's step {a.step} recorded no capability list")
        extra = [n for n in names if n not in approved]
        absent = [n for n in approved if n not in names]
        lines = [f"not on the approved list: wiki/capabilities/{n}.md" for n in extra]
        lines += [f"approved and not written: {n}" for n in absent]
        lines.append(f"{len(approved)} approved, {len(names)} written" + ("" if extra or absent else ": they match"))
        return Out(1 if extra or absent else 0, {"approved": approved, "capabilities": names, "extra": extra, "absent": absent}, lines)
    lines = [f"{c.get('status') or '-':<12} {c['title']}  ({len(c.get('requirements', []))} requirement(s))" for c in index["capabilities"]]
    lines.append(f"{len(names)} capability page(s)")
    return Out(0, {"capabilities": index["capabilities"]}, lines)


def cmd_status(v, a):
    index, _ = refresh(v)
    entry = index["ids"].get(a.id)
    if entry is None or entry["kind"] not in ("story", "bug", "epic"):
        raise AdlcError(f"{a.id} is not a story or an epic in the wiki")
    if entry.get("archived"):
        raise AdlcError(f"{a.id} is archived")
    if not re.match(r"^[a-z][a-z-]*$", a.status):
        raise AdlcError(f"bad status: {a.status!r}")
    page = os.path.join(v.wiki, entry["page"])
    vault.write_text(page, pages.set_frontmatter(read(page), "status", a.status))
    refresh(v)
    return Out(0, {"id": a.id, "status": a.status, "was": entry["status"], "page": entry["page"]},
               [f"{a.id}: {entry['status']} -> {a.status}"])


def register(sub, common):
    p = sub.add_parser("index", help="ids to pages, the registers and the board, rebuilt from the pages")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("build", parents=[common], help="rebuild .adlc/local/index.json and report what does not parse")
    x.set_defaults(run=cmd_build)
    x = s.add_parser("resolve", parents=[common], help="print where an id lives: its page and section")
    x.add_argument("id")
    x.set_defaults(run=cmd_resolve)
    x = s.add_parser("register", parents=[common], help="print a register: " + ", ".join(REGISTERS))
    x.add_argument("name", choices=REGISTERS)
    x.add_argument("--status")
    x.add_argument("--tool", help="with approvals: the records for one tool or vendor")
    x.set_defaults(run=cmd_register)
    x = s.add_parser("board", parents=[common], help="the stories of each open epic by status")
    x.add_argument("--all", action="store_true", help="include archived epics")
    x.set_defaults(run=cmd_board)
    x = s.add_parser("change", parents=[common], help="an epic with its stories and every record of each, in the wiki and in the services' code wikis")
    x.add_argument("epic")
    x.set_defaults(run=cmd_change)
    x = s.add_parser("capabilities", parents=[common], help="the capability pages, and the checks on them a discovery run makes")
    x.add_argument("--baseline", action="store_true", help="note the pages that exist as the run starts")
    x.add_argument("--none-new", action="store_true", help="exit 1 when a page was written since the baseline")
    x.add_argument("--match-run", action="store_true", help="exit 1 unless the pages are exactly the list the run approved")
    x.add_argument("--step", default="capabilities-draft", help="the step that recorded the list (default: capabilities-draft)")
    x.set_defaults(run=cmd_capabilities)
    x = s.add_parser("status", parents=[common], help="set a story's or an epic's status on its page")
    x.add_argument("id")
    x.add_argument("status")
    x.set_defaults(run=cmd_status)
    x = s.add_parser("next", parents=[common], help="the next free id for a prefix, e.g. FR or US")
    x.add_argument("prefix")
    x.set_defaults(run=cmd_next)
