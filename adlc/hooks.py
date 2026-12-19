"""`adlc hook <event>`: the checks the plugin's hooks run. Each reads the event as JSON on
standard input.

    pre-tool-use     refuse a tool call: an env file, resolved configuration, a command the
                     profile keeps for the operator, `rm` in a worker, a write under `.adlc/`
                     that is not the `adlc` command's, an edit of app code by a worker that is
                     not the builder, every call while a stop file exists, and a worker's
                     hand-back while its report is not complete
    subagent-start   tell a worker where its workspace is
    subagent-stop    the same report check, for a host that gives the report at the stop
    session-start    put `adlc` on the shell path and say where it is; print the open run, the
                     readiness verdict and the facts due
    stop             refuse the stop once while something this session started still listens

In a folder with no `.adlc/` every event passes in silence. A fault in a hook passes with a
warning: a broken check must not block every tool.
"""
import importlib.util
import json
import os
import re
import socket
import sys

from . import facts, handback, vault, work
from .vault import AdlcError

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD = os.path.join(PLUGIN, "adlc", "checks", "guard_env.py")
EVENTS = ("pre-tool-use", "subagent-start", "subagent-stop", "session-start", "stop")
WORKERS = tuple(handback.FIELDS)
STOP_FILE = "stop"
MAX_REFUSALS = 3     # of one worker's stop; then the dispatcher's own check takes over
MAX_PORTS = 2000
EDIT_TOOLS = ("Edit", "Write", "NotebookEdit")
HANDBACK_TOOL = "SubagentHandback"  # the tool a worker's report goes through; its input is {"message": ...}
START = r"(?:^|[;&|(\n]\s*)(?:[A-Za-z_]\w*=\S*\s+)*(?:sudo\s+)?"
RM = re.compile(START + r"(?:xargs\s+(?:-\S+\s+)*)?(?:/\S*/)?rm(?=\s|$)")
WRITERS = r"(?:rm|rmdir|mv|cp|tee|touch|mkdir|ln|truncate|chmod|chown|install|dd|rsync|sed\s+(?:-\S+\s+)*-i\S*)"
OPEN = ("work", "exports", "spikes", "reflection")  # folders under .adlc/local/ a session writes itself
ADLC_PATH = (r"""[^\s;&|<>]*\.adlc(?:/(?!local/(?:""" + "|".join(OPEN) + r""")(?:/|\b))[^\s;&|<>"']*|(?=["'\s;&|<>]|$))""")
ADLC_REDIRECT = re.compile(r">{1,2}\s*[\"']?" + ADLC_PATH)
ADLC_WRITER = re.compile(START + WRITERS + r"\b[^;&|\n]*?[\s\"'=]" + ADLC_PATH)
_guard = None


def guard():
    """The env guard's own code, loaded from its file so there is one copy of its rules."""
    global _guard
    if _guard is None:
        spec = importlib.util.spec_from_file_location("adlc_guard_env", GUARD)
        _guard = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_guard)
    return _guard


def find_vault(event):
    for start in (event.get("cwd"), os.environ.get("CLAUDE_PROJECT_DIR"), os.getcwd()):
        if start and os.path.isdir(start):
            try:
                return vault.find(start=start)
            except vault.AdlcError:
                continue
    return None


def read_profile(v):
    try:
        data = vault.read_json(v.profile)
        return data if isinstance(data, dict) else {}
    except vault.AdlcError:
        return {}


def _state(v, name):
    try:
        return vault.read_json(os.path.join(v.local, name))
    except vault.AdlcError:
        return {}


def _keep(v, name, data, limit=30):
    vault.write_json(os.path.join(v.local, name), dict(list(data.items())[-limit:]))


# --- pre-tool-use --------------------------------------------------------------------------

def _inside(root, path):
    full = os.path.realpath(path)
    root = os.path.realpath(root)
    return full == root or full.startswith(root + os.sep)


def _reserved(data, command):
    for env, access in (data.get("access") or {}).items():
        for words in access.get("operator_commands", []) if isinstance(access, dict) else []:
            pattern = START + r"\s+".join(re.escape(w) for w in words.split()) + r"(?=\s|$)"
            if re.search(pattern, command):
                return env, words
    return None


def _open(v, path):
    """Is the path in one of the folders under `.adlc/local/` that are not the command's own."""
    return any(_inside(os.path.join(v.local, name), path) for name in OPEN)


