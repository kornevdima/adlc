"""`adlc init`: the `.adlc/` folder, the ignore line, the git attributes, an empty profile and the wiki tree."""
import os

from . import profile, vault
from .out import Out
from .vault import AdlcError


def _ignore(root):
    """Add the ignore line for `.adlc/local/` unless a line already covers it."""
    path = os.path.join(root, ".gitignore")
    text = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            text = f.read()
    lines = [line.strip() for line in text.splitlines()]
    whole = [line for line in lines if line.strip("/") == ".adlc"]
    if whole:  # that would also hide the committed profile and workflows
        raise AdlcError(".gitignore ignores all of .adlc/, which hides the committed profile: "
                        f"replace `{whole[0]}` with `{vault.IGNORE_LINE}`")
    if any(line.strip("/") == ".adlc/local" for line in lines):
        return False
    with open(path, "a", encoding="utf-8") as f:
        f.write(("" if not text or text.endswith("\n") else "\n") + vault.IGNORE_LINE + "\n")
    return True


def _attributes(root):
    """Add the git attribute lines that are missing; the ones added, in order."""
    path = os.path.join(root, ".gitattributes")
    text = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            text = f.read()
    have = {" ".join(line.split()) for line in text.splitlines()}
    missing = [line for line in vault.ATTRIBUTE_LINES if line not in have]
    if missing:
        with open(path, "a", encoding="utf-8") as f:
            f.write(("" if not text or text.endswith("\n") else "\n") + "\n".join(missing) + "\n")
    return missing


def cmd_init(a):
    root = os.path.realpath(a.vault or os.getcwd())
    if not os.path.isdir(root):
        raise AdlcError(f"no such folder: {root}")
    v = vault.Vault(root)
    created, kept = [], []

    def folder(path, keep_file=False):
        if os.path.isdir(path):
            kept.append(v.rel(path) + "/")
        else:
            os.makedirs(path)
            created.append(v.rel(path) + "/")
        if keep_file and not os.listdir(path):
            open(os.path.join(path, ".gitkeep"), "w").close()  # git does not track an empty folder

    folder(v.adlc)
    folder(v.workflows, keep_file=True)
    folder(v.local)
    for name in vault.LOCAL_DIRS:
        folder(os.path.join(v.local, name))
    if not a.no_wiki:
        for name in vault.WIKI_DIRS:
            folder(os.path.join(v.wiki, name), keep_file=True)
    if os.path.exists(v.profile):
        kept.append(v.rel(v.profile))
    else:
        vault.write_json(v.profile, profile.empty(a.project or os.path.basename(root)))
        created.append(v.rel(v.profile))
    if _ignore(root):
        created.append(f".gitignore line {vault.IGNORE_LINE}")
    else:
        kept.append(f".gitignore line {vault.IGNORE_LINE}")
    added = _attributes(root)
    created.extend(f".gitattributes line {line}" for line in added)
    kept.extend(f".gitattributes line {line}" for line in vault.ATTRIBUTE_LINES if line not in added)
    lines = [f"created {c}" for c in created]
    lines.append(f"{len(created)} created, {len(kept)} already there, in {root}")
    if v.rel(v.profile) in created:
        lines.append("next: `adlc profile set ...` for each field, `adlc profile verify-gates`, then `adlc ready --epic <id>`")
    return Out(0, {"vault": root, "created": created, "kept": kept}, lines)


def register(sub, common):
    p = sub.add_parser("init", parents=[common],
                       help="create .adlc/, the ignore line, an empty profile and the wiki tree")
    p.add_argument("--project", help="the project's name in the profile (default: the folder's name)")
    p.add_argument("--no-wiki", action="store_true", help="leave the wiki/ tree alone")
    p.set_defaults(run_bare=cmd_init)
