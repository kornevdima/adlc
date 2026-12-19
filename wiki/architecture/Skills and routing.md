---
type: module
title: "Skills and routing"
path: "skills/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - skills
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Shared references]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
---

# Skills and routing

28 skills in `skills/<name>/SKILL.md`. Twelve are in the menu. Sixteen are marked `user-invocable: false`: hidden from the menu, loadable by the model, and preloadable into a worker.

## The twelve a person runs

The table lists each operator skill and what it does.

| Skill | What it does | Follows |
|---|---|---|
| `init` | Scaffolds the vault, fills the delivery profile, verifies the gate commands, gets a readiness verdict | `adlc init`, `adlc profile`, `adlc ready` |
| `discover` | Sources to an approved capability list, capability pages and a backlog | The discovery workflow |
| `deliver` | A story from contract to commit; the session is the dispatcher | The delivery workflow |
| `assist` | A brief for a person building by hand, and the record afterwards | The manual workflow |
| `ask` | An answer from the wiki and the code with its sources | `locate` |
| `write` | A document for a reader, or its translation | `writing-method` |
| `research` | Questions, source pages read in full, a synthesis | The research workflow |
| `close` | Runs reconciled, facts stored, the workspace emptied, nothing left running | `adlc facts`, `adlc work` |
| `export` | A page as an office document | `render-export` |
| `govern` | A ruling on one tool for one purpose, as a decision record with a review date; the review a vendor event forces; the state of the approvals from `adlc index register approvals` | `references/governance.md` |
| `check` | The health report | `adlc lint`, `adlc index build`, `lint-vault` |
| `help` | Where to start | |

## The sixteen only agents load

- **Methods:** `ba-method`, `architecture-method`, `contract`, `design-method`, `spike-method`, `writing-method`.
- **Conventions:** `page-dialect` (how a page is written), `locate` (how something is found), `worker-rules` (the rules every worker preloads).
- **Forked,** each one item of work in its own context with `context: fork`: `ingest-source`, `answer-question`, `lint-vault`, `scan-config`, `render-export`.
- **Only when the project names the tool:** `code-graph` (with its scripts and two companion files), `reader-obsidian`.

## Routing

A vault's `AGENTS.md`, written from `templates/AGENTS.md`, holds ten rules that always apply and a table from a task to a skill. It is 2.7 KB against a budget of 8 KB. A workflow step names the skill or the worker it needs, so the order of work is not in any prompt.

## What holds the prompts together

`python3 adlc/checks/budgets.py` holds the size budgets and the menu. The unit tests hold that every skill, worker, `adlc` command and plugin file a prompt names exists, and that no prompt names something version 3 removed. The budgets and what is not done are on [[ADLC v3 spec - plugin structure, skills, workers and hooks]].
