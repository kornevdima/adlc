---
type: synthesis
title: "ADLC v3 spec - plugin structure, skills, workers and hooks"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - specification
  - plugin-structure
  - workers
  - hooks
status: draft
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[ADLC v3 spec - workflows]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[Skills and routing]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Scripts]]"
  - "[[Hooks and host adapters]]"
  - "[[Shared references]]"
sources:
  - "[[claude-code-plugin-components-and-skill-visibility]]"
  - "[[cca-professional-practitioner-guide]]"
  - "[[github-gh-aw-repository-knowledge-layout]]"
---

# ADLC v3 spec - plugin structure, skills, workers and hooks

**What this page is.** The draft specification of the plugin's own layout in version 3: which skills a person runs, which are technical, which workers remain, what each hook enforces, and where every current file goes. It turns parts 5, 6 and 7 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. The as-built state at 1.3.2 is on the architecture pages ([[Skills and routing]], [[Workers and the dispatch pipeline]], [[Scripts]], [[Hooks and host adapters]], [[Shared references]]).

## Rules that are decided

- Skills a person runs are separated from technical skills only agents load.
- A worker is kept for a stated reason: a constraint that cannot coexist with another worker's, or a review that must be independent.
- A rule that a check can hold is a check. Hooks ship with the plugin.
- The always-loaded part is small and routes to the rest.

## The plugin's folders

As built in work package 6 of [[ADLC v3 implementation plan]].

```
plugin/
├── .claude-plugin/plugin.json
├── skills/
│   ├── <12 operator skills>/SKILL.md       listed in the menu
│   └── <16 technical skills>/SKILL.md      user-invocable: false
├── agents/                                 eight worker definitions
├── workflows/                              delivery.json, discovery.json, manual.json, research.json
├── schemas/                                one JSON Schema per `.adlc` file
├── hooks/hooks.json                        five entries, each `adlc hook <event>`
├── bin/adlc                                the one command; the rest of bin/ as before
├── adlc/                                   the Python package behind the command, with its tests
│   └── checks/                             the check scripts that also run on their own, with their tests
├── references/                             shared method text, loaded by route
├── templates/                              AGENTS.md for a vault, the page templates, the ignore file
└── evals/
```

The 20 skills and 17 worker files of 1.3 are removed. A vault on 1.3 keeps working only on the 1.3.3 release; this branch no longer serves it.

## Skills a person runs

Twelve entries, each one thing an operator does. All twelve are built, between 1 KB and 5 KB each: a thin entry that starts a workflow and follows `adlc run next`, or does one task. `help` lists eleven of them plus itself.

| Skill | What the operator gets | Built from (1.3.2) |
|---|---|---|
| `init` | A scaffolded vault, a filled delivery profile, verified gate commands, a readiness verdict | `wiki` (scaffold), `project-profile` |
| `discover` | Sources ingested, an approved capability list, requirements, a backlog (the discovery workflow) | `wiki` (the BA pass), `wiki-ingest` |
| `deliver` | Stories built, reviewed, verified and committed (the delivery workflow) | `adlc` |
| `assist` | Context for a story built by hand, and its record afterwards (the manual workflow) | `wiki` (context load) |
| `ask` | An answer from the wiki and the code, with citations | `wiki-query` |
| `write` | A document for a human reader, or its translation | `technical-writer` |
| `research` | Filed pages on a topic (the research workflow) | `autoresearch` |
| `close` | The session's work reconciled, facts stored, nothing left running | `wrap-up`, `save` |
| `export` | A wiki deliverable as an office document | `ba-export` |
| `govern` | A ruling on a tool or vendor before any building | `product-management-layer` |
| `check` | A health report on the vault | `wiki-lint` |
| `help` | Where to start | `wiki-faq` |

## Technical skills

Marked `user-invocable: false`: hidden from the menu, loadable by the model, preloadable into a worker. A skill that only offloads a large read or a batch sets `context: fork` and needs no worker. All are built, each under 11 KB. Two were added to the list below: `spike-method`, a time-boxed investigation that ends in a proposed decision, and `worker-rules`, the rules every worker preloads.

