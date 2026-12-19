"""`adlc work path | clean | size | copy`: the workspace, `.adlc/local/work/<story>/`.

Workers never call `rm`: `clean` empties a story's folder and refuses any path outside the
workspace. `copy` brings a tree in without its cache folders and without env files. The
workspace is a convention and a script, not isolation.
"""
import os
import re
import shutil

from . import vault
from .out import Out
from .vault import AdlcError

STORY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
# Folders a tool fills and can rebuild; copying them is what fills a disk.
CACHE_DIRS = frozenset((
    "node_modules", ".git", ".hg", ".svn", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache",
    ".ruff_cache", ".tox", ".nox", ".next", ".nuxt", ".svelte-kit", ".turbo", ".parcel-cache", ".cache",
    ".gradle", ".terraform", "target", "coverage", ".nyc_output", ".pnpm-store", ".yarn", "bower_components",
    ".angular", ".vite", ".docusaurus", ".expo", ".dart_tool", "Pods", ".idea", ".vscode",
))
ENV_KEEP = (".env.example", ".env.sample", ".env.template", ".env.dist")


def _is_env(name):
    return (name == ".env" or name.startswith(".env.")) and name not in ENV_KEEP


def story_dir(v, story):
    if not STORY.match(story) or story in (".", ".."):
        raise AdlcError(f"bad story id: {story!r}")
    return os.path.join(v.work, story)


def _within_work(v, path):
    """The real path when it is the workspace or inside it; bad input otherwise."""
    work = os.path.realpath(v.work)
    full = os.path.realpath(path)
    if full != work and not full.startswith(work + os.sep):
        raise AdlcError(f"refused: {path} is outside the workspace {v.rel(v.work)}/")
    return full


def _measure(path):
    """(files, bytes) under a folder, links counted as links and never followed."""
    files = size = 0
    for folder, dirs, names in os.walk(path):
        for name in names + [d for d in dirs if os.path.islink(os.path.join(folder, d))]:
            files += 1
            size += os.lstat(os.path.join(folder, name)).st_size
    return files, size


def human(size):
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size} B" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024


def cmd_path(v, a):
    path = story_dir(v, a.story)
    os.makedirs(path, exist_ok=True)
    return Out(0, {"story": a.story, "path": path}, [path])


def clean_target(v, story=None, path=None, everything=False):
    """The one folder `clean` may empty, or bad input. It only reads paths; nothing is removed here."""
    if sum(map(bool, (story, path, everything))) != 1:
        raise AdlcError("clean takes one of: a story id, --path <path>, --all")
    work = os.path.realpath(v.work)
    if everything:
        return work
    if story:
        return _within_work(v, story_dir(v, story))
    if os.path.islink(path):
        raise AdlcError(f"refused: {path} is a link; name the folder itself")
    target = _within_work(v, path)
    if target == work:
        raise AdlcError("refused: that is the whole workspace; pass --all to empty every story's folder")
    return target


def cmd_clean(v, a):
    target = clean_target(v, a.story, a.path, a.all)
    if not os.path.isdir(target):
        return Out(0, {"path": target, "files": 0, "bytes": 0}, [f"nothing to clean at {v.rel(target)}"])
    files, size = _measure(target)
    for name in os.listdir(target):
        item = os.path.join(target, name)
        if os.path.islink(item) or not os.path.isdir(item):
            os.unlink(item)  # a link is removed, never followed
        else:
            shutil.rmtree(item)
    return Out(0, {"path": target, "files": files, "bytes": size},
               [f"emptied {v.rel(target)}/: {files} file(s), {human(size)}"])


def cmd_size(v, a):
    if a.story:
        names = [a.story]
        story_dir(v, a.story)
    else:
        names = sorted(n for n in os.listdir(v.work) if os.path.isdir(os.path.join(v.work, n))) \
            if os.path.isdir(v.work) else []
    rows, total = [], 0
    for name in names:
        path = os.path.join(v.work, name)
        files, size = _measure(path) if os.path.isdir(path) else (0, 0)
        rows.append({"story": name, "files": files, "bytes": size})
        total += size
    lines = [f"{r['story']}: {r['files']} file(s), {human(r['bytes'])}" for r in rows]
    lines.append(f"workspace total: {human(total)} in {len(rows)} folder(s)")
    return Out(0, {"stories": rows, "bytes": total}, lines)


def cmd_copy(v, a):
    src = os.path.realpath(a.source)
    if not os.path.isdir(src):
        raise AdlcError(f"no such folder: {a.source}")
    dest_root = story_dir(v, a.story)
    name = a.name or os.path.basename(src)
    if not STORY.match(name):
        raise AdlcError(f"bad folder name: {name!r}")
    dest = os.path.join(dest_root, name)
    if os.path.lexists(dest):
        raise AdlcError(f"{v.rel(dest)} exists: clean it first, or pass --name")
    work = os.path.realpath(v.work)
    if work == src or work.startswith(src + os.sep):
        skip_self = os.path.realpath(v.adlc)  # copying the vault itself: leave .adlc out
    else:
        skip_self = None
    left_out = set(CACHE_DIRS) | set(a.exclude or [])
    skipped_dirs, skipped_env = [], []

    def ignore(folder, names):
        drop = []
        for n in names:
            full = os.path.join(folder, n)
            if os.path.isdir(full) and not os.path.islink(full) and (n in left_out or os.path.realpath(full) == skip_self):
                drop.append(n)
                skipped_dirs.append(os.path.relpath(full, src))
            elif _is_env(n):
                drop.append(n)
                skipped_env.append(os.path.relpath(full, src))
        return drop

    os.makedirs(dest_root, exist_ok=True)
    shutil.copytree(src, dest, symlinks=True, ignore=ignore)
    files, size = _measure(dest)
    lines = [f"copied {a.source} to {v.rel(dest)}/: {files} file(s), {human(size)}"]
    if skipped_dirs:
        lines.append(f"left out {len(skipped_dirs)} cache folder(s): " + ", ".join(sorted(skipped_dirs)[:8])
                     + (" ..." if len(skipped_dirs) > 8 else ""))
    if skipped_env:
        lines.append(f"left out {len(skipped_env)} env file(s)")
    return Out(0, {"path": dest, "files": files, "bytes": size, "left_out": sorted(skipped_dirs),
                   "env_files_left_out": len(skipped_env)}, lines)


def register(sub, common):
    p = sub.add_parser("work", help="the workspace: a folder per story under .adlc/local/work/")
    s = p.add_subparsers(dest="action", required=True, metavar="<action>")
    x = s.add_parser("path", parents=[common], help="print a story's workspace folder, creating it")
    x.add_argument("story")
    x.set_defaults(run=cmd_path)
    x = s.add_parser("clean", parents=[common], help="empty a story's folder; refuses a path outside the workspace")
    x.add_argument("story", nargs="?")
    x.add_argument("--path", help="a folder inside the workspace, in place of a story id")
    x.add_argument("--all", action="store_true", help="empty every story's folder")
    x.set_defaults(run=cmd_clean)
    x = s.add_parser("size", parents=[common], help="files and bytes per story folder")
    x.add_argument("story", nargs="?")
    x.set_defaults(run=cmd_size)
    x = s.add_parser("copy", parents=[common],
                     help="copy a tree into a story's folder without cache folders and env files")
    x.add_argument("source")
    x.add_argument("story")
    x.add_argument("--name", help="the folder's name in the workspace (default: the source's name)")
    x.add_argument("--exclude", action="append", metavar="DIR", help="another folder name to leave out (repeatable)")
    x.set_defaults(run=cmd_copy)
