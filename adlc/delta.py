"""`adlc delta check | merge`: a story's requirement changes against the capability pages.

A delta is checked against the text it was written from: MODIFIED, REMOVED and IMPLEMENTED carry `base`,
the short hash of the requirement when the delta was written. A base that no longer matches
stops the merge, for the dispatcher to keep the requirement that matches what is built.
"""
import os

from . import index, pages, vault
from .out import Out
from .vault import AdlcError


def find_story(v, story):
    """(wiki-relative folder, epic) of an open story; bad input when there is none."""
    hits = [(folder, epic) for epic, sid, folder, archived in index.story_pages(v) if sid == story and not archived]
    if not hits:
        archived = [f for e, sid, f, arch in index.story_pages(v) if sid == story and arch]
        raise AdlcError(f"{story} is archived with its epic: {archived[0]}" if archived
                        else f"no story folder for {story} under wiki/changes/")
    if len(hits) > 1:
        raise AdlcError(f"{story} has two folders: " + ", ".join(f for f, _ in hits))
    return hits[0]


class Plan:
    """What a story's delta would do, and why it cannot."""

    def __init__(self, v, story):
        self.story = story
        self.folder, self.epic = find_story(v, story)
        self.page = os.path.join(v.wiki, self.folder, f"{story}.md")
        if not os.path.isfile(self.page):
            raise AdlcError(f"no story page wiki/{self.folder}/{story}.md")
        self.text = index.read(self.page)
        fm = pages.frontmatter(self.text)
        self.merged = fm.get("merged")
        self.epic = fm.get("epic") or self.epic
        self.changes, parse = pages.changes(self.text.split("\n"))
        self.problems = [f"wiki/{self.folder}/{story}.md {p}" for p in parse]
        self.caps = {name: (rel, text) for name, rel, text in index.capability_pages(v)}
        if not self.merged:
            self._check()

    def _check(self):
        everywhere = {}
        for name, (rel, text) in self.caps.items():
            for r in pages.requirements(text.split("\n"))[0]:
                everywhere[r.id] = (name, r)
        seen = set()
        for c in self.changes:
            what = f"{c.op} {c.id}"
            if c.id in seen:
                self.problems.append(f"{what}: the story changes {c.id} twice")
            seen.add(c.id)
            if not pages.REQ_ID.match(c.id):
                self.problems.append(f"{what}: a requirement id is FR, NFR, SR or BR and a number")
                continue
            if c.capability not in self.caps:
                self.problems.append(f"{what}: no capability page [[{c.capability}]]")
                continue
            if c.op == "ADDED":
                if c.id in everywhere:
                    self.problems.append(f"{what}: {c.id} already exists on [[{everywhere[c.id][0]}]]; "
                                         "take a new id with `adlc index next`")
                if not c.title:
                    self.problems.append(f"{what}: an added requirement needs a title after its id")
                if not c.content:
                    self.problems.append(f"{what}: no requirement text")
                continue
            if c.id not in everywhere or everywhere[c.id][0] != c.capability:
                where = f"it is on [[{everywhere[c.id][0]}]]" if c.id in everywhere else "it is on no capability page"
                self.problems.append(f"{what}: {c.id} is not on [[{c.capability}]]; {where}")
                continue
            current = everywhere[c.id][1]
            if not c.base:
                self.problems.append(f"{what}: no `base:` line; the requirement's hash is {current.hash} "
                                     f"(`adlc index resolve {c.id}`)")
            elif c.base != current.hash:
                self.problems.append(f"{what}: the requirement has moved. The delta was written against {c.base}, "
                                     f"the page is now {current.hash}. Read [[{c.capability}]], keep the requirement "
                                     "that matches what is built, and rewrite the delta with the new base")
            if c.op == "MODIFIED" and not c.content:
                self.problems.append(f"{what}: no requirement text")
            if c.op == "IMPLEMENTED" and c.content:
                self.problems.append(f"{what}: a requirement built as it is written takes no text; "
                                     "to change its text, write MODIFIED")

    def rows(self):
        return [{"op": c.op, "id": c.id, "capability": c.capability, "base": c.base} for c in self.changes]


