"""`adlc run start | next | record | exec | gate | status | resume | abort | list | workflow`.

A run follows a workflow file. Its folder, `.adlc/local/runs/<run-id>/`, holds the workflow
as it was when the run started, the resolved inputs, the state and an append-only log, so a
run can be read and resumed from its folder alone.

The engine is a state machine. It decides what a check can decide (a condition, a gate's
verdict from a command's exit code or a recorded value, whether a step's files exist) and
hands the rest to the dispatcher one step at a time.
"""
import copy
import datetime
import json
import os
import re
import subprocess

from . import expr, index, pages, profile, ready, schema, vault
from .out import Out
from .vault import AdlcError

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHIPPED = os.path.join(PLUGIN, "workflows")
ORDER = ("delivery", "manual", "discovery", "research")  # which wins when the profile fits two
OVER = ("completed", "aborted")                          # a run that cannot go on
DONE = ("completed", "skipped")
RESERVED = ("abort", "retry", "stop")
ACTIONS = {"skill": "load the skill and do the step", "worker": "dispatch the worker and wait for its report",
           "script": "adlc run exec", "gate-operator": "ask the operator, then adlc run gate",
           "gate-check": "adlc run exec"}
KEY = re.compile(r"^([a-z][a-z0-9-]*)(?:\[(.*)\])?$")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --- workflows -----------------------------------------------------------------------------

def shipped_ids():
    return sorted(n[:-5] for n in os.listdir(SHIPPED) if n.endswith(".json")) if os.path.isdir(SHIPPED) else []


def all_steps(workflow):
    """(step, the fan-out it is in or None, the list it is in) for every step."""
    out = []
    for step in workflow["steps"]:
        out.append((step, None, workflow["steps"]))
        if step["type"] == "fan-out":
            out += [(inner, step, step["steps"]) for inner in step["steps"]]
    return out


def problems(workflow):
    """What is wrong with a workflow beyond its schema."""
    found = [f"{p} {m}" for p, m in schema.check(workflow, "workflow")]
    if found:
        return found
    seen = set()
    for step, fan, siblings in all_steps(workflow):
        sid = step["id"]
        if sid in seen:
            found.append(f"step id {sid} is used twice")
        seen.add(sid)
        if sid in RESERVED:
            found.append(f"step id {sid} is a reserved word")
        if step["type"] == "fan-out" and fan is not None:
            found.append(f"{sid}: a fan-out inside a fan-out is not supported")
        for field in ("if", "operator_if", "verdict_from", "over"):
            if field in step:
                try:
                    expr.check(step[field])
                except expr.ExprError as e:
                    found.append(f"{sid}.{field}: {e}")
        if step["type"] == "gate":
            target = step.get("on_reject", "stop")
            before = [s["id"] for s in siblings[:siblings.index(step)]]
            if target == "retry" and not before:
                found.append(f"{sid}: on_reject is retry and no step comes before the gate")
            elif target not in RESERVED and target not in before:
                found.append(f"{sid}: on_reject names {target}, which is not an earlier step beside the gate")
            if "max_rounds" in step and target in ("abort", "stop"):
                found.append(f"{sid}: max_rounds needs an on_reject that returns to a step")
            if step["who"] == "check" and "check" not in step and "verdict_from" not in step:
                found.append(f"{sid}: a gate decided by a check needs `check` or `verdict_from`")
            if "check" in step and "verdict_from" in step:
                found.append(f"{sid}: a gate takes `check` or `verdict_from`, not both")
    return found


def _find(steps, sid):
    """(list, position) of a step by id, looking inside fan-outs too."""
    for i, step in enumerate(steps):
        if step["id"] == sid:
            return steps, i
        if step["type"] == "fan-out":
            for j, inner in enumerate(step["steps"]):
                if inner["id"] == sid:
                    return step["steps"], j
    raise AdlcError(f"the override names step {sid}, which the workflow does not have")


def apply_override(workflow, override):
    """The shipped workflow with a project's edits applied."""
    wf = copy.deepcopy(workflow)
    for change in override["changes"]:
        if change["op"] == "remove":
            steps, i = _find(wf["steps"], change["step"])
            del steps[i]
        elif change["op"] == "set":
            steps, i = _find(wf["steps"], change["step"])
            for key, value in change["fields"].items():
                if value is None:
                    steps[i].pop(key, None)
                else:
                    steps[i][key] = value
        else:
            if ("after" in change) == ("before" in change):
                raise AdlcError("an override's insert names one of `after` and `before`")
            steps, i = _find(wf["steps"], change.get("after") or change["before"])
            steps.insert(i + 1 if "after" in change else i, change["new"])
    return wf