| Skill | Loaded by | Built from (1.3.2) |
|---|---|---|
| `page-dialect` | Every writer of a page | `obsidian-markdown` |
| `locate` | Everything that needs to find a page or an id | `wiki-query` (locate mode), now through the index |
| `contract` | The delivery workflow's contract step | The contract rules in the `adlc` skill |
| `ba-method` | The discovery workflow; the method worker | The 16 method documents under the wiki skill's `references/ba` |
| `architecture-method` | The discovery workflow; the method worker | The shift-left method documents |
| `design-method` | The design brief and the design review | The design worker's method |
| `writing-method` | Every writer of prose for a person | `writing-style.md` and the catalogue of tells |
| `ingest-source` (fork) | `discover`, per source | `wiki-ingest-subagent` |
| `scan-config` (fork) | `init` | `mechanical-scanner-subagent` |
| `lint-vault` (fork) | `check` | `wiki-lint-subagent` |
| `answer-question` (fork) | `research`, per question | `research-subagent` |
| `render-export` (fork) | `export` | `ba-export-subagent` |
| `code-graph` | Only when the toolset names the graph tool | The five `graphify-*` skills and `graphify-extract-subagent` |
| `reader-obsidian` | Only when the reader is Obsidian | `obsidian-bases` |

## Workers

Eight definitions. Each states in its first lines why it is separate.

| Worker | Why it is separate | Built from (1.3.2) | Preloaded skills |
|---|---|---|---|
| `builder` | The only one that may change app code | `feature-builder` | `page-dialect` |
| `tester` | Must never change app code | `feature-tester` | |
| `reviewer` | Reviews a diff it did not write, read-only | `feature-reviewer` | `page-dialect` |
| `verifier` | Judges the running system; never fixes | `feature-verifier` | `page-dialect` |
| `deployer` | Outward actions only under a named authorisation | `devops` | |
| `census` | Re-derives the dispatcher's claims and is expected to refute them | `scope-analyst` (census mode) | |
| `design-reviewer` | An independent judgment of built UI | `feature-designer` (review mode) | `design-method` |
| `method-worker` | One general worker for a method that needs its own context and tools | `ba-suite-subagent`, `architecture-subagent`, `doc-writer`, `spike`, `feature-designer` (brief mode), `scope-analyst` (reconcile mode) | The method named in the dispatch |

The eight definitions are built (work package 5 of [[ADLC v3 implementation plan]]) in `agents/`, each under 4 KB against a budget of 6 KB. Each opens with why it is separate, then what it gets, its steps, its boundaries and its report, which ends with the lines the hand-back check reads. The definitions of 1.3 stay in the same folder under their old names until the skills that dispatch them are rebuilt.

**The shared rules are a skill, not a reference file.** They are `skills/worker-rules/SKILL.md`, marked not user-invocable and preloaded by every definition through its `skills` field. A worker file has no way to include a reference, and a preloaded skill is the host's own way to give eight workers one copy. A test fails when a definition repeats one of the shared rules.

The shared rules, in two groups.

- **Held by a hook:** only the builder changes app code; no env file and no resolved configuration; nothing under `.adlc/` is written except by the `adlc` command; no `rm`, with the workspace commands in its place; the report's closing lines.
- **Held by nothing but the text:** a refused command stays refused and is not handed on; a worker does not start, skip or reorder a step; report only what was observed, with a cause held as a hypothesis until measured; an exit code counts only from a command that ended, captured without a pipe; leave nothing running and never stop a process by name; ports come from the profile; ask after reading.

`page-dialect` and `design-method` are not preloaded yet: those skills are built in the next package, and a definition names only skills that exist.

**What the new definitions leave out of the 1.3 files.** The table says where each thing went.

| Left out | Where it is now |
|---|---|
| The stories of incidents behind each rule | Dropped from the prompts; the evidence is on the plugin wiki's question pages |
| "Never read an env file", "never modify app code", "never write the log", "undo your own temporary edits" | The access hook and the shared rules |
| The section on wiki work through the plugin's skills, and the filing rules for the vault's dialect | The shared rules, three lines: find an id with `adlc index resolve`, write a record where the packet says, run `adlc lint` on it |
| Rules for one code navigation tool (the graph tool, the IDE server) | Dropped from the definitions; they load with a technical skill when the project names the tool, in the next package |
| The engineering mode's extra gates | Dropped from the definitions; they are gate commands in the profile |
| The assertion-coverage ledger the tester kept | Dropped: a register is a view of the index, and the test register is not built yet |
| The verifier bumping a date in the contract, and filing a bug page on a failure | Dropped: the run records the verdict, and a defect story is the dispatcher's to file |
| The reviewer's passes for another review policy and for the engineering mode | Dropped. There is no policy page: the severities and the cap on minor findings are in the reviewer, and a stricter bar for named paths is a line in the service's `AGENTS.md` |
| The scope analyst's reconcile mode, the designer's brief mode, the BA worker, the architecture worker, the doc writer and the spike worker | One `method-worker`, which loads the method named in its dispatch |
| The six workers that only kept a large read out of the main context | No definition; they become skills that fork, in the next package |

