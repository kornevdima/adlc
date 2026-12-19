"""`adlc profile show | set | validate | verify-gates`: the delivery profile."""
import copy
import json
import os
import subprocess
import time

from . import schema, vault
from .out import Out
from .vault import AdlcError

FIELDS = ("phase", "autonomy", "risk", "discovery", "services", "access", "workspace", "review",
          "stop", "records", "models", "facts", "design", "toolset")
READ_ONLY = ("schema", "set_by")


def empty(project):
    return {"schema": "adlc.profile/1", "project": project}


def load(v, check=True):
    """The profile; with `check`, bad input (exit 2) when it does not fit its schema."""
    data = vault.read_json(v.profile)
    if check:
        errors = problems(data)
        if errors:
            raise AdlcError("the profile does not validate (run `adlc profile validate`): "
                            + "; ".join(f"{p} {m}" for p, m in errors[:3]))
    return data


def problems(data):
    """Schema errors, then the checks a schema cannot make."""
    errors = schema.check(data, "profile")
    if errors or not isinstance(data, dict):
        return errors
    ports = data.get("workspace", {}).get("ports")
    if ports and ports[0] > ports[1]:
        errors.append(("workspace.ports", "the first port must not be above the second"))
    for path in data.get("set_by", {}):
        if _get(data, path.split(".")) is _MISSING:
            errors.append((f"set_by.{path}", "names a field that is not set"))
    return errors


_MISSING = object()


def _get(data, keys):
    for k in keys:
        if not isinstance(data, dict) or k not in data:
            return _MISSING
        data = data[k]
    return data


def flatten(data, prefix=""):
    """(dotted path, value) for every leaf; a list or an empty object is a leaf."""
    rows = []
    for key, value in data.items():
        path = f"{prefix}{key}"
        if isinstance(value, dict) and value:
            rows += flatten(value, path + ".")
        else:
            rows.append((path, value))
    return rows


def gates(data, service=None, gate=None):
    """(service, gate name, gate) for every gate command, narrowed when asked."""
    rows = []
    for sname, svc in data.get("services", {}).items():
        if service and sname != service:
            continue
        for gname, g in svc.get("gates", {}).items():
            if gate and gname != gate:
                continue
            rows.append((sname, gname, g))
    return rows


def _keep_verified(old, new):
    """A gate keeps its `verified` date only while its command and env are unchanged, and
    gets one only from `verify-gates`: whatever a `set` wrote there is replaced."""
    before = {(s, n): g for s, n, g in gates(old)}
    for s, n, g in gates(new):
        was = before.get((s, n))
        same = was is not None and was.get("run") == g.get("run") and was.get("env") == g.get("env")
        g["verified"] = was.get("verified") if same else None


def cmd_show(v, a):
    data = load(v, check=False)
    if a.path:
        value = _get(data, a.path.split("."))
        if value is _MISSING:
            return Out(1, {"path": a.path, "set": False}, [f"{a.path} is not set"])
        text = value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False)
        return Out(0, {"path": a.path, "set": True, "value": value}, [text])
    set_by = data.get("set_by", {})
    lines = []
    for path, value in flatten({k: x for k, x in data.items() if k != "set_by"}):
        who = set_by.get(path)
        tail = f"   ({who['by']}, {who['on']})" if who else ""
        lines.append(f"{path} = {json.dumps(value, ensure_ascii=False)}{tail}")
    unset = [f for f in FIELDS if f not in data]
    if unset:
        lines.append("not set: " + ", ".join(unset))
    return Out(0, {"profile": data, "not_set": unset}, lines)


def cmd_set(v, a):
    data = load(v, check=False)
    old = copy.deepcopy(data)
    pairs = a.pairs
    if a.unset:
        if pairs:
            raise AdlcError("pass either --unset <path> or <path> <value> pairs, not both")
        todo = [(p, _MISSING, None) for p in a.unset]
    else:
        if not pairs or len(pairs) % 2:
            raise AdlcError("set takes pairs: <path> <value> [<path> <value> ...]")
        todo = []
        for path, raw in zip(pairs[0::2], pairs[1::2]):
            try:
                value = json.loads(raw)
            except json.JSONDecodeError:
                value = raw  # a bare word is a string
            todo.append((path, value, raw))
    set_by = data.setdefault("set_by", {})
    stamp = {"by": a.by, "on": vault.today().isoformat()}
    changed = []
    for path, value, raw in todo:
        keys = path.split(".")
        if not all(keys) or keys[0] in READ_ONLY:
            raise AdlcError(f"cannot set {path!r}")
        if len(keys) >= 5 and keys[0] == "services" and keys[2] == "gates" and keys[4] == "verified":
            raise AdlcError(f"{path} is stamped by `adlc profile verify-gates` only")
        node = data
        for k in keys[:-1]:
            if k in node and not isinstance(node[k], dict):
                raise AdlcError(f"{path}: {k} is a value, not a group of fields")
            node = node.setdefault(k, {})
        for known in [p for p in set_by if p == path or p.startswith(path + ".")]:
            del set_by[known]
        if value is _MISSING:
            if keys[-1] not in node:
                raise AdlcError(f"{path} is not set")
            del node[keys[-1]]
        else:
            node[keys[-1]] = value
            if not isinstance(value, (str, dict, list)) and any(p == path for p, _ in schema.check(data, "profile")):
                node[keys[-1]] = raw  # `true` or `3000` where the field is text: a command, a name
            set_by[path] = dict(stamp)
        changed.append(path)
    for path in list(set_by):  # an entry whose field went away with a parent
        if _get(data, path.split(".")) is _MISSING:
            del set_by[path]
    if not set_by:
        del data["set_by"]
    _keep_verified(old, data)
    errors = problems(data)
    if errors:
        raise AdlcError("not written, the profile would not validate: "
                        + "; ".join(f"{p} {m}" for p, m in errors))
    was_verified = {(s, n) for s, n, g in gates(old) if g.get("verified")}
    reset = [f"services.{s}.gates.{n}" for s, n, g in gates(data)
             if g["verified"] is None and (s, n) in was_verified]
    vault.write_json(v.profile, data)
    lines = [f"set {p}" if not a.unset else f"unset {p}" for p in changed]
    lines += [f"{g}: the command changed, so it is unverified again" for g in reset]
    return Out(0, {"changed": changed, "by": a.by, "unverified": reset}, lines)