def effective(v, wid):
    """(workflow, overridden): the shipped workflow with this project's edits, checked."""
    path = os.path.join(SHIPPED, f"{wid}.json")
    if not re.match(r"^[a-z][a-z0-9-]*$", wid) or not os.path.isfile(path):
        raise AdlcError(f"no workflow {wid!r}; shipped: {', '.join(shipped_ids())}")
    workflow = vault.read_json(path)
    local = os.path.join(v.workflows, f"{wid}.json")
    overridden = os.path.isfile(local)
    if overridden:
        override = vault.read_json(local)
        errors = schema.check(override, "workflow-override")
        if errors:
            raise AdlcError(f"{v.rel(local)} does not validate: " + "; ".join(f"{p} {m}" for p, m in errors))
        if override["id"] != wid:
            raise AdlcError(f"{v.rel(local)} is for workflow {override['id']}")
        if override["base"] != workflow["version"]:
            raise AdlcError(f"{v.rel(local)} was written for {wid} {override['base']} and the plugin ships "
                            f"{workflow['version']}: read the edits against the new workflow, then set `base`")
        workflow = apply_override(workflow, override)
    found = problems(workflow)
    if found:
        where = v.rel(local) if overridden else f"workflows/{wid}.json"
        raise AdlcError(f"workflow {wid} ({where}) is not usable: " + "; ".join(found))
    return workflow, overridden


def choose(v, data):
    """The workflow the profile's phase and autonomy select."""
    fits = []
    for wid in shipped_ids():
        applies = vault.read_json(os.path.join(SHIPPED, f"{wid}.json")).get("applies")
        if applies and data.get("phase") in applies.get("phase", []) and data.get("autonomy") in applies.get("autonomy", []):
            fits.append(wid)
    if not fits:
        raise AdlcError(f"no workflow applies to phase {data.get('phase')!r} and autonomy {data.get('autonomy')!r}: "
                        "set them in the profile, or name one with --workflow")
    return sorted(fits, key=lambda w: ORDER.index(w) if w in ORDER else len(ORDER))[0]


# --- a run ---------------------------------------------------------------------------------

def runs_dir(v):
    return os.path.join(v.local, "runs")


def run_ids(v):
    folder = runs_dir(v)
    return sorted(n for n in os.listdir(folder) if os.path.isfile(os.path.join(folder, n, "state.json"))) \
        if os.path.isdir(folder) else []


def read_state(v, rid):
    return vault.read_json(os.path.join(runs_dir(v), rid, "state.json"))


def pick(v, rid):
    """The run named, or the one run that is not over."""
    if rid:
        if rid not in run_ids(v):
            raise AdlcError(f"no run {rid}")
        return rid
    live = [r for r in run_ids(v) if read_state(v, r)["status"] not in OVER]
    if len(live) == 1:
        return live[0]
    raise AdlcError("no run is open: adlc run start" if not live
                    else "more than one run is open, name one: " + ", ".join(live))