## Hooks

Shipped in `hooks/hooks.json` and built (work package 4 of [[ADLC v3 implementation plan]]). Every hook is one command, `adlc hook <event>`, which reads the event on standard input and the profile from `.adlc/profile.json`; the code is `adlc/hooks.py`. The hook command tests that `bin/adlc` exists first, so a missing script warns and does not block every tool. In a folder with no `.adlc/` only the env guard applies and every other event passes in silence. A fault inside a hook passes with a warning.

The table lists each hook, what it enforces and what it replaces.

| Event | What it enforces | Replaces |
|---|---|---|
| `SessionStart` | Adds the plugin's `bin/` to the shell path through the host's environment file and prints the command's full path, because an eval run showed the host had not put it there. Prints each open run with its status and where it stands, the readiness at its start, and how many facts are due. Records which ports of the profile's range already listen | The hot cache print, which stays beside it until the skills are rebuilt |
| `PreToolUse` on Bash, Read, Edit, Write, NotebookEdit | No read of an env file and no command that prints resolved configuration (the old guard's own code and all its payload cases). No command the profile keeps for the operator (`access.<environment>.operator_commands`, matched by the words a command starts with). No write under `.adlc/` except by the `adlc` command; the workspace `.adlc/local/work/` is open. Every call is refused while `.adlc/local/stop` exists | `guard_env.py` and the packet rules |
| `PreToolUse` in a worker | A worker does not call `rm`. A worker that is not the builder writes only wiki pages, its workspace and files outside the vault; the tester also writes files that match the service's test globs | The footprint check as the first line of defence; the footprint check stays as the second |
| `PreToolUse` on the hand-back tool | `adlc handback check` on the worker's report. An incomplete report is refused with what is missing, and the worker hands back again. After three refusals of one worker the hook gives way and the dispatcher's own check takes over | The dispatcher's hand-back acceptance in prose |
| `SubagentStop` | The same report check, for a host that gives the report at the stop | |
| `Stop` | Refuses the stop once while a port of the profile's range listens that did not when the session started | The wrap-up reminder, which stays beside it for now |
| `SubagentStart` | Tells one of the plugin's workers where its workspace is and which lines its report ends with | The toolset hint, which stays beside it for now |

**A worker's report.** It ends with lines of the form `Field: value`. `adlc handback check --worker <name>` reads them, from a file or standard input.

| Worker | Lines its report must carry |
|---|---|
| `builder`, `tester` | `Status`, `Changed`, `Gates`, `Left running` |
| `reviewer`, `verifier` | `Status`, `Verdict`, `Records`, `Left running` |
| `design-reviewer` | `Status`, `Verdict`, `Records` |
| `deployer` | `Status`, `Records`, `Left running` |
| `census`, `method-worker` | `Status`, `Records` |

- `Status` is `done`, `blocked` or `failed`. `Verdict` is `approved`, `changes-requested`, `pass` or `fail`.
- Every path under `Records` must be a file in the vault that is not empty. A `done` with no record is refused where the worker must leave one.
- `Gates` is a list of `<gate> exit <code>`. A gate with no exit code is refused; so is a `done` beside a gate that did not exit 0, and a `done` with changed files and no gate.
- When one step of the open run waits for that worker, the files the step must leave are checked too.

**What was confirmed in a live session on 2026-12-19, with a throwaway hook.** A tool hook's event carries `agent_id` and `agent_type` when a subagent makes the call, and neither in the main session. A subagent's report goes through a tool named `SubagentHandback` whose input is `message`; a `PreToolUse` hook that refuses that call (exit code 2, the reason on standard error) sends the reason to the subagent, which corrected its report and handed back again. The `SubagentStop` event carried no report text, and refusing it did not keep the subagent working. This is why the report check sits on the hand-back tool, not on the stop.

**Not confirmed.** The probe used a general-purpose subagent. No plugin worker has yet been refused by the shipped hook in a live session, because the workers are not built; what `agent_type` reads for a plugin's own agent is taken from the documentation (`<plugin>:<agent>`), and the hook accepts both that form and the bare name.

## Prompt sizes

Budgets, checked by `python3 adlc/checks/budgets.py` in the release steps and by a test. The script also holds the menu to the twelve operator skills and every other skill to `user-invocable: false`. The first two follow the working repository read in the research.

| File | Budget |
|---|---|
| A vault's `AGENTS.md`: rules that always apply and the route table | 8 KB |
| A worker definition | 6 KB |
| An operator skill's `SKILL.md` | 12 KB and under 500 lines |
| A technical skill's `SKILL.md` | 12 KB and under 500 lines; long material in files it links |

What a prompt may contain: the role, the boundaries, the steps, the report shape. What it may not: a story of an incident, a rule for a toolset the profile does not name, a rule a hook or a check already holds.

## What the tests hold about the prompts

Beside the budgets: every skill and worker a workflow or a worker definition names exists; every `adlc` command a prompt names exists; every file of the plugin a prompt points at exists; no prompt names a skill, worker, file or concept that version 3 removed; a forked skill says `context: fork`.

## What is not done in the prompt layer

- **38 method documents still describe another layout in their prose.** The index files of `ba/` and `shift-left/` and the PRD method were rewritten for version 3; the rest stay behind the sentence in the method skills that the skill's own formats apply where a document differs. Every other reference was brought to version 3 or deleted, and `adlc/checks/references_check.py` holds that.
- **The graph scripts still write version 1 files.** `regenerate.py` rewrites the hot cache, appends to the log and writes a folder index, and several scripts print the old skill names.
- **Two other hosts get two hooks.** Their hook files call `adlc hook session-start` and `adlc hook stop` with `--host`; the blocking hooks and the menu split are not available there. Neither was run on its host.
- **A spike has no workflow, and a stated path.** `deliver` starts no run for a story with `kind: spike`: it sends it to the method worker with `spike-method`, puts the findings to the operator, and marks the story done with `adlc index status`.
- **A service's decision records are outside the index,** and `adlc lint` does not check links on a code wiki page. Two services planned at once can take the same decision number.
- **No page template** for a source page, a design brief, a spike's findings, the PRD or a service's architecture pages; the skills that write them carry the format.
- **No worker has been dispatched in a run.** In an eval a session took a delivery run as far as the contract gate, which is before the first worker. `discover`, `research`, `write`, `export` and `govern` have no eval case.

Done since this list was first written, in work package 9: the eval suites, `README.md`, the plugin's own `AGENTS.md` and the manifests are for version 3.

## Where the 1.3.2 scripts go

As done. The check scripts moved to `adlc/checks/` and still run on their own; `adlc lint`, `adlc footprint` and the access hook load them from there.

| Script (1.3.2) | In version 3 |
|---|---|
| `build_snapshot.py` | `adlc footprint`, with the script in `adlc/checks/` |
| `board.py`, `glossary.py`, `build_index_json.py` | `adlc index` (the board and the registers are views of the index; the glossary's id tables come from it) |
| `records_check.py`, `page_history_check.py` | `adlc lint` and the delta merge |
| `guard_env.py` | The `PreToolUse` hook, with the script in `adlc/checks/` |
| `toolset.py` | Removed. The profile has a `toolset` field and a `design` field; the session-start hook reads `toolset` and names the skills to load |
| `tells_check.py`, `upstream_redact_check.py`, `commercial_check.py` | `adlc lint` for the first and the third, with all three in `adlc/checks/`; the redaction check is run as a script |
| `relink.py` | Kept in `adlc/checks/` for page renames; no subcommand calls it |
| `migrate_1_3.py`, `okf_export.py`, `board.py`, `glossary.py`, `build_index_json.py`, `records_check.py` | Removed |
| `usage_report.py` | Kept with the `close` skill, as it was; `adlc run` does not report usage |
| The graph scripts | With the `code-graph` skill, in `skills/code-graph/scripts/` |

## Other hosts

The plugin has hook files for two other hosts and a rule that skill frontmatter uses only a name and a description. Version 3 uses the visibility field, forked skills, preloaded skills and blocking hooks, which are documented for one host. Proposed: version 3 targets that host first; the `adlc` command, the schemas and the wiki formats are host-neutral, so another host gets the same checks by calling the command from its own hooks, without the menu split.

## Not decided here

- The skill and worker names.
- Whether the method personas become one worker (proposed) or keep separate definitions where their tools differ.
- The budgets.
- The position on other hosts.
