#!/usr/bin/env python3
"""Check the size budgets and the visibility of the plugin's prompts. Run at release.

    python3 adlc/checks/budgets.py            # exit 1 when anything is over or out of place

What it holds:
- a worker definition is at most 6 KB;
- a skill's SKILL.md is at most 12 KB and under 500 lines, and so is a file beside it;
- the vault's AGENTS.md template is at most 8 KB;
- the menu is exactly the twelve operator skills: every other skill says `user-invocable: false`;
- a skill's folder and its `name:` agree.
Standard library only; writes nothing.
"""
import os
import re
import sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KB = 1024
WORKER, SKILL, SKILL_LINES, VAULT_RULES = 6 * KB, 12 * KB, 500, 8 * KB
OPERATOR = ("init", "discover", "deliver", "assist", "ask", "write", "research", "close", "export", "govern",
            "check", "help")


def frontmatter(text):
    out = {}
    if text.startswith("---\n"):
        for line in text.split("\n---", 1)[0].splitlines()[1:]:
            m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check(plugin=PLUGIN):
    """(findings, rows): what is wrong, and every file with its size and budget."""
    findings, rows = [], []

    def size(path, budget, lines=None):
        text = read(path)
        used = len(text.encode("utf-8"))
        rel = os.path.relpath(path, plugin)
        rows.append((rel, used, budget))
        if used > budget:
            findings.append(f"{rel}: {used} bytes, the budget is {budget}")
        if lines and len(text.splitlines()) >= lines:
            findings.append(f"{rel}: {len(text.splitlines())} lines, the limit is under {lines}")
        return text

    agents = os.path.join(plugin, "agents")
    for name in sorted(os.listdir(agents)):
        if name.endswith(".md"):
            text = size(os.path.join(agents, name), WORKER)
            if frontmatter(text).get("name") != name[:-3]:
                findings.append(f"agents/{name}: `name:` is not {name[:-3]}")
    skills = os.path.join(plugin, "skills")
    menu = []
    for name in sorted(os.listdir(skills)):
        folder = os.path.join(skills, name)
        main = os.path.join(folder, "SKILL.md")
        if not os.path.isdir(folder):
            continue
        if not os.path.isfile(main):
            findings.append(f"skills/{name}/: no SKILL.md")
            continue
        fm = frontmatter(size(main, SKILL, SKILL_LINES))
        if fm.get("name") != name:
            findings.append(f"skills/{name}/SKILL.md: `name:` is not {name}")
        if not fm.get("description"):
            findings.append(f"skills/{name}/SKILL.md: no description")
        hidden = fm.get("user-invocable") == "false"
        if not hidden:
            menu.append(name)
        if name in OPERATOR and hidden:
            findings.append(f"skills/{name}/SKILL.md: an operator skill is hidden from the menu")
        if name not in OPERATOR and not hidden:
            findings.append(f"skills/{name}/SKILL.md: not one of the twelve operator skills, and not marked `user-invocable: false`")
        for extra in sorted(os.listdir(folder)):
            if extra.endswith(".md") and extra != "SKILL.md":
                size(os.path.join(folder, extra), SKILL, SKILL_LINES)
    for name in OPERATOR:
        if name not in menu:
            findings.append(f"skills/{name}/: the operator skill is missing")
    template = os.path.join(plugin, "templates", "AGENTS.md")
    if os.path.isfile(template):
        size(template, VAULT_RULES)
    else:
        findings.append("templates/AGENTS.md: missing")
    return findings, rows


def main():
    findings, rows = check()
    for rel, used, budget in rows:
        print(f"{used:>6} / {budget:<6} {rel}")
    for f in findings:
        print(f"OVER  {f}")
    print(f"{len(rows)} file(s), {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