class Run:
    def __init__(self, v, rid):
        self.v, self.id = v, rid
        self.folder = os.path.join(runs_dir(v), rid)
        self.state = vault.read_json(os.path.join(self.folder, "state.json"))
        self.workflow = vault.read_json(os.path.join(self.folder, "workflow.json"))
        self.inputs = vault.read_json(os.path.join(self.folder, "inputs.json"))
        self.steps = self.state["steps"]
        self.events = []
        self._profile = self._story = None

    # the project, read only when a step needs deciding
    @property
    def profile(self):
        if self._profile is None:
            self._profile = profile.load(self.v)
        return self._profile

    @property
    def story(self):
        """The story's frontmatter, with its id, epic and change folder."""
        if self._story is None:
            self._story = {}
            sid = self.inputs.get("story")
            if sid:
                hits = [(e, f) for e, s, f, archived in index.story_pages(self.v) if s == sid and not archived]
                if not hits:
                    raise AdlcError(f"no open story folder for {sid} under wiki/changes/")
                epic, folder = hits[0]
                page = os.path.join(self.v.wiki, folder, f"{sid}.md")
                fm = pages.frontmatter(index.read(page)) if os.path.isfile(page) else {}
                self._story = dict(fm, id=sid, epic=fm.get("epic") or epic, folder=folder)
        return self._story

    def log(self, event, **fields):
        self.events.append(dict({"at": now(), "event": event}, **fields))

    def save(self):
        self.state["updated"] = now()
        errors = schema.check(self.state, "run")
        if errors:
            raise RuntimeError(f"run state does not fit its schema: {errors}")
        vault.write_json(os.path.join(self.folder, "state.json"), self.state)
        if self.events:
            with open(os.path.join(self.folder, "log.jsonl"), "a", encoding="utf-8") as f:
                for e in self.events:
                    f.write(json.dumps(e, ensure_ascii=False, separators=(",", ":")) + "\n")
            self.events = []

    # --- what a condition or a template can see

    def _view(self, entry):
        return dict(entry.get("out", {}), **{k: entry[k] for k in ("status", "verdict", "exit_code") if k in entry})

    def context(self, fan=None, item=None):
        steps = {}
        for step in self.workflow["steps"]:
            if step["id"] in self.steps:
                steps[step["id"]] = self._view(self.steps[step["id"]])
            if step["type"] != "fan-out":
                continue
            for inner in step["steps"]:
                if fan is step:  # inside the lane: this item's own steps
                    entry = self.steps.get(f"{inner['id']}[{item}]")
                    if entry:
                        steps[inner["id"]] = self._view(entry)
                else:            # outside: one value per item, as a list
                    views = [self._view(self.steps[k]) for k in (f"{inner['id']}[{i}]" for i in self.state.get("fanout", {}).get(step["id"], []))
                             if k in self.steps]
                    steps[inner["id"]] = {f: [x.get(f) for x in views] for f in {f for x in views for f in x}}
        ctx = {"profile": self.profile, "story": self.story, "inputs": self.inputs, "steps": steps,
               "run": {"id": self.id, "folder": self.v.rel(self.folder)}}
        if fan is not None:
            name = fan.get("as", "item")
            bound = {"name": item}
            if name == "service":
                svc = self.profile.get("services", {}).get(item)
                if svc is None:
                    raise AdlcError(f"the story touches service {item}, which the profile does not describe")
                bound.update(svc)
            ctx[name] = bound
        return ctx

    def produces(self, step, fan, item):
        """Vault-relative paths of the files a step must leave behind."""
        ctx = self.context(fan, item)
        out = []
        for name in step.get("produces", []):
            name = expr.fill(name, ctx)
            if "/" in name:
                out.append(os.path.join("wiki", name))
            elif not self.story:
                out.append(os.path.join("wiki", name))
            elif fan is not None and fan.get("as") == "service":  # the service's own code wiki
                out.append(os.path.join(ctx["service"]["path"], "wiki", self.story["folder"], name))
            else:
                out.append(os.path.join("wiki", self.story["folder"], name))
        return out

    # --- the walk

    def _fail(self, key, why):
        entry = self.steps.setdefault(key, {})
        entry.update(status="failed", why=why, ended=now())
        self.state.update(status="failed", at=key, why=why)
        self.log("failed", key=key, why=why)

    def _reset(self, siblings, first, last, item):
        """Forget the steps from `first` to `last`, so a fix round runs them again."""
        for step in siblings[first:last + 1]:
            self.steps.pop(step["id"] if item is None else f"{step['id']}[{item}]", None)
            if step["type"] == "fan-out":  # its lanes run again too, over a list read afresh
                for lane in self.state.get("fanout", {}).pop(step["id"], []):
                    for inner in step["steps"]:
                        self.steps.pop(f"{inner['id']}[{lane}]", None)

    def verdict(self, step, key, siblings, item, option, by, note=None):
        """Record a gate's verdict and do what a rejection does."""
        entry = self.steps[key]
        rounds = self.state.setdefault("rounds", {})
        this_round = rounds.get(key, 1)
        entry.update(verdict=option, by=by, on=vault.today().isoformat(), ended=now(), round=this_round)
        if note:
            entry["note"] = note
        self.log("verdict", key=key, verdict=option, by=by, round=this_round, **({"note": note} if note else {}))
        if option == step["options"][0]:
            entry["status"] = "completed"
            return
        target = step.get("on_reject", "stop")
        if target == "abort":
            entry["status"] = "failed"
            self.state.update(status="aborted", at=key, why=f"{key}: {option}")
            self.log("aborted", key=key)
        elif target == "stop":
            self._fail(key, f"{option}" + (f": {note}" if note else ""))
        else:
            limit = step.get("max_rounds")
            allowed = limit + self.state.get("granted", {}).get(key, 0) if limit else None
            if allowed is not None and this_round >= allowed:
                self._fail(key, f"{option} in round {this_round} of {allowed}: stopped for the operator")
                return
            gate_at = siblings.index(step)
            first = gate_at - 1 if target == "retry" else [s["id"] for s in siblings].index(target)
            self._reset(siblings, first, gate_at, item)
            rounds[key] = this_round + 1
            back = siblings[first]["id"] + (f"[{item}]" if item is not None else "")
            self.log("returned", key=key, to=back, round=this_round + 1)

    def _one(self, step, fan, item, siblings):
        """Decide one step. None: it is behind us. A list: what waits there. "again": the state moved."""
        key = step["id"] if item is None else f"{step['id']}[{item}]"
        entry = self.steps.get(key)
        if entry and entry["status"] in DONE:
            return None
        ctx = self.context(fan, item)
        if entry is None:
            if "if" in step and not expr.evaluate(step["if"], ctx):
                self.steps[key] = {"status": "skipped", "why": step["if"]}
                self.log("skipped", key=key, why=step["if"])
                return None
            entry = self.steps[key] = {"status": "running", "started": now()}
            if key in self.state.get("rounds", {}):
                entry["round"] = self.state["rounds"][key]
            self.log("reached", key=key)
        if step["type"] != "gate":
            return [(step, fan, item, key)]
        if "who" not in entry:
            who = expr.fill(step["who"], ctx)
            if "operator_if" in step and expr.evaluate(step["operator_if"], ctx):
                who = "operator"
            if who not in ("operator", "check"):
                raise AdlcError(f"gate {key}: {step['who']} is {who!r}, not operator or check")
            entry.update(who=who, options=step["options"])
        if entry["who"] == "operator":
            entry["status"] = "paused"
            return [(step, fan, item, key)]
        if "verdict_from" in step:
            value = expr.evaluate(step["verdict_from"], ctx)
            if value not in step["options"]:
                self._fail(key, f"{step['verdict_from']} is {value!r}, not one of: {', '.join(step['options'])}")
            else:
                self.verdict(step, key, siblings, item, value, "check")
            return "again"
        if "check" in step:
            return [(step, fan, item, key)]
        self.verdict(step, key, siblings, item, step["options"][0], "check",
                     "no check of its own: the gates before it stand")
        return "again"

    def _pass(self):
        for step in self.workflow["steps"]:
            if step["type"] != "fan-out":
                found = self._one(step, None, None, self.workflow["steps"])
                if found:
                    return found
                continue
            key = step["id"]
            entry = self.steps.get(key)
            if entry and entry["status"] in DONE:
                continue
            if entry is None:
                ctx = self.context()
                if "if" in step and not expr.evaluate(step["if"], ctx):
                    self.steps[key] = {"status": "skipped", "why": step["if"]}
                    self.log("skipped", key=key, why=step["if"])
                    continue
                items = expr.evaluate(step["over"], ctx)
                items = list(items) if isinstance(items, (list, dict)) else None
                if items is None or not all(isinstance(i, str) and i and "]" not in i for i in items):
                    raise AdlcError(f"fan-out {key}: {step['over']} is not a list of names")
                if not items:
                    self.steps[key] = {"status": "skipped", "why": f"{step['over']} is empty"}
                    self.log("skipped", key=key, why=f"{step['over']} is empty")
                    continue
                self.state.setdefault("fanout", {})[key] = items
                self.steps[key] = {"status": "running", "started": now()}
                self.log("reached", key=key, items=items)
            waiting = []
            for item in self.state["fanout"][key]:
                for inner in step["steps"]:
                    found = self._one(inner, step, item, step["steps"])
                    if found == "again":
                        return "again"
                    if found:
                        waiting += found
                        break
            if waiting:
                return waiting
            self.steps[key].update(status="completed", ended=now())
        return []

    def walk(self):
        """Move past everything a check decides. Returns what waits: [(step, fan, item, key)]."""
        if self.state["status"] in OVER + ("failed",):
            return []
        while True:
            found = self._pass()
            if self.state["status"] in ("failed", "aborted"):
                return []
            if found != "again":
                break
        if not found:
            self.state.update(status="completed", at=None)
            self.state.pop("why", None)
            self.log("completed")
            return []
        paused = all(self.steps[key]["status"] == "paused" for _, _, _, key in found)
        self.state.update(status="paused" if paused else "running", at=found[0][3])
        self.state.pop("why", None)
        return found

    # --- what the dispatcher is told

    def describe(self, step, fan, item, key):
        ctx = self.context(fan, item)
        entry = self.steps[key]
        d = {"key": key, "id": step["id"], "type": step["type"]}
        if item is not None:
            d["item"] = item
        if "description" in step:
            d["description"] = step["description"]
        if entry.get("round", 1) > 1:
            d["round"] = entry["round"]
        if step["type"] == "skill":
            d.update(skill=step["skill"], fork=bool(step.get("fork")), action=ACTIONS["skill"])
        elif step["type"] == "worker":
            d.update(worker=step["worker"], action=ACTIONS["worker"])
            if step.get("packet"):
                d["packet"] = step["packet"]
            model = self.profile.get("models", {})
            if model.get(step["worker"]) or model.get("default"):
                d["model"] = model.get(step["worker"]) or model["default"]
        elif step["type"] == "script":
            d.update(run=expr.fill(step["run"], ctx), action=ACTIONS["script"])
        elif entry["who"] == "operator":
            d.update(who="operator", options=step["options"], action=ACTIONS["gate-operator"])
        else:
            d.update(who="check", options=step["options"], check=expr.fill(step["check"], ctx), action=ACTIONS["gate-check"])
        if step.get("produces"):
            d["produces"] = self.produces(step, fan, item)
        return d

    def locate(self, key, waiting):
        """The waiting step a key names. `id[2]` is the second item of the fan-out."""
        m = KEY.match(key)
        if m and m.group(2) and m.group(2).isdigit():
            for step, fan, item, k in waiting:
                items = self.state.get("fanout", {}).get(fan["id"], []) if fan else []
                if step["id"] == m.group(1) and item is not None and items.index(item) + 1 == int(m.group(2)) \
                        and f"{step['id']}[{m.group(2)}]" not in [w[3] for w in waiting]:
                    return step, fan, item, k
        for found in waiting:
            if found[3] == key:
                return found
        there = ", ".join(w[3] for w in waiting) or "nothing"
        raise AdlcError(f"{key} is not what the run waits for; it waits for: {there}")


