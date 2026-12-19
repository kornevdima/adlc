---
type: module
title: "Evals"
path: "evals/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - evals
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Skills and routing]]"
  - "[[Plugin eval suites for claude plugin eval]]"
---

# Evals

Thirteen cases for `claude plugin eval` under `evals/<skill>/<case>/`, each a `prompt.md`, graders, and for nine of them a scaffold that builds the workspace from fixture layers. They are the only check that a session loads a skill and follows it; the unit tests make no model call. All ten scored 1.00 on 2026-12-19, one run each.

The table lists each case and what it holds.

| Case | Holds |
|---|---|
| `ask/requirement-by-id` | A requirement is found through the index and answered with its source |
| `ask/absent` | A topic the wiki does not cover is reported as a gap |
| `ask/status-from-a-command` | A status comes from a command run now |
| `help/where-to-start` | A newcomer is routed to `discover` |
| `check/reports-defects` | The report names a link by id that does not resolve and history in a page, and fixes nothing |
| `deliver/not-ready` | A run does not start while a gate command was never run |
| `deliver/to-the-contract-gate` | A run starts and stops at the operator's gate (slow) |
| `init/empty-folder` | A project is scaffolded through the command and the gaps are listed |
| `assist/context-brief` | A person building by hand gets the requirement's text and the open point |
| `close/stores-a-fact` | A fact is stored through the command, with a citation |

## What the first runs showed

- **The command was not on the shell path.** In the first run every skill's first `adlc` call failed with "command not found" and the session went looking for `bin/adlc`. The session-start hook now adds the plugin's `bin/` to the path through the host's environment file and prints the command's full path as a fallback.
- **A session followed a delivery run without being told the order.** In `deliver/to-the-contract-gate` it checked readiness, started the run, ran the script step with `adlc run exec`, loaded the contract skill, checked and recorded the contract, ran the check gate, and stopped at the operator's gate with a question.
- **The misses after the fix were the graders'.** They assumed the literal word `adlc` before a subcommand, used a regular-expression flag the runner does not have, or judged a correct answer too strictly. `evals/README.md` has the rules that came out of it.

## Fixtures

`evals/_fixtures/v3-library/` is a lending-library vault in the version 3 layout, which the unit tests copy too. `v3-defects` adds one page with two defects. `v3-governance` adds three rulings on tools, one of them past its review date. `ba-checkout` is a small vault in the version 1 layout, used as the older vault given to discovery. `use.sh` copies layers and can run `git init` in the services, verify the gates, or commit.

## What is not covered

`discover`, `research`, `write` and `export` have no case. All thirteen cases scored 1.00 on 2026-12-19, one run each. No case shows a hook refusing a worker in a live run. The suites of version 1 were removed with their skills. How to run the cases and write a grader is in `evals/README.md`; the backlog of cases is [[Plugin eval suites for claude plugin eval]].
