"""`adlc ready --epic <id>`: the readiness verdict, read from the profile.

The rules of the first version. `no`: a required field is missing, a service the epic
touches has no path on disk, no layers, a layer without its gate command or a gate command
that was never run, or nobody owns the outcome. `yes-if`: only gaps that do not block. A run
does not start on `no`, and starts on `yes-if` only with a person's name in `accepted_by`.
"""
import datetime
import os
import re

from . import pages, profile, schema, vault
from .out import Out
from .vault import AdlcError

EPIC = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
OPERATOR = "the operator"
# Required before a first epic (decision D5): field, what is missing when it is absent.
REQUIRED = (
    ("phase", "the life cycle phase is not set"),
    ("autonomy", "the autonomy level is not set"),
    ("risk.tier", "no risk tier"),
    ("discovery.owner", "nobody is named as accountable for the outcome"),
    ("access.local", "what an agent may read and write locally is not set"),
    ("workspace.ports", "no port range for the workspace"),
    ("review.contract", "who decides at the contract gate is not set"),
    ("review.commit", "who decides at the commit gate is not set"),
    ("stop.conditions", "no conditions that halt a run"),
    ("stop.how", "no way to halt a run"),
    ("stop.tell", "nobody to tell when a run halts"),
)
# Asked for, not required: a gap here gives `yes-if`.
WANTED = (
    ("discovery.baseline", "no measured baseline"),
    ("discovery.target", "no target with a number and a date"),
    ("models", "no model named for the workers"),
)
LAYER_GATES = ("unit", "integration", "e2e", "image")  # a layer the service has needs its gate command


def _has(data, path):
    value = data
    for key in path.split("."):
        if not isinstance(value, dict) or key not in value:
            return False
        value = value[key]
    return value not in (None, "", [], {})


def gaps(data, root, services=None, today=None):
    """Every gap in the profile for an epic that touches `services` (default: all of them)."""
    today = today or vault.today()
    out = []

    def gap(field, why, blocks):
        out.append({"field": field, "why": why, "owner": OPERATOR, "blocks": blocks})

    for field, why in REQUIRED:
        if not _has(data, field):
            gap(field, why, True)
    all_services = data.get("services", {})
    if not all_services:
        gap("services", "no service is described", True)
    recheck = data.get("facts", {}).get("recheck_days", 90)
    for name in (services if services is not None else sorted(all_services)):
        base = f"services.{name}"
        svc = all_services.get(name)
        if svc is None:
            gap(base, "the epic touches a service the profile does not describe", True)
            continue
        if not os.path.isdir(os.path.join(root, svc["path"])):
            gap(f"{base}.path", f"no folder at {svc['path']}", True)
        layers = svc.get("layers")
        if not layers:
            gap(f"{base}.layers", "which test layers exist is not set", True)
        gates = svc.get("gates", {})
        if not gates:
            gap(f"{base}.gates", "no gate command", True)
        for layer in layers or []:
            if layer in LAYER_GATES and layer not in gates:
                gap(f"{base}.gates.{layer}", f"the service has a {layer} layer and no command for it", True)
        for gname, g in sorted(gates.items()):
            if not g.get("verified"):
                gap(f"{base}.gates.{gname}.verified", "the command was never run", True)
            else:
                age = (today - datetime.date.fromisoformat(g["verified"])).days
                if age > recheck:
                    gap(f"{base}.gates.{gname}.verified", f"last run {age} days ago, on {g['verified']}", False)
    for field, why in WANTED:
        if not _has(data, field):
            gap(field, why, False)
    for env in sorted(data.get("access", {})):
        if env != "local" and not _has(data, f"access.{env}.read"):
            gap(f"access.{env}.read", f"what an agent may read in {env} is not set", False)
    return out


def verdict_of(found):
    if any(g["blocks"] for g in found):
        return "no"
    return "yes-if" if found else "yes"


def epic_line(v, epic, line):
    """Write the verdict as the one readiness line of the epic page's Gates section, because the
    team needs it and `.adlc/local/` is not shared. Returns the page, or None when there is none."""
    page = os.path.join(v.wiki, "changes", epic, f"{epic}.md")
    if not os.path.isfile(page):
        return None
    with open(page, encoding="utf-8") as f:
        text = f.read()
    vault.write_text(page, pages.set_section_line(text, "Gates", "- Readiness ", "- " + line))
    return v.rel(page)


