"""Checks shared by detect.py and update.py. Standard library only, so they can be tested
without graphify: python3 skills/graphify-update/scripts/test_guards.py
"""
import subprocess
from collections import Counter
from pathlib import Path

# Folders that never hold the project's own source, whatever git says (a project with no
# repository still gets these). Everything else that is ignored comes from .gitignore.
EXCLUDE_SUBPATHS = (
    "wiki", "graphify-out", "node_modules", ".next", ".git", ".idea",
    "build", "out", "dist", "coverage", ".vercel",
    "Pods", "DerivedData", ".gradle", ".venv", "__pycache__",
    "test-results", "playwright-report",
)


def keep(path, project):
    """False for a path outside the project or under an excluded folder."""
    try:
        rel = Path(path).resolve().relative_to(project) if Path(path).is_absolute() else Path(path)
    except ValueError:
        return False
    return not any(p in EXCLUDE_SUBPATHS for p in rel.parts)


def git_ignored(paths, project):
    """The subset of `paths` that git ignores in `project`; empty outside a repository.

    A tracked file is never reported, even when a pattern matches it, so a file the team
    committed on purpose stays in the graph.
    """
    paths = [str(p) for p in paths]
    if not paths:
        return set()
    try:
        out = subprocess.run(["git", "-C", str(project), "check-ignore", "-z", "--stdin"],
                             input="\0".join(paths), capture_output=True, text=True)
    except OSError:
        return set()
    if out.returncode not in (0, 1):  # 128: not a repository, or git refused a path
        return set()
    return {p for p in out.stdout.split("\0") if p}


def filter_changed(paths, project):
    """(kept, dropped by the folder list, dropped as git-ignored)."""
    listed = [p for p in paths if keep(p, project)]
    ignored = git_ignored(listed, project)
    kept = [p for p in listed if p not in ignored]
    return kept, len(paths) - len(listed), len(ignored)


def top_folders(paths, project, n=5):
    """The first-level folders holding the most of `paths`, for a scan that looks too large."""
    counts = Counter()
    for p in paths:
        q = Path(p)
        try:
            rel = q.resolve().relative_to(project) if q.is_absolute() else q
        except ValueError:
            continue
        counts["/".join(rel.parts[:2]) if len(rel.parts) > 2 else (rel.parts[0] if len(rel.parts) > 1 else ".")] += 1
    return counts.most_common(n)


def shrink_verdict(nodes_before, nodes_after, edges_before, edges_after,
                   old_per_file, new_per_file, gone_files):
    """Reasons to refuse an update that lost more of the graph than the change explains.

    `old_per_file` / `new_per_file`: node counts per re-extracted source file, before and
    after. `gone_files`: files deleted or no longer on disk (their nodes are meant to go).
    Returns (reasons, emptied files); no reasons means the update may be written.
    """
    gone = set(gone_files)
    reextracted = [f for f, n in old_per_file.items() if n and f not in gone]
    emptied = sorted(f for f in reextracted if not new_per_file.get(f))
    expected = sum(n for f, n in old_per_file.items() if f in gone)
    unexplained = (nodes_before - nodes_after) - expected
    reasons = []
    if emptied and len(emptied) > max(2, len(reextracted) // 10):
        reasons.append(f"{len(emptied)} of {len(reextracted)} changed files had nodes before and "
                       "gave none now (the extractor did not read them)")
    if nodes_before and unexplained > nodes_before // 10:
        reasons.append(f"the graph went from {nodes_before} to {nodes_after} nodes; deleted files "
                       f"explain {expected} of the {nodes_before - nodes_after} lost")
    if not gone and edges_before and edges_after < edges_before * 0.7:
        reasons.append(f"the graph went from {edges_before} to {edges_after} edges with no file deleted")
    return reasons, emptied