def report(run, waiting, lines=None, code=0, extra=None):
    """The answer of every command that moves a run: where it is and what to do next."""
    state = run.state
    ready = [run.describe(*w) for w in waiting]
    lines = list(lines or [])
    head = f"run {run.id} ({state['workflow']}): {state['status']}"
    if state["status"] == "completed":
        lines.append(head)
    elif state["status"] in ("failed", "aborted"):
        lines.append(f"{head} at {state.get('at')}: {state.get('why', '')}")
        if state["status"] == "failed":
            lines.append("fix the cause, then: adlc run resume")
    else:
        lines.append(head)
        for d in ready:
            what = d.get("skill") or d.get("worker") or d.get("run") or d.get("check") or "/".join(d["options"])
            lines.append(f"  {d['key']} ({d['type']}{', round ' + str(d['round']) if d.get('round') else ''}): {what}")
            lines.append(f"    -> {d['action']}" + (f" {d['key']}" if d["action"].startswith("adlc run exec") else "")
                         + (f" {d['key']} <{'|'.join(d['options'])}> --by \"<name>\"" if d.get("who") == "operator" else ""))
            if d.get("produces"):
                lines.append("    must leave: " + ", ".join(d["produces"]))
    data = {"run": run.id, "workflow": state["workflow"], "status": state["status"], "at": state.get("at"),
            "why": state.get("why"), "ready": ready}
    data.update(extra or {})
    return Out(code, data, lines)


