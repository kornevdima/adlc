"""`adlc sources status | record | rebuild | vault | drop`: what was ingested, and what an
older vault holds.

The manifest is `.adlc/local/manifest.json`: for each file under `.raw/`, its hash when it was
ingested and the source page written from it. It is one operator's file. A second operator
rebuilds it from the source pages, which carry the file and the hash in their frontmatter.

An older vault given to discovery as a source is read with `vault`: every page with an id, by
kind. `--missing` then says which of its requirement ids the new wiki does not hold, so a
requirement keeps its id or is dropped by a person's word.
"""
import hashlib
import os
import re

from . import index, pages, schema, vault
from .out import Out
from .vault import AdlcError

KINDS = (("requirement", ("FR", "NFR", "SR", "BR")), ("story", ("US",)), ("epic", ("EPIC",)),
         ("decision", ("DEC", "ADR")), ("bug", ("BUG",)))
LEADING_ID = re.compile(rf"^({pages.ID_TEXT})(?=[\s._]|$)")


def manifest_path(v):
    return os.path.join(v.local, "manifest.json")


def load(v):
    path = manifest_path(v)
    if not os.path.exists(path):
        return {"schema": "adlc.manifest/1", "sources": {}, "dropped": {}}
    data = vault.read_json(path)
    errors = schema.check(data, "manifest")
    if errors:
        raise AdlcError(f"{v.rel(path)} does not validate: " + "; ".join(f"{p} {m}" for p, m in errors[:3])
                        + ". Rebuild it with `adlc sources rebuild`")
    data.setdefault("dropped", {})
    return data


def save(v, data):
    errors = schema.check(data, "manifest")
    if errors:
        raise RuntimeError(f"the manifest does not fit its schema: {errors}")
    vault.write_json(manifest_path(v), data)


def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()[:16]


def raw_files(v):
    """Vault-relative paths of the files under `.raw/`, hidden files left out."""
    root = os.path.join(v.root, ".raw")
    out = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        out += [os.path.relpath(os.path.join(folder, n), v.root).replace(os.sep, "/")
                for n in sorted(names) if not n.startswith(".")]
    return sorted(out)


def states(v, data):
    """(path, state, page) for every source: new, changed, ingested, or gone from `.raw/`."""
    rows = []
    known = data["sources"]
    for rel in raw_files(v):
        entry = known.get(rel)
        if entry is None:
            rows.append((rel, "new", None))
        elif entry["hash"] != file_hash(os.path.join(v.root, rel)):
            rows.append((rel, "changed", entry["page"]))
        else:
            rows.append((rel, "ingested", entry["page"]))
    rows += [(rel, "gone", known[rel]["page"]) for rel in sorted(known) if not os.path.isfile(os.path.join(v.root, rel))]
    return rows


def cmd_status(v, a):
    rows = states(v, load(v))
    pending = [r for r in rows if r[1] in ("new", "changed")]
    lines = [f"{state:<8} {rel}" + (f"  ->  wiki/{page}" if page else "") for rel, state, page in rows]
    lines.append(f"{len(rows)} source(s): {len(pending)} to ingest, "
                 f"{sum(1 for r in rows if r[1] == 'ingested')} ingested, {sum(1 for r in rows if r[1] == 'gone')} gone from .raw/")
    data = {"sources": [{"file": rel, "state": state, "page": page} for rel, state, page in rows],
            "pending": [r[0] for r in pending]}
    return Out(1 if a.pending and pending else 0, data, lines)


def _source_page(v, page):
    """The wiki-relative path of a source page given by path or by name."""
    name = page if page.endswith(".md") else page + ".md"
    for candidate in (name, os.path.join("sources", name)):
        rel = os.path.relpath(os.path.realpath(os.path.join(v.wiki, candidate)), os.path.realpath(v.wiki)).replace(os.sep, "/")
        if rel.startswith("sources/") and os.path.isfile(os.path.join(v.wiki, rel)):
            return rel
    if os.path.isabs(page) or page.startswith("wiki/"):
        rel = os.path.relpath(os.path.realpath(os.path.join(v.root, page)), os.path.realpath(v.wiki)).replace(os.sep, "/")
        if rel.startswith("sources/") and os.path.isfile(os.path.join(v.wiki, rel)):
            return rel
    raise AdlcError(f"no source page {page} under wiki/sources/")


