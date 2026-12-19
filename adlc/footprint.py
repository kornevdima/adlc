"""`adlc footprint snapshot | check | diff | restore | clean`: the build snapshot and the footprint check.

The work is done by `build_snapshot.py`, loaded from its file so there is one copy of it. This
command adds what the profile knows: the service's folder and its test globs.
"""
import contextlib
import importlib.util
import io
import os

from . import profile
from .out import Out
from .vault import AdlcError

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(PLUGIN, "skills", "adlc", "scripts", "build_snapshot.py")
ACTIONS = {"snapshot": "snapshot", "check": "footprint", "diff": "diff", "restore": "restore", "clean": "clean"}
_module = None


def _script():
    global _module
    if _module is None:
        if not os.path.isfile(SCRIPT):
            raise AdlcError(f"the footprint check needs {os.path.relpath(SCRIPT, PLUGIN)}, which is missing")
        spec = importlib.util.spec_from_file_location("adlc_build_snapshot", SCRIPT)
        _module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_module)
    return _module


def cmd_footprint(v, a):
    data = profile.load(v)
    svc = data.get("services", {}).get(a.service)
    if svc is None:
        raise AdlcError(f"the profile describes no service {a.service}")
    repo = os.path.join(v.root, svc["path"])
    argv = [ACTIONS[a.action], "--repo", repo, "--story", a.story]
    if a.action == "check":
        if svc.get("test_globs"):
            argv += ["--globs", *svc["test_globs"]]
        if a.builder_paths:
            argv += ["--builder-paths", *a.builder_paths]
    if a.action == "diff" and a.name_only:
        argv.append("--name-only")
    if a.action == "restore":
        if not a.paths:
            raise AdlcError("restore needs the paths to put back")
        argv += a.paths
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            code = _script().main(argv)
    except SystemExit as e:  # the script's own way of saying bad input or a git failure
        raise AdlcError(str(e.code) if isinstance(e.code, str) else f"build_snapshot.py stopped with {e.code}")
    text = out.getvalue().rstrip("\n")
    lines = text.split("\n") if text else []
    return Out(code, {"service": a.service, "story": a.story, "action": a.action, "clean": code == 0,
                      "output": lines}, lines)


def register(sub, common):
    p = sub.add_parser("footprint", parents=[common],
                       help="the build snapshot and the check that only test files changed since it")
    p.add_argument("action", choices=sorted(ACTIONS))
    p.add_argument("paths", nargs="*", help="restore: the paths to put back")
    p.add_argument("--service", required=True, help="the service, as the profile names it")
    p.add_argument("--story", required=True)
    p.add_argument("--builder-paths", nargs="+", metavar="GLOB", help="check: a parallel builder's paths")
    p.add_argument("--name-only", action="store_true", help="diff: status and path only")
    p.set_defaults(run=cmd_footprint)