def _tail(text, n=15):
    return [line for line in text.strip().splitlines() if line.strip()][-n:]


def _execute(run, command, timeout):
    try:
        env = dict(os.environ, ADLC_RUN=run.id,  # a workflow's commands call `adlc`: make sure it is this one
                   PATH=os.path.join(PLUGIN, "bin") + os.pathsep + os.environ.get("PATH", ""))
        r = subprocess.run(command, shell=True, cwd=run.v.root, capture_output=True, text=True, errors="replace",
                           timeout=timeout, env=env)
        return r.returncode, _tail(r.stdout + "\n" + r.stderr)
    except subprocess.TimeoutExpired:
        return None, [f"no exit after {timeout} s"]


# --- commands ------------------------------------------------------------------------------

def _readiness(v, data, workflow, inputs, story_services):
    """(may start, note) from the readiness verdict, as the workflow asks."""
    mode = workflow.get("readiness", "require" if "epic" in workflow.get("inputs", {}) else "none")
    epic = inputs.get("epic")
    if mode == "none" or not epic:
        return True, "not asked for"
    found = ready.gaps(data, v.root, story_services)
    verdict = ready.verdict_of(found)
    note = verdict
    if verdict == "yes-if":
        accepted = None
        for name in sorted(os.listdir(v.readiness), reverse=True) if os.path.isdir(v.readiness) else []:
            if name.endswith(f"-{epic}.json"):
                record = vault.read_json(os.path.join(v.readiness, name))
                if record.get("verdict") == "yes-if" and record.get("accepted_by"):
                    accepted = record["accepted_by"]
                break
        if accepted:
            return True, f"yes-if, accepted by {accepted}"
        note = "yes-if, not accepted"
    elif verdict == "yes":
        return True, "yes"
    return mode == "warn", note


def cmd_start(v, a):
    data = profile.load(v)
    wid = a.workflow or choose(v, data)
    workflow, overridden = effective(v, wid)
    inputs = {}
    for pair in a.input or []:
        key, sep, value = pair.partition("=")
        if not sep:
            raise AdlcError(f"--input takes key=value, not {pair!r}")
        try:
            inputs[key] = json.loads(value)
        except json.JSONDecodeError:
            inputs[key] = value
    for name in ("epic", "story"):
        if getattr(a, name):
            inputs[name] = getattr(a, name)
    spec = workflow.get("inputs", {})
    for name, rule in spec.items():
        if rule.get("required") and name not in inputs:
            raise AdlcError(f"workflow {wid} needs --{name}" if name in ("epic", "story") else f"workflow {wid} needs --input {name}=...")
        kind = {"string": str, "integer": int, "boolean": bool}[rule["type"]]
        if name in inputs and (not isinstance(inputs[name], kind) or (kind is int and isinstance(inputs[name], bool))):
            if kind is str:
                inputs[name] = str(inputs[name])
            else:
                raise AdlcError(f"input {name} must be {rule['type']}")
    unknown = sorted(set(inputs) - set(spec))
    if unknown:
        raise AdlcError(f"workflow {wid} takes no input {', '.join(unknown)}")
    services = None
    if inputs.get("story"):
        hits = [(e, f) for e, s, f, archived in index.story_pages(v) if s == inputs["story"] and not archived]
        if not hits:
            raise AdlcError(f"no open story folder for {inputs['story']} under wiki/changes/")
        if inputs.get("epic") and hits[0][0] != inputs["epic"]:
            raise AdlcError(f"{inputs['story']} is in {hits[0][0]}, not {inputs['epic']}")
        page = os.path.join(v.wiki, hits[0][1], f"{inputs['story']}.md")
        fm = pages.frontmatter(index.read(page)) if os.path.isfile(page) else {}
        services = fm.get("services") if isinstance(fm.get("services"), list) else None
        for rid in run_ids(v):
            other = read_state(v, rid)
            if other["status"] not in OVER and vault.read_json(os.path.join(runs_dir(v), rid, "inputs.json")).get("story") == inputs["story"]:
                raise AdlcError(f"{inputs['story']} already has an open run, {rid}: adlc run resume {rid}")
    starts, note = _readiness(v, data, workflow, inputs, services)
    if not starts:
        return Out(1, {"started": False, "workflow": wid, "readiness": note},
                   [f"not started: the readiness verdict for {inputs.get('epic')} is {note}",
                    f"see the gaps with: adlc ready --epic {inputs.get('epic')}"])
    subject = inputs.get("story") or inputs.get("epic") or wid
    prefix = f"{vault.today().isoformat()}-{subject}-"
    number = max([int(r[len(prefix):]) for r in run_ids(v) if r.startswith(prefix) and r[len(prefix):].isdigit()] or [0]) + 1
    rid = f"{prefix}{number}"
    folder = os.path.join(runs_dir(v), rid)
    state = {"schema": "adlc.run/1", "run": rid, "workflow": f"{wid}@{workflow['version']}", "status": "created",
             "at": None, "started": now(), "updated": now(), "chosen_by": "operator" if a.workflow else "profile",
             "overridden": overridden, "readiness": note, "steps": {}}
    vault.write_json(os.path.join(folder, "workflow.json"), workflow)
    vault.write_json(os.path.join(folder, "inputs.json"), inputs)
    vault.write_json(os.path.join(folder, "state.json"), state)
    run = Run(v, rid)
    run.log("started", workflow=state["workflow"], inputs=inputs, chosen_by=state["chosen_by"], overridden=overridden,
            readiness=note)
    waiting = run.walk()
    run.save()
    lines = [f"started {rid}: workflow {wid} {workflow['version']}"
             + (", named by the operator" if a.workflow else ", chosen from the profile")
             + (", with this project's edits" if overridden else "") + f"; readiness {note}"]
    if note not in ("yes", "not asked for") and not note.startswith("yes-if, accepted"):
        lines.append(f"warning: the readiness verdict is {note}; this workflow starts anyway")
    return report(run, waiting, lines, extra={"started": True, "readiness": note})