def _may_edit(v, data, worker, path):
    """May a worker that is not the builder write this file: a wiki page, its workspace,
    a file outside the vault, or (the tester) a test file."""
    if not _inside(v.root, path) or _open(v, path):
        return True
    rel = os.path.relpath(os.path.realpath(path), v.root).replace(os.sep, "/")
    if "wiki" in rel.split("/")[:-1]:
        return True
    if worker == "tester":
        from . import footprint
        script = footprint._script()
        for svc in (data.get("services") or {}).values():
            base = svc.get("path", "").strip("/") + "/"
            if rel.startswith(base) and script.matches(rel[len(base):], svc.get("test_globs") or script.DEFAULT_GLOBS):
                return True
    return False


def pre_tool_use(event, v):
    """The reason to refuse a tool call, or None."""
    tool = event.get("tool_name", "")
    inp = event.get("tool_input") or {}
    g = guard()
    path = inp.get("file_path") or inp.get("notebook_path") or inp.get("path") or ""
    command = inp.get("command", "") or ""
    if tool == "Bash":
        try:
            command = g.command_text(command)  # without commit messages and literal heredoc bodies
        except ValueError:
            pass
    # Without a vault only the env guard applies.
    if tool in ("Read",) + EDIT_TOOLS and g.env_file(path):
        return (f"{tool} of an env file is refused. Take variable names from `.env.example` or the compose file; "
                "check that a value is set with `test -n \"$VAR\"`.")
    if tool == "Bash":
        if any(g.env_file(m.group(1)) for m in g.ENV_TOKEN.finditer(command)):
            return ("this command names an env file. Never read `.env*` with any tool; take variable names from "
                    "`.env.example` or the compose file.")
        if any(p.search(command) for p in g.RESOLVED_CONFIG):
            return "this command prints resolved configuration, secrets included. Read the compose file for names, never the values."
    if v is None:
        return None
    if tool == HANDBACK_TOOL:  # checked before the stop file: a stopped worker must still be able to report
        return report_refusal(v, event, inp.get("message") or "")
    if os.path.exists(os.path.join(v.local, STOP_FILE)):
        return (f"the run is stopped: {v.rel(os.path.join(v.local, STOP_FILE))} exists. Every tool call is refused "
                "until the operator removes that file. Tell the operator what you were doing and stop.")
    data = read_profile(v)
    worker = handback.worker_name(event.get("agent_type"))
    in_subagent = bool(event.get("agent_type") or event.get("agent_id"))
    if tool == "Bash":
        hit = _reserved(data, command)
        if hit:
            return (f"`{hit[1]}` is the operator's in {hit[0]} (the profile's access.{hit[0]}.operator_commands). "
                    "Do not run it in another form and do not hand it on: say what it leaves undone.")
        if in_subagent and RM.search(command):
            return ("a worker does not call `rm`. Keep scratch files in the story's workspace (`adlc work path <story>`) "
                    "and empty it with `adlc work clean <story>`.")
        if ADLC_REDIRECT.search(command) or ADLC_WRITER.search(command):
            return ("only the `adlc` command writes under `.adlc/`. Use its subcommands (`adlc profile set`, `adlc run record`, "
                    "`adlc facts add`); the workspace `.adlc/local/work/` is yours to write.")
    if tool in EDIT_TOOLS and path:
        full = path if os.path.isabs(path) else os.path.join(event.get("cwd") or v.root, path)
        if _inside(v.adlc, full) and not _open(v, full):
            return ("only the `adlc` command writes under `.adlc/`. Use its subcommands; the workspace "
                    "`.adlc/local/work/` is yours to write.")
        if worker in WORKERS and worker != "builder" and not _may_edit(v, data, worker, full):
            return (f"the {worker} does not change app code, not even for a moment. Only the builder does. To show that a "
                    "test bites, name the mutation in your report (file, line, the change, the test that must fail) "
                    "and the dispatcher runs it.")
    return None


# --- the other events ----------------------------------------------------------------------

def listening(ports):
    """The ports of the range that accept a connection on this machine."""
    low, high = ports
    found = []
    for port in range(low, min(high, low + MAX_PORTS - 1) + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.05)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                found.append(port)
    return found