def last(v, epic):
    """The newest readiness record for an epic, or None."""
    names = sorted(n for n in os.listdir(v.readiness) if n.endswith(f"-{epic}.json")) if os.path.isdir(v.readiness) else []
    return (vault.read_json(os.path.join(v.readiness, names[-1])), names[-1]) if names else (None, None)


def cmd_ready(v, a):
    if not EPIC.match(a.epic):
        raise AdlcError(f"bad epic id: {a.epic!r}")
    if a.last:
        if a.accept or a.services:
            raise AdlcError("--last only reads the verdict on record")
        record, name = last(v, a.epic)
        if record is None:
            return Out(1, {"epic": a.epic, "found": False}, [f"no readiness verdict on record for {a.epic}"])
        starts = record["verdict"] == "yes" or (record["verdict"] == "yes-if" and record.get("accepted_by") is not None)
        lines = [record.get("line") or f"Readiness {record['date']}: {record['verdict']}"]
        lines += [f"  {'blocks' if g['blocks'] else 'open  '} {g['field']}: {g['why']}" for g in record["gaps"]]
        lines.append("on record, not computed now: the profile may have changed since")
        return Out(0, dict(record, found=True, starts=starts, file=v.rel(os.path.join(v.readiness, name))), lines)
    data = profile.load(v)
    services = [s for s in a.services.split(",") if s] if a.services else None
    today = vault.today()
    found = gaps(data, v.root, services, today)
    verdict = verdict_of(found)
    accepted = None
    if a.accept:
        if verdict == "no":
            lines_extra = ["not accepted: a `no` is not accepted, it is fixed"]
        else:
            accepted, lines_extra = a.accept, []
    else:
        lines_extra = []
    blocking = [g for g in found if g["blocks"]]
    line = f"Readiness {today.isoformat()}: {verdict}"
    if found:
        line += f", {len(found)} gap(s)" + (f", {len(blocking)} blocking" if blocking else "")
    if accepted:
        line += f", accepted by {accepted}"
    record = {
        "schema": "adlc.readiness/1", "epic": a.epic, "date": today.isoformat(), "verdict": verdict,
        "services": services if services is not None else sorted(data.get("services", {})),
        "gaps": found, "accepted_by": accepted, "accepted_on": today.isoformat() if accepted else None,
        "line": line,
    }
    errors = schema.check(record, "readiness")
    if errors:  # a bug here, not bad input: never write a file its own schema refuses
        raise RuntimeError(f"readiness record does not fit its schema: {errors}")
    path = os.path.join(v.readiness, f"{today.isoformat()}-{a.epic}.json")
    vault.write_json(path, record)
    on_page = epic_line(v, a.epic, line)
    lines = [line]
    for g in found:
        lines.append(f"  {'blocks' if g['blocks'] else 'open  '} {g['field']}: {g['why']} (owner: {g['owner']})")
    lines += lines_extra
    if verdict == "yes-if" and not accepted:
        lines.append(f"a run starts only after a person accepts the gaps: adlc ready --epic {a.epic} --accept \"<name>\"")
    lines.append(f"written to {v.rel(path)}" + (f" and to the Gates section of {on_page}" if on_page
                 else f"; no epic page wiki/changes/{a.epic}/{a.epic}.md to carry the line"))
    starts = verdict == "yes" or (verdict == "yes-if" and accepted is not None)
    return Out(0 if starts else 1, dict(record, file=v.rel(path), starts=starts, epic_page=on_page), lines)


def register(sub, common):
    p = sub.add_parser("ready", parents=[common], help="write the readiness verdict for an epic: yes, yes-if or no")
    p.add_argument("--epic", required=True)
    p.add_argument("--services", help="the services the epic touches, comma-separated (default: every service)")
    p.add_argument("--last", action="store_true", help="print the verdict on record; compute and write nothing")
    p.add_argument("--accept", metavar="NAME", help="the person who accepts a yes-if verdict's open gaps")
    p.set_defaults(run=cmd_ready)