def cmd_next(v, a):
    run = Run(v, pick(v, a.run_id))
    waiting = run.walk()
    run.save()
    return report(run, waiting, code=1 if run.state["status"] == "failed" else 0)


def cmd_record(v, a):
    run = Run(v, pick(v, a.run_id))
    waiting = run.walk()
    step, fan, item, key = run.locate(a.key, waiting)
    if step["type"] == "gate":
        raise AdlcError(f"{key} is a gate: adlc run gate, or adlc run exec for a gate decided by a check")
    if step["type"] == "script":
        raise AdlcError(f"{key} is a script: adlc run exec {key} runs it and records the exit code")
    entry = run.steps[key]
    out = dict(entry.get("out", {}))
    for pair in a.set or []:
        name, sep, value = pair.partition("=")
        if not sep or not re.match(r"^[a-z][a-z0-9_]*$", name):
            raise AdlcError(f"--set takes name=value, not {pair!r}")
        try:
            out[name] = json.loads(value)
        except json.JSONDecodeError:
            out[name] = value
    if a.status == "failed":
        if out:
            entry["out"] = out
        run._fail(key, a.why or "the step failed")
        run.save()
        return report(run, [], code=1)
    expected = run.produces(step, fan, item)
    missing = [p for p in expected if not os.path.isfile(os.path.join(v.root, p))]
    if missing:
        run.log("refused", key=key, missing=missing)
        run.save()
        return Out(1, {"run": run.id, "recorded": False, "key": key, "missing": missing},
                   [f"{key} is not complete: it must leave " + ", ".join(missing)])
    if out:
        entry["out"] = out
    entry.update(status="completed", ended=now())
    if expected:
        entry["produced"] = expected
    run.log("completed", key=key, **({"out": out} if out else {}))
    waiting = run.walk()
    run.save()
    return report(run, waiting, [f"recorded {key}: completed"], extra={"recorded": True})


def cmd_exec(v, a):
    run = Run(v, pick(v, a.run_id))
    waiting = run.walk()
    step, fan, item, key = run.locate(a.key, waiting)
    entry = run.steps[key]
    ctx = run.context(fan, item)
    if step["type"] == "script":
        command = expr.fill(step["run"], ctx)
    elif step["type"] == "gate" and entry.get("who") == "check" and "check" in step:
        command = expr.fill(step["check"], ctx)
    else:
        raise AdlcError(f"{key} has no command to run: it is " + ("the operator's gate" if step["type"] == "gate" else f"a {step['type']} step"))
    run.log("exec", key=key, command=command)
    run.save()  # the log says the command started even if this process dies with it
    code, tail = _execute(run, command, a.timeout)
    entry["exit_code"] = code
    lines = [f"{key}: `{command}` " + (f"exit {code}" if code is not None else tail[0])]
    if code != 0:
        entry["output_tail"] = tail
        lines += [f"    {t}" for t in tail]
    if step["type"] == "script":
        missing = [p for p in run.produces(step, fan, item) if not os.path.isfile(os.path.join(v.root, p))] if code == 0 else []
        if code == 0 and not missing:
            entry.update(status="completed", ended=now())
            run.log("completed", key=key, exit_code=0)
        else:
            run._fail(key, f"`{command}` " + (f"left no {', '.join(missing)}" if missing else f"exit code {code}" if code is not None else tail[0]))
    else:
        siblings = fan["steps"] if fan else run.workflow["steps"]
        run.verdict(step, key, siblings, item, step["options"][0 if code == 0 else 1], "check",
                    None if code == 0 else (f"exit code {code}" if code is not None else tail[0]))
    waiting = run.walk()
    run.save()
    return report(run, waiting, lines, code=1 if run.state["status"] in ("failed", "aborted") else 0,
                  extra={"exit_code": code})


