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

```
plugin/
├── .claude-plugin/plugin.json
├── skills/
│   ├── <operator skills>/SKILL.md          listed in the menu
│   └── <technical skills>/SKILL.md         user-invocable: false
├── agents/                                 eight worker definitions
├── workflows/                              delivery.json, discovery.json, manual.json, research.json
├── schemas/                                one JSON Schema per `.adlc` file
├── hooks/hooks.json                        plus the hook scripts
├── bin/adlc                                the one command; the rest of bin/ as today
├── adlc/                                   the Python package behind the command, standard library only, with its tests
├── references/                             shared method text, loaded by route
├── templates/                              AGENTS.md, page templates, the ignore file
└── evals/
```

## Skills a person runs

Twelve entries, each one thing an operator does. Names are proposals.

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

Marked `user-invocable: false`: hidden from the menu, loadable by the model, preloadable into a worker. A skill that only offloads a large read or a batch sets `context: fork` and needs no worker.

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

Rules shared by all eight, stated once in `references/worker-rules.md` and included by each file:

- Never write the log, the index or anything in `.adlc/` except through the `adlc` command.
- Never change app code unless you are the builder. To show that a test bites, name the mutation; the dispatcher runs it.
- Never read an env file or print resolved configuration.
- Work in the story's workspace folder and nowhere else; never call `rm`.
- A command the permission check refuses is not retried in another form and not handed to the dispatcher. Say what it leaves behind.
- Your report has the fields your definition lists, every record you name exists, and every gate that covers a file you changed has an exit code. The stop hook checks it.

## Hooks

Shipped in `hooks/hooks.json`. Each hook is a small script that reads the event on standard input and the profile from `.adlc/profile.json`. A hook whose script is missing must not block every tool call: the command tests that the file exists first.

| Event | What it enforces | Replaces |
|---|---|---|
| `SessionStart` | Prints the run status, the readiness verdict and the open facts due for a re-check | The hot cache print |
| `PreToolUse` on Bash, Read, Edit, Write | No read of an env file, no command that prints resolved configuration, no command the profile reserves for the operator, no bare `rm`, no write under `.adlc/` except by the `adlc` command | `guard_env.py` and the packet rules |
| `PreToolUse` on Edit and Write, inside a worker | Only the builder writes outside the test globs and the change folder | The footprint check as the first line of defence; the footprint check stays as the second |
| `SubagentStop` | `adlc handback check` on the worker's report; a failing report is refused with the reason and the worker continues | The dispatcher's hand-back acceptance in prose |
| `Stop` | Nothing left listening in the profile's port range; wiki pages changed and not recorded | The wrap-up reminder |
| `SubagentStart` | The worker's packet context: the toolset and the story's workspace path | The toolset hint |

What is not yet verified about the host: whether a `PreToolUse` hook can tell which worker is calling (needed for the third row), and that a refused stop works in practice. Both are checked with a throwaway hook before the design depends on them.

## Prompt sizes

Proposed budgets, checked by a script in the release steps. The first two follow the working repository read in the research.

| File | Budget |
|---|---|
| A vault's `AGENTS.md`: rules that always apply and the route table | 8 KB |
| A worker definition | 6 KB |
| An operator skill's `SKILL.md` | 12 KB and under 500 lines |
| A technical skill's `SKILL.md` | 12 KB and under 500 lines; long material in files it links |

What a prompt may contain: the role, the boundaries, the steps, the report shape. What it may not: a story of an incident, a rule for a toolset the profile does not name, a rule a hook or a check already holds.

## Where the 1.3.2 scripts go

| Script (1.3.2) | In version 3 |
|---|---|
| `build_snapshot.py` | `adlc footprint` |
| `board.py`, `glossary.py`, `build_index_json.py` | `adlc index` (the board and the registers are views of the index; the glossary's id tables come from it) |
| `records_check.py`, `page_history_check.py` | `adlc lint` and the delta merge |
| `guard_env.py` | The `PreToolUse` hook, driven by the profile |
| `toolset.py` | `adlc profile` (the toolset becomes part of the profile) |
| `tells_check.py`, `upstream_redact_check.py`, `commercial_check.py` | `adlc lint` |
| `relink.py` | Not needed for ids (links are by id); kept for page renames |
| `migrate_1_3.py`, `okf_export.py` | Dropped; an export is a later question |
| `usage_report.py` | `adlc run` reports usage per run |
| The graph scripts | Stay with the `code-graph` skill |

## Other hosts

The plugin has hook files for two other hosts and a rule that skill frontmatter uses only a name and a description. Version 3 uses the visibility field, forked skills, preloaded skills and blocking hooks, which are documented for one host. Proposed: version 3 targets that host first; the `adlc` command, the schemas and the wiki formats are host-neutral, so another host gets the same checks by calling the command from its own hooks, without the menu split.

## Not decided here

- The skill and worker names.
- Whether the method personas become one worker (proposed) or keep separate definitions where their tools differ.
- The budgets.
- The position on other hosts.
