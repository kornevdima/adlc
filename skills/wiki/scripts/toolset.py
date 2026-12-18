#!/usr/bin/env python3
"""Read, check and propose the vault's Toolset block (skills/wiki/references/toolset.md).

    python3 toolset.py --vault . show      # the resolved choices, one key=value per line
    python3 toolset.py --vault . check     # is each chosen tool installed on this machine
    python3 toolset.py --vault . detect    # propose a Toolset block from what the machine has
    python3 toolset.py --vault . show --key code-nav   # one value (for shell tests)
    python3 toolset.py --vault . code-wiki <service>   # where that service's code wiki lives
    python3 toolset.py --vault . hint                  # how to work with the wiki and search here (session start, packets)
    python3 toolset.py --vault . wiki-block [service]  # the plugin's section for AGENTS.md; --write puts it in the file
    python3 toolset.py --vault . allow                 # the permission lines the chosen tools need; which are missing
    python3 toolset.py --vault . survey <service>      # the service's file types against what Semble indexes

The block lives in the vault's AGENTS.md, beside `Mode:` and `Concerns:`:

    Toolset:
      reader: wiki-renderer
      code-nav: semble, serena        # graphify | semble | serena | idea | none
      design: impeccable, taste-skill
      design-system: ~/work/design-system
      layout: worktrees               # symlinks | worktrees
      engineering: ub-mode            # ub-mode | none
      cost: tokeneconomizer           # tokeneconomizer | none

The one-line form `Toolset: reader=wiki-renderer; code-nav=semble,serena` is read too.
A missing key takes its default; a missing block takes every default (the pre-1.1.0
behaviour: Obsidian, graphify when a graph exists, no design tool; services symlinked in,
no engineering method, no cost plugin).

`show` prints `key=value` lines plus `source=block|default` (exit 0; exit 1 when AGENTS.md
has no block, after printing the defaults). `check` prints one `ok|missing  tool  hint` line
per chosen tool (exit 0 all present, 1 something missing). `detect` prints a block (exit 0).
`code-wiki` prints the path of one service's code wiki for the vault's layout (exit 0).
`hint` prints a few lines: which skill does which wiki job, and how to search with the
chosen tools (exit 0, also without a block; nothing outside a vault; `--hook SubagentStart`
wraps it in the hook JSON that adds it to a starting worker's context). `wiki-block` prints the section the plugin
owns in an AGENTS.md, between `<!-- adlc:begin wiki -->` and `<!-- adlc:end wiki -->`;
with `--write` it replaces what is between the markers in the vault's AGENTS.md (or the
service's, when a service is named) and appends the block when the file has none. Text
outside the markers is the team's and is never touched; `--check` writes nothing and exits 1
when the section is missing or differs from what the block would give. `allow` prints one
`present|missing  rule` line per permission rule the toolset needs, read against
`.claude/settings.json` (exit 1 when one is missing). `survey` counts the service's files
by extension and marks each as Semble code, docs, config or not indexed.
Exit 2 on bad input. Standard library only; reads `~/.claude.json` for MCP server *names*
only and never prints a server's env or args; writes only with `wiki-block --write`.
"""
import argparse
import glob
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

KEYS = ("reader", "code-nav", "design", "design-system", "layout", "engineering", "cost")
OPTIONS = {
    "reader": {"obsidian", "wiki-renderer", "none"},
    "code-nav": {"graphify", "semble", "serena", "idea", "none"},
    "design": {"impeccable", "taste-skill", "none"},
    "layout": {"symlinks", "worktrees"},
    "engineering": {"ub-mode", "none"},
    "cost": {"tokeneconomizer", "none"},
}
# single-valued keys added in 1.2.0, with their defaults
SINGLE = {"layout": "symlinks", "engineering": "none", "cost": "none"}
UB_TOOLS = ("crapper", "dryer", "mutator")
MULTI = {"code-nav", "design"}
BLOCK_KEY = re.compile(r"^\s{2,}([a-z-]+)\s*:\s*(.*?)\s*$")
ONE_LINE = re.compile(r"^Toolset:\s*(\S.*)$")