def _epic_line(run, step, key, option, by):
    """A person's verdict belongs on the epic page: the team needs it and the run folder is local."""
    epic = run.inputs.get("epic")
    page = os.path.join(run.v.wiki, "changes", epic, f"{epic}.md") if epic else None
    if not page or not os.path.isfile(page):
        return None
    subject = f" [[{run.inputs['story']}]]" if run.inputs.get("story") else ""
    prefix = f"- Gate {key}{subject}:"
    line = f"{prefix} {option} by {by} on {vault.today().isoformat()}"
    vault.write_text(page, pages.set_section_line(index.read(page), "Gates", prefix, line))
    return run.v.rel(page)


def cmd_gate(v, a):
    run = Run(v, pick(v, a.run_id))
    waiting = run.walk()
    step, fan, item, key = run.locate(a.key, waiting)
    entry = run.steps[key]
    if step["type"] != "gate":
        raise AdlcError(f"{key} is not a gate")
    if entry["who"] != "operator":
        raise AdlcError(f"{key} is decided by its check, not by a person: adlc run exec {key}")
    if a.option not in step["options"]:
        raise AdlcError(f"{key} takes one of: {', '.join(step['options'])}")
    siblings = fan["steps"] if fan else run.workflow["steps"]
    run.verdict(step, key, siblings, item, a.option, a.by, a.note)
    page = _epic_line(run, step, key, a.option, a.by)
    waiting = run.walk()
    run.save()
    lines = [f"{key}: {a.option} by {a.by}" + (f", written on {page}" if page else "")]
    return report(run, waiting, lines, code=1 if run.state["status"] == "failed" else 0, extra={"epic_page": page})


def cmd_resume(v, a):
    run = Run(v, pick(v, a.run_id))
    state = run.state
    if state["status"] in OVER:
        raise AdlcError(f"run {run.id} is {state['status']}: start a new one")
    lines = []
    if state["status"] == "failed":
        for step, fan, siblings in all_steps(run.workflow):
            items = run.state.get("fanout", {}).get(fan["id"], []) if fan else [None]
            for item in items:
                key = step["id"] if item is None else f"{step['id']}[{item}]"
                entry = run.steps.get(key)
                if not entry or entry["status"] != "failed":
                    continue
                target = step.get("on_reject", "stop") if step["type"] == "gate" else None
                rejected = step["type"] == "gate" and entry.get("verdict") not in (None, step["options"][0])
                if rejected and target not in ("stop", "abort"):
                    if not a.by:
                        raise AdlcError(f"{key} stopped after its last round: one more round is the operator's call, "
                                        f"adlc run resume --by \"<name>\"")
                    run.state.setdefault("granted", {})[key] = run.state.get("granted", {}).get(key, 0) + 1
                    gate_at = siblings.index(step)
                    first = gate_at - 1 if target == "retry" else [s["id"] for s in siblings].index(target)
                    run._reset(siblings, first, gate_at, item)
                    run.state["rounds"][key] = entry.get("round", 1) + 1
                    run.log("round-granted", key=key, by=a.by, round=run.state["rounds"][key])
                    lines.append(f"{key}: one more round, granted by {a.by}")
                else:
                    del run.steps[key]
                    run.log("retry", key=key)
                    lines.append(f"{key}: will run again")
        state["status"] = "running"
        state.pop("why", None)
    run.log("resumed")
    waiting = run.walk()
    run.save()
    return report(run, waiting, lines, code=1 if run.state["status"] == "failed" else 0)


def cmd_abort(v, a):
    run = Run(v, pick(v, a.run_id))
    if run.state["status"] in OVER:
        raise AdlcError(f"run {run.id} is already {run.state['status']}")
    run.state.update(status="aborted", why=f"aborted by {a.by}" + (f": {a.why}" if a.why else ""))
    run.log("aborted", by=a.by, **({"why": a.why} if a.why else {}))
    run.save()
    return report(run, [])


def cmd_status(v, a):
    """Reads the run's folder and nothing else: not the profile, not the wiki."""
    rid = pick(v, a.run_id)
    folder = os.path.join(runs_dir(v), rid)
    state = vault.read_json(os.path.join(folder, "state.json"))
    workflow = vault.read_json(os.path.join(folder, "workflow.json"))
    inputs = vault.read_json(os.path.join(folder, "inputs.json"))
    rows = []
    for step, fan, _ in all_steps(workflow):
        items = state.get("fanout", {}).get(fan["id"], [None] if fan["id"] not in state["steps"] else []) if fan else [None]
        for item in items:
            key = step["id"] if item is None else f"{step['id']}[{item}]"
            entry = state["steps"].get(key, {})
            rows.append({"key": key, "type": step["type"], "status": entry.get("status", "pending"),
                         **{k: entry[k] for k in ("why", "verdict", "by", "on", "round", "exit_code") if k in entry}})
    marks = {"completed": "done", "skipped": "skip", "running": "now ", "paused": "wait", "failed": "FAIL", "pending": "    "}
    lines = [f"run {rid}: {state['workflow']}, {state['status']}" + (f" at {state['at']}" if state.get("at") else "")
             + (f" ({state['why']})" if state.get("why") else ""),
             "inputs: " + (", ".join(f"{k} {x}" for k, x in inputs.items()) or "none")]
    for r in rows:
        tail = ""
        if r.get("verdict"):
            tail = f": {r['verdict']} by {r.get('by', '?')}" + (f" on {r['on']}" if r.get("on") else "")
        elif r.get("why"):
            tail = f": {r['why']}"
        lines.append(f"  {marks[r['status']]} {r['key']}" + (f" (round {r['round']})" if r.get("round", 1) > 1 else "") + tail)
    return Out(0, {"run": rid, "workflow": state["workflow"], "status": state["status"], "at": state.get("at"),
                   "why": state.get("why"), "inputs": inputs, "steps": rows}, lines)