def cmd_record(v, a):
    full = os.path.realpath(a.file if os.path.isabs(a.file) else os.path.join(v.root, a.file))
    raw = os.path.realpath(os.path.join(v.root, ".raw"))
    if not full.startswith(raw + os.sep) or not os.path.isfile(full):
        raise AdlcError(f"{a.file} is not a file under .raw/")
    rel = os.path.relpath(full, v.root).replace(os.sep, "/")
    page = _source_page(v, a.page)
    digest = file_hash(full)
    path = os.path.join(v.wiki, page)
    text = pages.set_frontmatter(index.read(path), "source_file", f'"{rel}"')
    vault.write_text(path, pages.set_frontmatter(text, "source_hash", digest))
    data = load(v)
    data["sources"][rel] = {"hash": digest, "page": page, "ingested": vault.today().isoformat()}
    save(v, data)
    return Out(0, {"file": rel, "page": page, "hash": digest}, [f"recorded {rel} -> wiki/{page} ({digest})"])


def cmd_rebuild(v, a):
    """A second operator's manifest: from what the source pages say they were written from."""
    folder = os.path.join(v.wiki, "sources")
    data = load(v) if os.path.exists(manifest_path(v)) and not a.fresh else {"schema": "adlc.manifest/1", "sources": {}, "dropped": {}}
    found, skipped = 0, []
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not name.endswith(".md"):
            continue
        fm = pages.frontmatter(index.read(os.path.join(folder, name)))
        if fm.get("source_file") and fm.get("source_hash"):
            data["sources"][fm["source_file"]] = {"hash": str(fm["source_hash"]), "page": f"sources/{name}",
                                                  "ingested": str(fm.get("created") or vault.today().isoformat())}
            found += 1
        else:
            skipped.append(f"sources/{name}")
    save(v, data)
    lines = [f"manifest rebuilt from {found} source page(s)"]
    if skipped:
        lines.append(f"{len(skipped)} page(s) name no file and hash (a web page, or a page from before the manifest): " + ", ".join(skipped[:6]))
    return Out(0, {"recorded": found, "skipped": skipped}, lines)


def kind_of(ident):
    prefix = ident.split("-")[0]
    for kind, prefixes in KINDS:
        if prefix in prefixes:
            return kind
    return "other"


def inventory(path):
    """Every page of an older vault that has an id: {id: {kind, page, title, status}}."""
    wiki = os.path.join(path, "wiki")
    if not os.path.isdir(wiki):
        raise AdlcError(f"no wiki/ folder in {path}: give the root of the older vault")
    found, clashes = {}, []
    for folder, dirs, names in os.walk(wiki):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(names):
            if not name.endswith(".md") or name.startswith("_"):
                continue
            full = os.path.join(folder, name)
            text = index.read(full)
            fm = pages.frontmatter(text)
            ident = fm.get("id") if isinstance(fm.get("id"), str) and pages.ID.match(fm["id"]) else None
            if ident is None:
                m = LEADING_ID.match(name[:-3])
                ident = m.group(1) if m else None
            if ident is None:
                continue
            rel = os.path.relpath(full, path).replace(os.sep, "/")
            title = fm.get("title") or (pages.title(text) or name[:-3])
            title = title[len(ident):].strip(" :-") if title.startswith(ident) else title
            if ident in found:
                clashes.append(f"{ident} is on two pages: {found[ident]['page']} and {rel}")
                continue
            found[ident] = {"kind": kind_of(ident), "page": rel, "title": title, "status": fm.get("status")}
    return found, clashes


