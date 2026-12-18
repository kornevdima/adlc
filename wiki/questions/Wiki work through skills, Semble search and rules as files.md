---
type: synthesis
title: "Wiki work through skills, Semble search and rules as files"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - wiki
  - toolset
  - workers
  - project-profile
status: resolved
related:
  - "[[Integrate the wiki toolset into the ADLC workers]]"
  - "[[Configurable toolset for reader, code navigation and design]]"
  - "[[Skills and routing]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Hooks and host adapters]]"
  - "[[Scripts]]"
---

# Wiki work through skills, Semble search and rules as files

**Opened from** the operator's review of the 1.3.1 changes on 2026-12-19: agents lose links in wiki pages because they grep; Semble and Serena are installed with the plugin but the flow never configures them; `/project-profile` should review what a project has, write its rules and configure the tools for the flow and its subagents. Three rulings followed in the same session and are recorded below.

**Outcome:** every agent finds wiki pages through one skill, every agent is told at its start which skill does which wiki job, a project's rules are files of their own, and `/project-profile` configures the chosen tools from probes it ran.

## What was wrong

- **Search was grep.** `wiki-query` located pages with `rg`, and the workers with Grep and Glob. A grep finds a word, not the page that means it, and a worker then typed a link from memory.
- **Semble and Serena were code-only, and unconfigured.** The toolset reference said `/project-profile` writes a code-navigation section into a service's `AGENTS.md`. The skill had no such step.
- **Workers could not reach the skills.** Only the design worker had the Skill tool. The rules for wiki work live in skills, so the others improvised from whatever file they had read.
- **Nothing told a session which tools the vault chose.** The session-start hook printed the hot cache only.
- **Rules had no home.** `/project-profile` created an empty rules index and pointed at a `/capture-rule` skill that does not exist; conventions went into `AGENTS.md`, which grew.

## Rulings (operator, 2026-12-19, in the session)

1. All agents use the plugin's skills to work with the wiki, because the rules are defined in the skills; `wiki-query` is the entry point for search.
2. Project rules are files, not sections: `AGENTS.md` should not grow.
3. `AGENTS.md` gets a section that explains the wiki, set apart from the team's own settings by a delimiter.

## Resolution (2026-12-19, plugin 1.3.2)

- **`wiki-query` has a `locate` mode** that finds pages and does not answer. With Semble in the toolset it runs one docs search over the product wiki and every code wiki; without it, the JSON index and Grep. It returns rows (path, type, status, why) and the rule to link a page by the filename that came back. The index formats moved to a reference file, so the skill is 297 lines where it was 332.
- **Every worker that touches the wiki** (fifteen of seventeen) carries one shared section naming the skill for each job, and the ten with an explicit tool list gained the Skill tool. The BA, spike and devops workers also gained the Semble tools.
- **`toolset.py` has four new commands:** `hint`, `wiki-block`, `allow`, `survey`. 22 tests, 7 of them new.
- **Hooks:** session start prints the hint after the hot cache; a new subagent-start hook adds it to every worker's context.
- **The plugin's section in `AGENTS.md`** sits between `<!-- adlc:begin wiki -->` and `<!-- adlc:end wiki -->`, written and replaced by `toolset.py wiki-block --write`. Text outside the markers is never touched. The wiki scaffold writes it, `/project-profile` refreshes it, and `wiki-lint` 6d reports it missing or out of date.
- **`/project-profile`** now starts with a review (directives already written and where they contradict, rule files, local workers' tool lists, the toolset's tools, permission lines, the wiki section). Interview answers and reviewed directives become one rule per file in `.agents/rules/`. The code-navigation rule is written from a file-type survey and one probe per tool, each line dated or marked not checked. It proposes the missing permission lines and local worker tool lists and writes them on accept. New modes: `tools` (configuration only) and `rule` (one rule from a sentence).
- **The loop** inlines the rules whose scope matches a story's files into the packets, and reads the code-navigation rule file where it read the `AGENTS.md` section (which still counts in a service profiled earlier).

Facts checked against the Claude Code documentation on 2026-12-19: a subagent with `Skill` in its tool list can invoke plugin skills; `Skill(adlc:wiki-query)` is the documented allow rule; session-start output reaches the model's context; the subagent-start event adds context through `additionalContext`; the plugin root variable is available in hook commands.

## Open

- **Not run in a live session.** The hooks were run by hand in a vault, and the scripts have tests. No worker has yet been dispatched with the new section, and no eval was run (the operator's word for the day). The first delivery run after the update is the field test: does a worker call `wiki-query` and report rows, and does a skill load prompt for permission.
- **Serena's project folder.** The server takes its project from the directory the session started in. From a vault root it may see the vault and not the service. The profile's probe records what it sees; whether to register the server per service is undecided.
- **Cursor and Copilot** have no subagent-start event; their hook files are unchanged, and the dispatcher carries the hint in the packet there.
- **A wildcard allow rule for every plugin skill** is not documented, so the permission profile lists the three skills by name.
- **Rules are delivered, not enforced.** Nothing checks that an agent read a rule.
- **Migration of existing vaults:** run `/project-profile tools` at the vault root, then per service. A vault's own `AGENTS.md` gains the marked section; nothing else in it changes.