def cmd_validate(v, a):
    data = vault.read_json(v.profile)
    errors = problems(data)
    rows = [{"field": p, "problem": m} for p, m in errors]
    if errors:
        return Out(1, {"valid": False, "errors": rows},
                   [f"{p}: {m}" for p, m in errors] + [f"{len(errors)} problem(s) in {v.rel(v.profile)}"])
    return Out(0, {"valid": True, "errors": []}, [f"{v.rel(v.profile)} is valid"])


def cmd_verify_gates(v, a):
    data = load(v)
    if a.service and a.service not in data.get("services", {}):
        raise AdlcError(f"the profile describes no service {a.service}")
    wanted = a.gate or [None]
    rows = [row for g in wanted for row in gates(data, a.service, g)]
    if not rows:
        if a.skip_missing:
            return Out(0, {"gates": [], "verified": 0, "failed": 0}, ["0 of 0 gate command(s) verified: the service has none of them"])
        what = " ".join(x for x in [a.service or ""] + (a.gate or []) if x) or "the profile"
        raise AdlcError(f"no gate command in {what}")
    today = vault.today().isoformat()
    results, lines = [], []
    for sname, gname, g in rows:
        cwd = os.path.join(v.root, data["services"][sname]["path"])
        name = f"{sname}.{gname}"
        if not os.path.isdir(cwd):
            results.append({"service": sname, "gate": gname, "run": g["run"], "exit_code": None,
                            "verified": None, "why": f"the service path does not exist: {data['services'][sname]['path']}"})
            g["verified"] = None
            lines.append(f"FAIL {name}: the service path does not exist")
            continue
        env = dict(os.environ, **g.get("env", {}))
        started = time.time()
        try:
            r = subprocess.run(g["run"], shell=True, cwd=cwd, env=env, capture_output=True, text=True,
                               errors="replace", timeout=a.timeout)
            code, tail = r.returncode, (r.stderr or r.stdout).strip().splitlines()[-a.tail:]
            why = None
        except subprocess.TimeoutExpired:
            code, tail, why = None, [], f"no exit after {a.timeout} s"
        seconds = round(time.time() - started, 1)
        ok = code == 0
        g["verified"] = today if ok else None
        row = {"service": sname, "gate": gname, "run": g["run"], "exit_code": code, "seconds": seconds,
               "verified": g["verified"]}
        if not ok:
            row["why"] = why or f"exit code {code}"
            row["output_tail"] = tail
        results.append(row)
        lines.append(f"{'ok  ' if ok else 'FAIL'} {name}: `{g['run']}` " +
                     (f"exit 0 in {seconds} s, verified {today}" if ok else row["why"]))
        if not ok:
            lines += [f"       {t}" for t in tail]
    vault.write_json(v.profile, data)
    failed = [r for r in results if r["verified"] is None]
    lines.append(f"{len(results) - len(failed)} of {len(results)} gate command(s) verified")
    return Out(1 if failed else 0, {"gates": results, "verified": len(results) - len(failed),
                                    "failed": len(failed)}, lines)


def register(sub, common):
    p = sub.add_parser("profile", help="read, write and check the delivery profile")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("show", parents=[common], help="print the profile, or one field by dotted path")
    x.add_argument("path", nargs="?")
    x.set_defaults(run=cmd_show)
    x = s.add_parser("set", parents=[common], help="set fields: <path> <value> pairs; a value is JSON or a bare word")
    x.add_argument("pairs", nargs="*", metavar="path value")
    x.add_argument("--unset", action="append", metavar="PATH", help="remove a field (repeatable)")
    x.add_argument("--by", choices=["operator", "measured"], default="operator",
                   help="who gave the value: a person, or a script that measured it (default: operator)")
    x.set_defaults(run=cmd_set)
    x = s.add_parser("validate", parents=[common], help="check the profile against its schema")
    x.set_defaults(run=cmd_validate)
    x = s.add_parser("verify-gates", parents=[common],
                     help="run each gate command once in its service folder and stamp the ones that exit 0")
    x.add_argument("--service")
    x.add_argument("--gate", action="append", help="one gate by name (repeatable)")
    x.add_argument("--skip-missing", action="store_true", help="a named gate the service does not have is not an error")
    x.add_argument("--timeout", type=int, default=1800, help="seconds per command (default 1800)")
    x.add_argument("--tail", type=int, default=15, help="lines of a failing command's output to print")
    x.set_defaults(run=cmd_verify_gates)