def apply(text, change, epic):
    """A capability page with one change applied."""
    lines = text.split("\n")
    reqs, _ = pages.requirements(lines)
    current = next((r for r in reqs if r.id == change.id), None)
    if change.op == "ADDED":
        start, end = pages.section(lines, "Requirements")
        while end > start + 1 and not lines[end - 1].strip():
            end -= 1
        block = [""] + pages.render(change.id, change.title, change.content, "implemented", epic)
        tail = lines[end:]
        while tail and not tail[0].strip():
            tail.pop(0)
        return "\n".join(lines[:end] + block + tail)
    if change.op == "MODIFIED":
        block = pages.render(change.id, change.title or current.title, change.content, "implemented", epic)
    elif change.op == "IMPLEMENTED":  # the text stands; only its status and since change
        block = pages.render(change.id, current.title, current.content, "implemented", epic)
    else:
        block = []
    tail = lines[current.end:]
    while tail and not tail[0].strip():
        tail.pop(0)
    head = lines[:current.start]
    if not block:
        while head and not head[-1].strip():
            head.pop()
        head.append("")
    return "\n".join(head + block + tail)


def cmd_check(v, a):
    if bool(a.story) == bool(a.all):
        raise AdlcError("check takes a story id, or --all for every open story not yet merged")
    stories = [a.story] if a.story else sorted({sid for _, sid, _, archived in index.story_pages(v) if not archived})
    rows, lines, failed = [], [], 0
    touched = {}
    for sid in stories:
        plan = Plan(v, sid)
        if plan.merged and a.all:
            continue
        state = "merged" if plan.merged else ("stops" if plan.problems else "ready")
        rows.append({"story": sid, "state": state, "merged": plan.merged, "changes": plan.rows(), "problems": plan.problems})
        if plan.merged:
            lines.append(f"{sid}: merged on {plan.merged}")
            continue
        failed += bool(plan.problems)
        lines.append(f"{sid}: {len(plan.changes)} change(s), " + ("ready to merge" if not plan.problems else "the merge would stop"))
        lines += [f"  {p}" for p in plan.problems]
        for c in plan.changes:
            if c.op != "ADDED":
                touched.setdefault(c.id, []).append(sid)
    shared = {rid: sids for rid, sids in touched.items() if len(sids) > 1}
    for rid, sids in sorted(shared.items()):
        lines.append(f"note: {rid} is changed by {' and '.join(sids)}; the second to merge will stop on a moved base")
    return Out(1 if failed else 0, {"stories": rows, "shared": shared}, lines)


def cmd_merge(v, a):
    plan = Plan(v, a.story)
    if plan.merged:
        return Out(0, {"story": a.story, "state": "merged", "merged": plan.merged, "pages": []},
                   [f"{a.story}: already merged on {plan.merged}"])
    if plan.problems:
        return Out(1, {"story": a.story, "state": "stops", "problems": plan.problems, "pages": []},
                   [f"{a.story}: not merged, nothing written"] + [f"  {p}" for p in plan.problems])
    texts = {name: text for name, (rel, text) in plan.caps.items()}
    for c in plan.changes:
        texts[c.capability] = apply(texts[c.capability], c, plan.epic)
    changed = [name for name, (rel, text) in plan.caps.items() if texts[name] != text]
    for name in changed:
        vault.write_text(os.path.join(v.wiki, plan.caps[name][0]), texts[name])
    today = vault.today().isoformat()
    vault.write_text(plan.page, pages.set_frontmatter(plan.text, "merged", today))
    index.refresh(v)
    lines = [f"{a.story}: merged {len(plan.changes)} change(s) into {len(changed)} capability page(s)"]
    lines += [f"  {c.op} {c.id} in wiki/{plan.caps[c.capability][0]}" for c in plan.changes]
    return Out(0, {"story": a.story, "state": "merged", "merged": today, "changes": plan.rows(),
                   "pages": [plan.caps[n][0] for n in changed]}, lines)


def register(sub, common):
    p = sub.add_parser("delta", help="a story's requirement changes against the capability pages")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("check", parents=[common], help="would the story's delta merge: every base matches, every id is free or present")
    x.add_argument("story", nargs="?")
    x.add_argument("--all", action="store_true", help="every open story that is not merged yet")
    x.set_defaults(run=cmd_check)
    x = s.add_parser("merge", parents=[common], help="rewrite the capability pages from the story's delta; stops on a moved base")
    x.add_argument("story")
    x.set_defaults(run=cmd_merge)