def command_on_path():
    """Make `adlc` a command in the session's shell, and say where it is in case that fails.

    The host is documented to put a plugin's `bin/` on the shell path, and in an eval run it did
    not. A session-start hook may append to the file `CLAUDE_ENV_FILE` names; its lines are run
    before each shell command. The printed line is the fallback where neither works."""
    folder = os.path.join(PLUGIN, "bin")
    env_file = os.environ.get("CLAUDE_ENV_FILE")
    if env_file:
        line = f'export PATH="{folder}:$PATH"\n'
        try:
            existing = ""
            if os.path.exists(env_file):
                with open(env_file, encoding="utf-8") as f:
                    existing = f.read()
            if line not in existing:
                with open(env_file, "a", encoding="utf-8") as f:
                    f.write(line)
        except OSError:
            pass
    return f"ADLC: the `adlc` command is {os.path.join(folder, 'adlc')}. If the shell says `adlc` is not found, call it by that path."


def tools_line(profile):
    """What the profile's `toolset` means for this session: the skills to load and the tools to use first."""
    toolset = profile.get("toolset") if isinstance(profile.get("toolset"), dict) else {}
    parts = []
    if "obsidian" in str(toolset.get("reader") or "").lower():
        parts.append("the reader is Obsidian: load `reader-obsidian` before setting it up or writing a page only it shows")
    if toolset.get("graph") is True:
        parts.append("the project keeps a code graph: load `code-graph` before asking what calls or touches a piece of code")
    nav = [str(n) for n in toolset.get("code_nav") or [] if n]
    if nav:
        parts.append(f"for finding code, use {', '.join(nav)} before a text search")
    return "ADLC tools: " + "; ".join(parts) + "." if parts else None


def session_start(event, v):
    from . import run as runs
    lines = [command_on_path()]
    for rid in runs.run_ids(v):
        state = runs.read_state(v, rid)
        if state["status"] in runs.OVER:
            continue
        at = f" at {state['at']}" if state.get("at") else ""
        why = f" ({state['why']})" if state.get("why") else ""
        lines.append(f"ADLC run {rid}: {state['workflow']}, {state['status']}{at}{why}. "
                     f"Read it with `adlc run status --run {rid}`, go on with `adlc run next --run {rid}`.")
        if state.get("readiness"):
            lines.append(f"  readiness at its start: {state['readiness']}")
    if len(lines) == 1:
        lines.append("ADLC: no run is open.")
    stored, bad = facts.read(v)
    today = vault.today()
    due = [f["id"] for f in stored if facts.findings(v, f, today)]
    if due or bad:
        lines.append(f"ADLC facts: {len(due)} of {len(stored)} to confirm or expire" + (f", {len(bad)} bad line(s)" if bad else "")
                     + ". See `adlc facts check`.")
    try:
        from . import index as indexes
        expired = [r["id"] for r in indexes.approvals(v, indexes.build(v)[0]) if r.get("due") == "expired"]
    except Exception:  # a page that does not parse is `adlc index build`'s to report, not this hook's
        expired = []
    if expired:
        lines.append(f"ADLC approvals: {len(expired)} past its review date ({', '.join(expired)}). "
                     "See `adlc index register approvals`.")
    tools = tools_line(read_profile(v))
    if tools:
        lines.append(tools)
    if os.path.exists(os.path.join(v.local, STOP_FILE)):
        lines.append(f"ADLC: a stop file exists ({v.rel(os.path.join(v.local, STOP_FILE))}); every tool call is refused until the operator removes it.")
    ports = read_profile(v).get("workspace", {}).get("ports")
    if ports and event.get("session_id"):
        seen = _state(v, "ports.json")
        seen[event["session_id"]] = listening(ports)
        _keep(v, "ports.json", seen)
    return "\n".join(lines)


def stop(event, v):
    """The reason to refuse the stop, or None."""
    if event.get("stop_hook_active"):
        return None  # said once; the answer is the session's
    ports = read_profile(v).get("workspace", {}).get("ports")
    if not ports:
        return None
    before = _state(v, "ports.json").get(event.get("session_id") or "", [])
    new = [p for p in listening(ports) if p not in before]
    if not new:
        return None
    return (f"something listens on port {', '.join(map(str, new))} in this project's range ({ports[0]}-{ports[1]}) and did not "
            "when the session started. Stop what this session or its workers started, by process id or compose project, "
            "never by name. If it is not yours, say so in one line and stop.")


def subagent_start(event, v):
    worker = handback.worker_name(event.get("agent_type"))
    if worker not in WORKERS:
        return None
    wanted = ", ".join(f"`{f}:`" for f in handback.FIELDS[worker])
    return (f"ADLC worker {worker}. Workspace for scratch files: {v.rel(v.work)}/<story>/ (`adlc work path <story>`); "
            "never call `rm`, empty it with `adlc work clean <story>`. "
            f"Your report ends with these lines, each checked before you can stop: {wanted}. "
            "A record you name must exist; a gate is written `<gate> exit <code>`.")


