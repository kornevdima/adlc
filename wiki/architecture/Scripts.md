---
type: module
title: "Scripts"
path: "adlc/, bin/, schemas/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - scripts
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Hooks and host adapters]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
---

# Scripts

One command, `adlc`, in front of one Python package, `adlc/`, standard library only. `bin/adlc` puts the plugin root on the path and runs it; the host puts `bin/` on the shell path. A script exists wherever a check or a rewrite must give the same answer every time.

Every subcommand prints text for a person and takes `--json` for a tool. Exit code 0 is success, 1 is a finding, 2 is bad input. It finds the vault as the nearest folder upward that holds `.adlc/`.

The table lists each subcommand, its module and what it does.

| Subcommand | Module | What it does |
|---|---|---|
| `init` | `init.py` | Creates `.adlc/`, the ignore line, an empty profile and the wiki tree |
| `profile show`, `set`, `validate`, `verify-gates` | `profile.py` | Reads and writes the delivery profile; runs each gate command once and stamps the ones that exit 0 |
| `ready` | `ready.py` | The readiness verdict for an epic: yes, yes-if or no, with each gap |
| `run start`, `next`, `record`, `exec`, `gate`, `status`, `resume`, `abort`, `list`, `workflow` | `run.py`, `expr.py` | Drives a run from a workflow; evaluates conditions and fills templates |
| `index build`, `resolve`, `register`, `board`, `change`, `capabilities`, `status`, `next`, `glossary` | `index.py`, `pages.py` | Ids to pages and sections, the registers (the rulings on tools among them), the board, an epic as one thing, the project's terms and definitions. `status` closes and archives an epic with its last story |
| `delta check`, `merge` | `delta.py` | A story's requirement changes against the capability pages |
| `sources status`, `record`, `rebuild`, `vault`, `drop` | `sources.py` | What was ingested, and what an older vault holds |
| `footprint snapshot`, `check`, `diff`, `restore`, `clean` | `footprint.py` | The build snapshot and the check that only test files changed since |
| `handback check` | `handback.py` | A worker's report: its lines, its records, its gates' exit codes |
| `lint` | `lint.py` | The writing check, history in a page, links by id; `--only commercial` and `--only questions` on request |
| `facts add`, `list`, `check`, `confirm`, `expire` | `facts.py` | Learned facts with a citation and a re-check date |
| `work path`, `clean`, `size`, `copy` | `work.py` | The workspace; `clean` refuses any path outside it |
| `hook <event>` | `hooks.py` | The plugin's hooks |

## The check scripts

`adlc/checks/` holds the scripts that also run on their own, each with its own test file: `tells_check.py`, `page_history_check.py`, `commercial_check.py`, `upstream_redact_check.py`, `build_snapshot.py`, `guard_env.py`, `relink.py`, `budgets.py` for the prompt budgets, and `references_check.py`, which fails when a reference is loaded by nothing or holds a dead link. `adlc lint`, `adlc footprint` and the access hook load them, so each rule has one copy.

## The schemas

Nine JSON Schema files in `schemas/`, checked by a validator in the package (`schema.py`) that supports the keywords the schemas use and stops on any other: profile, readiness, run, fact, index, workflow, workflow-override, manifest.

## Other scripts

- `skills/code-graph/scripts/`: the graph tool's build, update and lint scripts. They still write three files of the version 1 layout.
- `skills/close/scripts/usage_report.py`: token usage per session.
- `bin/`: five shell scripts for setting up the graph tool, a team, the engineering mode and service worktrees. The worktree and team scripts were run on a vault made by `adlc init`; the two that install from the network were not.

## Tests

`python3 -m unittest discover -s adlc/tests -t . < /dev/null` runs everything: the package, the check scripts' own test files, the prompts and the eval cases' scaffolds. No test calls a model.