def parse_block(text):
    """Return ({key: raw value}, found) from an AGENTS.md text. Unknown keys are kept."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        m = ONE_LINE.match(line)
        if m:
            values = {}
            for part in m.group(1).split(";"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    values[k.strip()] = v.strip()
            return values, True
        if line.strip() == "Toolset:":
            values = {}
            for nxt in lines[i + 1:]:
                bm = BLOCK_KEY.match(nxt)
                if not bm:
                    break
                values[bm.group(1)] = bm.group(2)
            return values, True
    return {}, False


def split_values(raw):
    return [v.strip() for v in raw.split(",") if v.strip()]


def resolve(values, vault):
    """Apply defaults and normalise. Returns ({key: value-or-list}, warnings)."""
    out, warnings = {}, []
    for k in values:
        if k not in KEYS:
            warnings.append(f"unknown key `{k}` ignored (known: {', '.join(KEYS)})")
    reader = values.get("reader", "obsidian").strip().lower() or "obsidian"
    if reader not in OPTIONS["reader"]:
        warnings.append(f"reader `{reader}` is not one of {sorted(OPTIONS['reader'])}; using obsidian")
        reader = "obsidian"
    out["reader"] = reader

    if "code-nav" in values:
        nav = [v.lower() for v in split_values(values["code-nav"])] or ["none"]
    else:
        has_graph = any(vault.glob("**/graphify-out/graph.json")) if vault.exists() else False
        nav = ["graphify"] if has_graph else ["none"]
    bad = [v for v in nav if v not in OPTIONS["code-nav"]]
    for v in bad:
        warnings.append(f"code-nav `{v}` is not one of {sorted(OPTIONS['code-nav'])}; dropped")
    nav = [v for v in nav if v not in bad] or ["none"]
    if "none" in nav and len(nav) > 1:
        nav = [v for v in nav if v != "none"]
    out["code-nav"] = nav

    design = [v.lower() for v in split_values(values.get("design", "none"))] or ["none"]
    bad = [v for v in design if v not in OPTIONS["design"]]
    for v in bad:
        warnings.append(f"design `{v}` is not one of {sorted(OPTIONS['design'])}; dropped")
    design = [v for v in design if v not in bad] or ["none"]
    if "none" in design and len(design) > 1:
        design = [v for v in design if v != "none"]
    out["design"] = design

    ds = values.get("design-system", "none").strip() or "none"
    out["design-system"] = ds if ds.lower() == "none" else os.path.expanduser(ds)

    for key, default in SINGLE.items():
        v = values.get(key, default).strip().lower() or default
        if v not in OPTIONS[key]:
            warnings.append(f"{key} `{v}` is not one of {sorted(OPTIONS[key])}; using {default}")
            v = default
        out[key] = v
    return out, warnings


def code_wiki_path(res, vault, service):
    """The folder of one service's code wiki: inside the checkout (symlinks) or on the main branch (worktrees)."""
    if res.get("layout") == "worktrees":
        return vault / "service-wikis" / service
    return vault / "services" / service / "wiki"


def load(vault):
    agents = vault / "AGENTS.md"
    if not agents.is_file():
        return None, {}, False
    values, found = parse_block(agents.read_text(encoding="utf-8", errors="replace"))
    return agents, values, found


# ── availability checks ───────────────────────────────────────────────────────

def home():
    return pathlib.Path(os.path.expanduser("~"))