def report_refusal(v, event, text):
    """The reason to refuse a worker's report, or None. One of the plugin's workers only, and at
    most MAX_REFUSALS times for one worker: after that the dispatcher's own check takes over."""
    worker = handback.worker_name(event.get("agent_type"))
    if worker not in WORKERS:
        return None
    found = handback.full_check(v, worker, text)
    agent = str(event.get("agent_id") or "unknown")
    counts = _state(v, "handbacks.json")
    if not found:
        if agent in counts:
            del counts[agent]
            _keep(v, "handbacks.json", counts)
        return None
    counts[agent] = counts.get(agent, 0) + 1
    _keep(v, "handbacks.json", counts)
    if counts[agent] > MAX_REFUSALS:
        return None  # the dispatcher runs `adlc handback check` on what it receives
    return ("your report is not complete, so it is not handed back yet:\n" + "\n".join(f"- {f}" for f in found)
            + "\nFix what is missing (write the record, run the gate) and hand back the corrected report.")


def subagent_stop(event, v):
    """For a host that gives the worker's last message at its stop. Where the report goes
    through the hand-back tool, the stop event carries no message and this does nothing."""
    text = event.get("last_assistant_message")
    return report_refusal(v, event, text) if text else None


# What two other hosts read from a hook: the key for context at a session's start, and the
# shape of "do not stop yet". Taken from the plugin's version 1 hook files for those hosts.
HOSTS = {
    "cursor": {"context": "additional_context", "stop": lambda reason: {"followup_message": reason}},
    "copilot": {"context": "additionalContext", "stop": lambda reason: {"decision": "block", "reason": reason}},
}


def other_host(event_name, host, event):
    """The session-start and stop hooks for a host that reads one JSON object. Always prints one."""
    shape, out = HOSTS[host], {}
    try:
        event.setdefault("cwd", os.getcwd())
        v = find_vault(event)
        if v is not None and event_name == "session-start":
            out = {shape["context"]: session_start(event, v)}
        elif v is not None and event_name == "stop" and not (event.get("stop_hook_active") or event.get("loop_count")):
            reason = stop(event, v)
            if reason:
                out = shape["stop"](reason)
    except Exception as e:  # a broken check must not block the host
        print(f"adlc hook {event_name}: skipped, {type(e).__name__}: {e}", file=sys.stderr)
    print(json.dumps(out))
    return 0


def main(event_name, stream=None, host=None):
    """Run one hook. Returns the exit code; prints what the host reads."""
    try:
        raw = (stream or sys.stdin).read()
        event = json.loads(raw) if raw.strip() else {}
        if not isinstance(event, dict):
            event = {}
    except ValueError:
        event = {}
    if host:
        return other_host(event_name, host, event)
    try:
        v = find_vault(event)
        if event_name == "pre-tool-use":
            reason = pre_tool_use(event, v)
            if reason:
                print(f"adlc: {reason}", file=sys.stderr)
                return 2
            return 0
        if v is None:
            if event_name == "session-start":
                print(command_on_path())  # `init` needs the command before there is a vault
            return 0
        if event_name == "session-start":
            print(session_start(event, v))
        elif event_name == "subagent-start":
            text = subagent_start(event, v)
            if text:
                print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": text}}))
        elif event_name in ("subagent-stop", "stop"):
            reason = (subagent_stop if event_name == "subagent-stop" else stop)(event, v)
            if reason:
                print(json.dumps({"decision": "block", "reason": reason}))
        return 0
    except Exception as e:  # a broken check must not block every tool
        print(f"adlc hook {event_name}: skipped, {type(e).__name__}: {e}", file=sys.stderr)
        return 0


def cmd_hook(a):
    from .out import Out
    if a.host and a.event not in ("session-start", "stop"):
        raise AdlcError(f"--host goes with session-start and stop, not {a.event}")
    return Out(main(a.event, host=a.host), {}, [])


def register(sub, common):
    p = sub.add_parser("hook", help="run one of the plugin's hooks on the event read from standard input")
    p.add_argument("event", choices=EVENTS)
    p.add_argument("--host", choices=sorted(HOSTS), help="print what that host reads, for session-start and stop")
    p.set_defaults(run_bare=cmd_hook)