def cmd_vault(v, a):
    old = os.path.realpath(a.path)
    if old == v.root:
        raise AdlcError("that is this vault: give the older vault's folder")
    found, clashes = inventory(old)
    counts = {}
    for entry in found.values():
        counts[entry["kind"]] = counts.get(entry["kind"], 0) + 1
    data = {"vault": old, "counts": counts, "clashes": clashes}
    if a.missing:
        have = index.refresh(v)[0]["ids"]
        dropped = load(v)["dropped"]
        wanted = sorted((i for i, e in found.items() if e["kind"] == "requirement"), key=index._sort_key)
        missing = [i for i in wanted if i not in have and i not in dropped]
        lines = [f"missing {i}: {found[i]['title']} ({found[i]['page']})" for i in missing]
        lines.append(f"{len(wanted)} requirement id(s) in the older vault: {len(wanted) - len(missing) - len([i for i in wanted if i in dropped])} "
                     f"in this wiki, {len([i for i in wanted if i in dropped])} dropped by a person, {len(missing)} missing")
        if missing:
            lines.append("write each one as a section of a capability page, or drop it: adlc sources drop <id> --why \"...\" --by \"<name>\"")
        data.update(missing=missing, dropped=sorted(i for i in wanted if i in dropped), requirements=wanted)
        return Out(1 if missing else 0, data, lines)
    rows = [dict(found[i], id=i) for i in sorted(found, key=index._sort_key)]
    if a.kind:
        rows = [r for r in rows if r["kind"] == a.kind]
    lines = [f"{r['id']:<10} {r['kind']:<12} {r.get('status') or '-':<12} {r['title']}  ({r['page']})" for r in rows]
    lines += [f"clash: {c}" for c in clashes]
    lines.append(", ".join(f"{n} {k}" for k, n in sorted(counts.items())) + f" page(s) with an id in {old}")
    data["pages"] = rows
    return Out(0, data, lines)


def cmd_drop(v, a):
    if not pages.REQ_ID.match(a.id):
        raise AdlcError(f"{a.id} is not a requirement id")
    data = load(v)
    data["dropped"][a.id] = {"why": a.why, "by": a.by, "on": vault.today().isoformat()}
    save(v, data)
    return Out(0, {"id": a.id, "dropped": data["dropped"][a.id]}, [f"{a.id} dropped by {a.by}: {a.why}"])


def register(sub, common):
    p = sub.add_parser("sources", help="what was ingested from .raw/, and what an older vault holds")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("status", parents=[common], help="each file under .raw/: new, changed, ingested or gone")
    x.add_argument("--pending", action="store_true", help="exit 1 while a source is new or changed")
    x.set_defaults(run=cmd_status)
    x = s.add_parser("record", parents=[common], help="record a source as ingested into its source page")
    x.add_argument("file", help="the file under .raw/")
    x.add_argument("--page", required=True, help="the page under wiki/sources/ written from it")
    x.set_defaults(run=cmd_record)
    x = s.add_parser("rebuild", parents=[common], help="rebuild the manifest from the source pages' frontmatter")
    x.add_argument("--fresh", action="store_true", help="start from an empty manifest")
    x.set_defaults(run=cmd_rebuild)
    x = s.add_parser("vault", parents=[common], help="the pages with an id in an older vault given as a source")
    x.add_argument("path", help="the older vault's root folder")
    x.add_argument("--kind", choices=[k for k, _ in KINDS] + ["other"])
    x.add_argument("--missing", action="store_true", help="its requirement ids this wiki does not hold; exit 1 when there are any")
    x.set_defaults(run=cmd_vault)
    x = s.add_parser("drop", parents=[common], help="a person's word that an older vault's requirement is not carried over")
    x.add_argument("id")
    x.add_argument("--why", required=True)
    x.add_argument("--by", required=True, metavar="NAME")
    x.set_defaults(run=cmd_drop)