def mcp_server_names():
    """Names of MCP servers configured for Claude Code at user or any project scope."""
    names = set()
    cfg = home() / ".claude.json"
    if cfg.is_file():
        try:
            d = json.loads(cfg.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            d = {}
        names.update((d.get("mcpServers") or {}).keys())
        for proj in (d.get("projects") or {}).values():
            names.update(((proj or {}).get("mcpServers") or {}).keys())
    return names


def project_mcp_names(vault):
    names = set()
    f = vault / ".mcp.json"
    if f.is_file():
        try:
            names.update((json.loads(f.read_text(encoding="utf-8")).get("mcpServers") or {}).keys())
        except (OSError, ValueError):
            pass
    return names


def mcp_server_entry(name, vault):
    """The config dict of one MCP server (project .mcp.json first, then ~/.claude.json), or None."""
    f = vault / ".mcp.json"
    if f.is_file():
        try:
            e = (json.loads(f.read_text(encoding="utf-8")).get("mcpServers") or {}).get(name)
            if e:
                return e
        except (OSError, ValueError):
            pass
    cfg = home() / ".claude.json"
    if cfg.is_file():
        try:
            d = json.loads(cfg.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        for proj in (d.get("projects") or {}).values():
            e = ((proj or {}).get("mcpServers") or {}).get(name)
            if e:
                return e
        return (d.get("mcpServers") or {}).get(name)
    return None


def idea_server_answers(url, timeout=3.0):
    """POST an MCP initialize to the IDE server; True when a JSON-RPC result with serverInfo comes back."""
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                          "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                                     "clientInfo": {"name": "adlc-toolset-check", "version": "1"}}}).encode()
    req = urllib.request.Request(url, data=payload, method="POST",
                                 headers={"Content-Type": "application/json",
                                          "Accept": "application/json, text/event-stream"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(20000).decode("utf-8", errors="replace")
    except (urllib.error.URLError, OSError, ValueError):
        return False, ""
    m = re.search(r'"serverInfo"\s*:\s*\{[^}]*"name"\s*:\s*"([^"]+)"[^}]*?"version"\s*:\s*"([^"]+)"', body)
    return True, (f"{m.group(1)} {m.group(2)}" if m else "answered")


def plugin_present(marketplace, plugin, probe):
    pattern = str(home() / ".claude" / "plugins" / "cache" / marketplace / plugin / "*" / probe)
    return bool(glob.glob(pattern))


def graphify_python(vault):
    """A Python that imports graphify: the pin under any graphify-out/, else PATH candidates."""
    cands = []
    for pin in vault.glob("**/graphify-out/.graphify_python"):
        try:
            cands.append(pin.read_text(encoding="utf-8").strip())
        except OSError:
            pass
    cands += ["python3.13", "python3.12", "python3.11", "python3.10", "python3"]
    for c in cands:
        exe = c if os.path.isabs(c) else shutil.which(c)
        if not exe:
            continue
        try:
            r = subprocess.run([exe, "-c", "import graphify"], capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.returncode == 0:
            return exe
    return None


def check_tool(name, vault):
    """(ok, detail, hint) for one tool name."""
    mcp = mcp_server_names() | project_mcp_names(vault)
    if name == "obsidian":
        found = (pathlib.Path("/Applications/Obsidian.app").exists() or shutil.which("obsidian")
                 or (home() / ".local/share/flatpak/exports/bin/md.obsidian.Obsidian").exists()
                 or pathlib.Path("/var/lib/flatpak/exports/bin/md.obsidian.Obsidian").exists())
        return bool(found), "Obsidian app", "install from https://obsidian.md/download, or set reader: none"
    if name == "wiki-renderer":
        found = shutil.which("wiki-renderer") or (home() / ".wiki-renderer").is_dir()
        return bool(found), "wiki-renderer CLI", "curl -fsSL https://raw.githubusercontent.com/kornevdima/wiki-renderer/main/install.sh | sh"
    if name == "graphify":
        py = graphify_python(vault)
        return bool(py), f"graphify in {py}" if py else "no Python imports graphify", "bash <plugin>/bin/setup-graphify.sh <project>"
    if name == "semble":
        cli = shutil.which("semble") or shutil.which("uvx")
        return ("semble" in mcp and bool(cli)), (
            f"MCP server {'configured' if 'semble' in mcp else 'missing'}, CLI {'semble' if shutil.which('semble') else ('uvx' if shutil.which('uvx') else 'missing')}"
        ), 'claude mcp add -s user semble -- uvx --from "semble[mcp]==0.7.0" semble'
    if name == "serena":
        cli = shutil.which("serena")
        return ("serena" in mcp and bool(cli)), (
            f"MCP server {'configured' if 'serena' in mcp else 'missing'}, CLI {'on PATH' if cli else 'missing'}"
        ), "install Serena (https://github.com/oraios/serena), then: claude mcp add -s user serena -- serena start-mcp-server --context=claude-code --project-from-cwd"
    if name == "idea":
        hint = ("IntelliJ 2025.2+: Settings | Tools | MCP Server | Auto-Configure for Claude Code, then keep the IDE running "
                "with the project open (or: claude mcp add --transport http -s user idea http://127.0.0.1:<port>/stream)")
        entry = mcp_server_entry("idea", vault)
        if not entry:
            return False, "MCP server `idea` not configured", hint
        url = entry.get("url") or ""
        if not url:
            return True, "MCP server configured (stdio); IDE reachability not checked", ""
        up, info = idea_server_answers(url)
        if up:
            return True, f"MCP server configured, IDE answering ({info})", ""
        return False, f"MCP server configured at {url}, but the IDE is not answering", "start IntelliJ with the project open; the IDE server runs only while the IDE does"
    if name == "impeccable":
        ok = plugin_present("impeccable", "impeccable", "skills/impeccable/scripts/impeccable")
        return ok, "impeccable plugin", "claude plugin marketplace add pbakaus/impeccable && claude plugin install impeccable@impeccable"
    if name == "ub-mode":
        skill = (vault / ".claude" / "skills" / "ub-mode" / "SKILL.md").is_file()
        tools = [t for t in UB_TOOLS if (vault / "tools" / t / ".venv").is_dir()]
        detail = f"skill {'present' if skill else 'missing'}, tools {', '.join(tools) or 'none'} of {', '.join(UB_TOOLS)}"
        return skill and len(tools) == len(UB_TOOLS), detail, "sh <plugin>/bin/setup-ub-mode.sh <vault>"
    if name == "tokeneconomizer":
        ok = plugin_present("tokeneconomizer", "tokeneconomizer", "hooks")
        return ok, "TokenEconomizer plugin", ("git clone https://github.com/microsoft/TokenEconomizer && "
                                              "claude plugin marketplace add \"$PWD/TokenEconomizer\" && "
                                              "claude plugin install tokeneconomizer@tokeneconomizer")
    if name == "taste-skill":
        ok = plugin_present("taste-skill", "taste-skill", "skills/taste-skill/SKILL.md")
        return ok, "taste-skill plugin", "claude plugin marketplace add leonxlnx/taste-skill && claude plugin install taste-skill@taste-skill"
    return False, "unknown tool", ""


def check_layout(layout, vault):
    """(ok, detail, hint) for the layout: worktrees needs services/ ignored on the main branch."""
    if layout != "worktrees":
        return True, "services/ holds symlinks to separate checkouts", ""
    gi = vault / ".gitignore"
    lines = gi.read_text(encoding="utf-8", errors="replace").split("\n") if gi.is_file() else []
    ignored = any(line.strip() in ("/services/", "services/", "/services") for line in lines)
    if not ignored:
        return False, ".gitignore does not ignore /services/", "sh <plugin>/bin/add-service-worktree.sh <vault> <service>"
    services = vault / "services"
    trees = sorted(p.name for p in services.glob("*") if (p / ".git").is_file()) if services.is_dir() else []
    return True, f"/services/ ignored; worktrees: {', '.join(trees) or 'none yet'}", ""


def detect_layout(vault):
    services = vault / "services"
    if services.is_dir() and any((p / ".git").is_file() for p in services.glob("*")):
        return "worktrees"
    return "symlinks"


def check_design_system(path):
    p = pathlib.Path(path)
    if not p.is_dir():
        return False, f"{path} is not a folder", "set design-system to the folder holding DESIGN.md or the brand book, or none"
    markers = [m for m in ("DESIGN.md", "tokens.json", "project/tokens.json", "AGENTS.md", "README.md") if (p / m).exists()]
    if "DESIGN.md" in markers or "tokens.json" in markers or "project/tokens.json" in markers:
        return True, f"{path} ({', '.join(markers)})", ""
    return False, f"{path} has no DESIGN.md or tokens file ({', '.join(markers) or 'empty'})", "run `impeccable document` in that repo, or point at the folder that has them"


def detect(vault):
    """Propose a block from what the machine has."""
    reader = "obsidian" if check_tool("obsidian", vault)[0] else ("wiki-renderer" if check_tool("wiki-renderer", vault)[0] else "none")
    if check_tool("wiki-renderer", vault)[0] and reader == "obsidian":
        reader = "wiki-renderer"  # a renderer install is a deliberate choice; Obsidian is often just present
    nav = [t for t in ("semble", "serena", "idea") if check_tool(t, vault)[0]]
    if not nav and check_tool("graphify", vault)[0]:
        nav = ["graphify"]
    design = [t for t in ("impeccable", "taste-skill") if check_tool(t, vault)[0]]
    return {"reader": reader, "code-nav": nav or ["none"], "design": design or ["none"], "design-system": "none",
            "layout": detect_layout(vault),
            "engineering": "ub-mode" if check_tool("ub-mode", vault)[0] else "none",
            "cost": "tokeneconomizer" if check_tool("tokeneconomizer", vault)[0] else "none"}


# ── the wiki section, the hint, the allow lines, the survey ────────────────────

BEGIN = "<!-- adlc:begin wiki -->"
END = "<!-- adlc:end wiki -->"
# job -> skill; the one table every session and worker reads
WIKI_SKILLS = (
    ("Find a page, a prior record, or whether something already has a page", "`wiki-query`, mode `locate`"),
    ("Answer a question from the wiki or the code", "`wiki-query`"),
    ("Write or edit a page: links, frontmatter, callouts, embeds", "`obsidian-markdown`, and the Filing conventions table"),
    ("Write for a person: a story's wording, a help page, a report", "`technical-writer`"),
    ("Add a source document", "`wiki-ingest`"),
    ("Keep an answer or a decision from the chat", "`save`"),
    ("Check the wiki's health", "`wiki-lint`"),
    ("Close a session", "`wrap-up`"),
)
ALLOW = {
    "skills": ["Skill(adlc:wiki-query)", "Skill(adlc:obsidian-markdown)", "Skill(adlc:technical-writer)"],
    "semble": ["mcp__semble__search", "mcp__semble__find_related"],
    "serena": ["mcp__serena__initial_instructions", "mcp__serena__serena_repl"],
    "idea": ["mcp__idea__search_symbol", "mcp__idea__get_symbol_info", "mcp__idea__analyze_calls",
             "mcp__idea__read_file", "mcp__idea__search_text", "mcp__idea__search_regex",
             "mcp__idea__search_file", "mcp__idea__get_file_problems", "mcp__idea__lint_files"],
    "impeccable": ["Bash(*/skills/impeccable/scripts/impeccable *)", "Task(feature-designer)"],
    "ub-mode": ["Bash(sh scripts/tool.sh *)", "Bash(sh ../../scripts/tool.sh *)"],
    "worktrees": ["Bash(git worktree list:*)", "Bash(git -C services/*)"],
}
SURVEY_SKIP = {".git", "node_modules", "dist", "build", "out", "coverage", ".next", "Pods", "graphify-out",
               ".venv", "__pycache__", "vendor", "target"}


def search_lines(res):
    """How to search with the chosen code-nav tools, one line per tool."""
    nav, lines = res["code-nav"], []
    if "semble" in nav:
        lines.append("Semble finds by meaning: wiki pages with `content=\"docs\"` over the wiki folders "
                     "(this is what `wiki-query locate` runs), code with `content=\"code\"` on the service checkout. "
                     "Go to the returned file and line; do not grep for the same thing again.")
    if "serena" in nav:
        lines.append("Serena reads and edits code by symbol (overview, body, references) in the languages its "
                     "language server covers; call `initial_instructions` once per session.")
    if "idea" in nav:
        lines.append("The JetBrains IDE server answers from the IDE's index (symbols, signatures, callers, "
                     "inspections); it needs the IDE running and the `projectPath` on every call.")
    if "graphify" in nav:
        lines.append("The code graph (`graphify-out/`) answers what calls what: `graphify-query`, `graphify-path`, "
                     "`graphify-explain`.")
    lines.append("Grep is for every occurrence of a literal (a count, all callers of one name)"
                 + (", and for finding when no tool above is chosen." if nav == ["none"] else ", never for finding a page or a symbol."))
    return lines


def hint_text(res, found):
    out = ["WIKI_TOOLSET: this project keeps its knowledge in a Markdown wiki. Use the plugin's skills for every "
           "wiki task; do not invent an approach."]
    out += [f"- {job}: {skill}" for job, skill in WIKI_SKILLS[:4]]
    out.append(f"Search (code-nav: {', '.join(res['code-nav'])}{'' if found else ', defaults: no Toolset block'}):")
    out += [f"- {l}" for l in search_lines(res)]
    out.append("Project rules: `.agents/rules/_index.md`; open a rule when its scope matches the files you touch.")
    return "\n".join(out)


def wiki_block(res, vault, service=None):
    """The section the plugin owns in an AGENTS.md, markers included."""
    if service:
        wiki = code_wiki_path(res, vault, service)
        try:
            shown = os.path.relpath(wiki, vault / "services" / service)
        except ValueError:
            shown = wiki.as_posix()
        where = (f"This service's documentation is its code wiki, `{shown}` from this folder. "
                 "The product wiki (requirements, stories, decisions) is `wiki/` at the vault root.")
    else:
        code = "`service-wikis/<service>/`" if res["layout"] == "worktrees" else "`services/<service>/wiki/`"
        where = (f"The product wiki is `wiki/`; each service's code wiki is {code}. "
                 "`wiki/hot.md` is the recent context, `wiki/index.md` the catalogue.")
    lines = [BEGIN,
             "<!-- Written by the adlc plugin (`toolset.py wiki-block --write`, run by `/project-profile` and the wiki "
             "scaffold). Edit outside these markers; what is inside is replaced on the next run. -->",
             "## Working with the wiki", "",
             where, "",
             "Use the plugin's skills for every wiki task. They hold the rules; do not invent an approach from this file.",
             "", "| To do this | Use |", "|---|---|"]
    lines += [f"| {job} | {skill} |" for job, skill in WIKI_SKILLS]
    lines += ["", f"Searching here (`code-nav: {', '.join(res['code-nav'])}`):", ""]
    lines += [f"- {l}" for l in search_lines(res)]
    lines += ["", "Project rules live in `.agents/rules/`, one rule per file, listed in `.agents/rules/_index.md`. "
              "Open a rule when its scope matches the files you touch.", END]
    return "\n".join(lines)


def write_block(path, block):
    """Replace the marked section in `path`, or append it. Returns 'replaced', 'appended' or 'unchanged'."""
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if BEGIN in text and END in text and text.index(BEGIN) < text.index(END):
        new = text[:text.index(BEGIN)] + block + text[text.index(END) + len(END):]
        action = "replaced"
    else:
        new = (text.rstrip("\n") + "\n\n" if text.strip() else "") + block + "\n"
        action = "appended"
    if new == text:
        return "unchanged"
    path.write_text(new, encoding="utf-8")
    return action


def allow_rules(res):
    rules = list(ALLOW["skills"])
    for tool in res["code-nav"]:
        rules += ALLOW.get(tool, [])
    if "impeccable" in res["design"]:
        rules += ALLOW["impeccable"]
    if res["engineering"] == "ub-mode":
        rules += ALLOW["ub-mode"]
    if res["layout"] == "worktrees":
        rules += ALLOW["worktrees"]
    return rules


def settings_allow(vault):
    """The allow list of the vault's .claude/settings.json; None when the file is absent or unreadable."""
    path = vault / ".claude" / "settings.json"
    try:
        return set(json.loads(path.read_text(encoding="utf-8")).get("permissions", {}).get("allow", []))
    except (OSError, ValueError, AttributeError):
        return None


def semble_file_types():
    """{'.ext': 'code'|'docs'|'config'} from `semble file-types`; {} when the CLI is not there."""
    exe = shutil.which("semble")
    if not exe:
        return {}
    try:
        data = json.loads(subprocess.run([exe, "file-types"], capture_output=True, text=True, timeout=30).stdout)
    except (OSError, ValueError, subprocess.SubprocessError):
        return {}
    return {ext.lower(): kind for kind, exts in data.items() if isinstance(exts, list) for ext in exts}


def survey(path):
    """Counter of file extensions under `path`: tracked files in a repository, else a walk."""
    counts = {}
    try:
        out = subprocess.run(["git", "-C", str(path), "ls-files", "-z"], capture_output=True, text=True)
        files = [f for f in out.stdout.split("\0") if f] if out.returncode == 0 else None
    except OSError:
        files = None
    if files is None:
        files = [str(p.relative_to(path)) for p in path.rglob("*")
                 if p.is_file() and not SURVEY_SKIP & set(p.relative_to(path).parts)]
    for f in files:
        if SURVEY_SKIP & set(pathlib.PurePosixPath(f).parts):
            continue
        ext = pathlib.PurePosixPath(f).suffix.lower() or "(none)"
        counts[ext] = counts.get(ext, 0) + 1
    return counts


def fmt_block(res):
    lines = ["Toolset:", f"  reader: {res['reader']}", f"  code-nav: {', '.join(res['code-nav'])}",
             f"  design: {', '.join(res['design'])}", f"  design-system: {res['design-system']}"]
    lines += [f"  {k}: {res[k]}" for k in SINGLE]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Read, check or propose the vault's Toolset block.")
    ap.add_argument("--vault", default=".", help="vault root (the directory holding AGENTS.md and wiki/)")
    ap.add_argument("command", choices=["show", "check", "detect", "code-wiki", "hint", "wiki-block", "allow", "survey"])
    ap.add_argument("service", nargs="?", help="code-wiki, wiki-block, survey: the service name (survey also takes a path)")
    ap.add_argument("--key", choices=KEYS, help="show: print one value only")
    ap.add_argument("--write", action="store_true", help="wiki-block: write the section into AGENTS.md")
    ap.add_argument("--check", action="store_true",
                    help="wiki-block: exit 1 when the section in AGENTS.md is missing or out of date; writes nothing")
    ap.add_argument("--hook", choices=["SubagentStart"],
                    help="hint: print the hook JSON that adds the text to a starting subagent's context")
    args = ap.parse_args()
    vault = pathlib.Path(args.vault).resolve()
    if not vault.is_dir():
        print(f"error: {vault} is not a directory", file=sys.stderr)
        return 2

    if args.command == "detect":
        res = detect(vault)
        print(fmt_block(res))
        print("# proposed from this machine; set design-system to your design system's folder, or leave none", file=sys.stderr)
        return 0

    agents, values, found = load(vault)
    res, warnings = resolve(values, vault)
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)

    if args.command == "code-wiki":
        if not args.service:
            print("error: code-wiki needs a service name", file=sys.stderr)
            return 2
        print(code_wiki_path(res, vault, args.service).as_posix())
        return 0

    if args.command == "hint":
        if not (vault / "wiki").is_dir():
            return 0  # not a vault: say nothing at session start
        text = hint_text(res, found)
        if args.hook:
            text = json.dumps({"hookSpecificOutput": {"hookEventName": args.hook, "additionalContext": text}})
        print(text)
        return 0

    if args.command == "wiki-block":
        block = wiki_block(res, vault, args.service)
        target = (vault / "services" / args.service if args.service else vault) / "AGENTS.md"
        if args.check:
            text = target.read_text(encoding="utf-8") if target.is_file() else ""
            state = "current" if block in text else ("out of date" if BEGIN in text else "missing")
            print(f"{state}: the plugin's wiki section in {target}")
            return 0 if state == "current" else 1
        if not args.write:
            print(block)
            return 0
        if not target.parent.is_dir():
            print(f"error: {target.parent} is not a directory", file=sys.stderr)
            return 2
        print(f"{write_block(target, block)}: {target}")
        return 0

    if args.command == "allow":
        have = settings_allow(vault)
        missing = 0
        for rule in allow_rules(res):
            there = have is not None and rule in have
            missing += 0 if there else 1
            print(f"{'present' if there else 'missing'}  {rule}")
        if have is None:
            print("note: no readable .claude/settings.json in the vault; every rule is listed as missing "
                  "(permissions.md has the template)", file=sys.stderr)
        return 1 if missing else 0

    if args.command == "survey":
        if not args.service:
            print("error: survey needs a service name or a path", file=sys.stderr)
            return 2
        path = pathlib.Path(args.service).expanduser()
        path = path if path.is_dir() else vault / "services" / args.service
        if not path.is_dir():
            print(f"error: no folder for `{args.service}`", file=sys.stderr)
            return 2
        counts, kinds = survey(path.resolve()), semble_file_types()
        if not kinds:
            print("note: the semble CLI is not on PATH; the Semble column is empty", file=sys.stderr)
        for ext, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:25]:
            kind = kinds.get(ext, "not indexed") if kinds else ""
            print(f"{n:6d}  {ext:<12} {kind}")
        return 0

    if args.command == "show":
        if args.key:
            v = res[args.key]
            print(", ".join(v) if isinstance(v, list) else v)
        else:
            for k in KEYS:
                v = res[k]
                print(f"{k}={', '.join(v) if isinstance(v, list) else v}")
            print(f"source={'block' if found else 'default'}")
        if not found:
            where = agents if agents else vault / "AGENTS.md"
            print(f"note: no Toolset block in {where}; defaults shown (toolset.md § The block)", file=sys.stderr)
            return 1
        return 0

    # check
    missing = 0
    tools = ([res["reader"]] if res["reader"] != "none" else []) + \
            [t for t in res["code-nav"] if t != "none"] + [t for t in res["design"] if t != "none"] + \
            [res[k] for k in ("engineering", "cost") if res[k] != "none"]
    for t in tools:
        ok, detail, hint = check_tool(t, vault)
        print(f"{'ok     ' if ok else 'missing'}  {t:<15} {detail}" + ("" if ok else f"  -> {hint}"))
        missing += 0 if ok else 1
    ok, detail, hint = check_layout(res["layout"], vault)
    print(f"{'ok     ' if ok else 'missing'}  {'layout':<15} {res['layout']}: {detail}" + ("" if ok else f"  -> {hint}"))
    missing += 0 if ok else 1
    if res["design-system"] != "none":
        ok, detail, hint = check_design_system(res["design-system"])
        print(f"{'ok     ' if ok else 'missing'}  {'design-system':<15} {detail}" + ("" if ok else f"  -> {hint}"))
        missing += 0 if ok else 1
    elif res["design"] != ["none"]:
        print("note     design-system none: the designer works from the service's own DESIGN.md or asks for one")
    if not tools and res["design-system"] == "none":
        print("nothing to check: every slot is none")
    if not found:
        print("note: no Toolset block; checked the defaults", file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