def cmd_list(v, a):
    rows = []
    for rid in run_ids(v):
        state = read_state(v, rid)
        rows.append({"run": rid, "workflow": state["workflow"], "status": state["status"], "at": state.get("at")})
    lines = [f"{r['run']}: {r['workflow']}, {r['status']}" + (f" at {r['at']}" if r["at"] else "") for r in rows]
    lines.append(f"{len(rows)} run(s), {sum(1 for r in rows if r['status'] not in OVER)} open")
    return Out(0, {"runs": rows}, lines)


def cmd_workflow(v, a):
    if not a.id:
        rows = []
        for wid in shipped_ids():
            wf, overridden = effective(v, wid)
            rows.append({"id": wid, "version": wf["version"], "description": wf.get("description", ""), "overridden": overridden,
                         "applies": wf.get("applies")})
        lines = [f"{r['id']} {r['version']}{' (edited in this project)' if r['overridden'] else ''}: {r['description']}" for r in rows]
        return Out(0, {"workflows": rows}, lines)
    wf, overridden = effective(v, a.id)
    lines = [f"{wf['id']} {wf['version']}{' with this project edits' if overridden else ''}: {wf.get('description', '')}"]
    for step, fan, _ in all_steps(wf):
        what = step.get("skill") or step.get("worker") or step.get("run") or step.get("check") or step.get("who") or step.get("over")
        lines.append(f"  {'  ' if fan else ''}{step['id']} ({step['type']}): {what}" + (f"   if {step['if']}" if "if" in step else ""))
    return Out(0, {"workflow": wf, "overridden": overridden}, lines)


def register(sub, common):
    p = sub.add_parser("run", help="drive a run from a workflow: start, next, record, exec, gate, status, resume")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("start", parents=[common], help="start a run of the workflow the profile selects")
    x.add_argument("--epic")
    x.add_argument("--story")
    x.add_argument("--workflow", help="name the workflow in place of the profile's choice")
    x.add_argument("--input", action="append", metavar="KEY=VALUE", help="another input of the workflow (repeatable)")
    x.set_defaults(run=cmd_start)
    x = s.add_parser("next", parents=[common], help="what the run waits for now")
    x.set_defaults(run=cmd_next)
    x = s.add_parser("record", parents=[common], help="record a skill or worker step's result")
    x.add_argument("key", help="the step, as `next` names it")
    x.add_argument("--status", choices=["completed", "failed"], default="completed")
    x.add_argument("--set", action="append", metavar="NAME=VALUE", help="a value later steps can read (repeatable)")
    x.add_argument("--why", help="with --status failed: what went wrong")
    x.set_defaults(run=cmd_record)
    x = s.add_parser("exec", parents=[common], help="run a script step's command, or a gate's check, and record its exit code")
    x.add_argument("key")
    x.add_argument("--timeout", type=int, default=3600, help="seconds (default 3600)")
    x.set_defaults(run=cmd_exec)
    x = s.add_parser("gate", parents=[common], help="record a person's verdict at a gate")
    x.add_argument("key")
    x.add_argument("option")
    x.add_argument("--by", required=True, metavar="NAME", help="who decided")
    x.add_argument("--note")
    x.set_defaults(run=cmd_gate)
    x = s.add_parser("status", parents=[common], help="where the run is, read from its folder alone")
    x.set_defaults(run=cmd_status)
    x = s.add_parser("resume", parents=[common], help="pick a run up again: a failed step runs again, a gate waits where it was")
    x.add_argument("--by", metavar="NAME", help="who grants one more round after a gate's last round")
    x.set_defaults(run=cmd_resume)
    x = s.add_parser("abort", parents=[common], help="end a run")
    x.add_argument("--by", required=True, metavar="NAME")
    x.add_argument("--why")
    x.set_defaults(run=cmd_abort)
    x = s.add_parser("list", parents=[common], help="every run and its status")
    x.set_defaults(run=cmd_list)
    x = s.add_parser("workflow", parents=[common], help="list the workflows, or print one as this project runs it")
    x.add_argument("id", nargs="?")
    x.set_defaults(run=cmd_workflow)
    for name in ("next", "record", "exec", "gate", "status", "resume", "abort"):
        s.choices[name].add_argument("--run", dest="run_id", metavar="RUN", default=None,
                                     help="the run (default: the one open run)")
