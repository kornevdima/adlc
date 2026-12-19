"""`adlc handback check`: is a worker's report complete, and is what it names really there.

A report ends with lines of the form `Field: value`. The check reads them and refuses a
report with a field missing, a record that does not exist, a gate with no exit code, or a
"done" beside a gate that did not exit 0. The stop hook runs it on a worker's last message,
so the worker fixes its report before the dispatcher sees it.
"""
import os
import re
import sys

from . import vault
from .out import Out
from .vault import AdlcError

# The fields each worker's report must carry.
FIELDS = {
    "builder": ("Status", "Changed", "Gates", "Left running"),
    "tester": ("Status", "Changed", "Gates", "Left running"),
    "reviewer": ("Status", "Verdict", "Records", "Left running"),
    "verifier": ("Status", "Verdict", "Records", "Left running"),
    "design-reviewer": ("Status", "Verdict", "Records"),
    "census": ("Status", "Records"),
    "deployer": ("Status", "Records", "Left running"),
    "method-worker": ("Status", "Records"),
}
VALUES = {
    "Status": ("done", "blocked", "failed"),
    "Verdict": ("approved", "changes-requested", "pass", "fail"),
}
FIELD = re.compile(r"^\s*(?:[-*]\s+)?\*{0,2}([A-Z][A-Za-z ]{1,30}?)\*{0,2}\s*:\*{0,2}\s*(.*?)\s*$")
GATE = re.compile(r"^(?P<name>.+?)\s*(?:=|:|\bexit(?:\s+code)?)\s*(?P<code>-?\d+)$", re.I)
NONE = ("none", "none.", "-", "n/a")


def worker_name(agent_type):
    """`adlc:reviewer` and `reviewer` are the same worker."""
    return (agent_type or "").rsplit(":", 1)[-1].strip()


def parse(text):
    """The report's fields: the last value given for each name."""
    fields = {}
    for line in text.splitlines():
        m = FIELD.match(line)
        if m:
            fields[m.group(1).strip().capitalize()] = m.group(2).strip().strip("`").strip()
    return fields


def items(value):
    """A field's value as a list: separated by commas or semicolons; `none` is empty."""
    if value.strip().lower() in NONE or not value.strip():
        return []
    return [x.strip().strip("`").strip() for x in re.split(r"[;,]", value) if x.strip()]


def check(v, worker, text):
    """What is wrong with a report, as a list of sentences; empty when it is complete."""
    worker = worker_name(worker)
    fields = parse(text)
    found = []
    wanted = FIELDS.get(worker, ("Status",))
    for name in wanted:
        if name.capitalize() not in fields:
            found.append(f"the report has no `{name}:` line")
    for name, allowed in VALUES.items():
        value = fields.get(name)
        if value is not None and value.lower() not in allowed:
            found.append(f"`{name}: {value}` is not one of: {', '.join(allowed)}")
    status = fields.get("Status", "").lower()
    if "Records" in fields:
        records = items(fields["Records"])
        if not records and "Records" in wanted and status == "done":
            found.append("`Records:` names no record, and the report says done")
        for record in records:
            full = os.path.realpath(os.path.join(v.root, record))
            if not full.startswith(v.root + os.sep):
                found.append(f"the record {record} is outside the vault")
            elif not os.path.isfile(full):
                found.append(f"the record {record} does not exist")
            elif os.path.getsize(full) == 0:
                found.append(f"the record {record} is empty")
    if "Gates" in fields:
        gates = items(fields["Gates"])
        changed = items(fields.get("Changed", ""))
        if not gates and changed and status == "done":
            found.append("`Changed:` names files and `Gates:` names no gate: run every gate that covers a changed file")
        for gate in gates:
            m = GATE.match(gate)
            if not m:
                found.append(f"the gate `{gate}` has no exit code: write `<gate> exit <code>`")
            elif int(m.group("code")) != 0 and status == "done":
                found.append(f"the gate {m.group('name').strip()} exited {m.group('code')}, and the report says done")
    if "Left running" in fields and not fields["Left running"]:
        found.append("`Left running:` is empty: write `none`, or what is still up and why")
    return found


def waiting_files(v, worker):
    """Files the open run's waiting step for this worker must leave, when exactly one step waits for it."""
    from . import run as runs  # late: the run engine is not needed to read a report
    worker = worker_name(worker)
    try:
        live = [r for r in runs.run_ids(v) if runs.read_state(v, r)["status"] not in runs.OVER + ("failed",)]
        if len(live) != 1:
            return None, []
        run = runs.Run(v, live[0])
        steps = []
        for step, fan, _ in runs.all_steps(run.workflow):
            if step.get("worker") != worker:
                continue
            for item in (run.state.get("fanout", {}).get(fan["id"], []) if fan else [None]):
                key = step["id"] if item is None else f"{step['id']}[{item}]"
                if run.steps.get(key, {}).get("status") == "running":
                    steps.append((key, run.produces(step, fan, item)))
        if len(steps) != 1:
            return None, []
        return steps[0]
    except (AdlcError, OSError, KeyError, ValueError):
        return None, []  # the report is still checked on its own


def full_check(v, worker, text):
    found = check(v, worker, text)
    key, files = waiting_files(v, worker)
    for path in files:
        if not os.path.isfile(os.path.join(v.root, path)):
            found.append(f"the step {key} must leave {path}, which does not exist")
    return found


def cmd_check(v, a):
    if a.file:
        try:
            with open(a.file, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError as e:
            raise AdlcError(f"cannot read {a.file}: {e.strerror}")
    else:
        text = sys.stdin.read()
    if not text.strip():
        raise AdlcError("no report to check: pass --file, or the report on standard input")
    found = full_check(v, a.worker, text)
    worker = worker_name(a.worker)
    lines = [f"  {f}" for f in found]
    lines.insert(0, f"the {worker} report is complete" if not found else f"the {worker} report is not complete: {len(found)} thing(s) to fix")
    return Out(1 if found else 0, {"worker": worker, "complete": not found, "findings": found,
                                   "fields": parse(text)}, lines)


def register(sub, common):
    p = sub.add_parser("handback", help="check a worker's report: its fields, the records it names, its gates' exit codes")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("check", parents=[common], help="exit 1 and say what is missing when a report is not complete")
    x.add_argument("--worker", required=True, help="the worker: " + ", ".join(sorted(FIELDS)))
    x.add_argument("--file", help="the report (default: standard input)")
    x.set_defaults(run=cmd_check)
