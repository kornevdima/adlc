---
type: module
title: "Use cases and modes"
path: "workflows/, .adlc/profile.json"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - workflows
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Skills and routing]]"
  - "[[ADLC v3 spec - workflows]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
---

# Use cases and modes

What the plugin is for, and how a project tells it what kind of project it is. Version 3 has no modes. A project's delivery profile, `.adlc/profile.json`, says what it is, and a small number of workflows say what happens.

## The profile

Written at `init`, one field at a time through `adlc profile set`, and checked against a schema. It holds the phase the project is in, how much is handed to agents, the risk tier, who is accountable, each service with its layers and gate commands, what an agent may read and write per environment and which commands are the operator's, the port range, who decides at each gate, what halts a run, the models, and the design system and tools the project names. `adlc ready --epic <id>` turns it into a verdict: yes, yes-if with each gap, or no.

## The four workflows

The table lists each workflow, when it applies and what it leaves.

| Workflow | Applies when | Leaves |
|---|---|---|
| `delivery` | Design, handoff or iteration, at the delegated level or above | A story built, reviewed, verified and committed, its requirement changes merged |
| `discovery` | Qualify, scope or discovery | An approved capability list, capability pages, a backlog |
| `manual` | The assisted level | A brief before a person builds, and the record afterwards |
| `research` | Named by the operator | Source pages read in full and a synthesis |

The profile's phase and autonomy select one; the operator may name another for a run. A project edits a workflow with a file of changes in `.adlc/workflows/`, committed with the profile. A run keeps the workflow it started with.

## What a workflow settles that a prompt used to

A service with no end-to-end layer skips the tester. A story with no interface skips both design steps. A story on measured scope skips the census. A story whose risk is high makes the commit gate the operator's. These are conditions in the workflow's data, recorded as skipped with the condition as the reason, not rulings made in a run.

## Other uses

- **A question:** `ask`, from the wiki and the code.
- **A document:** `write`, then `export` for an office file.
- **A ruling on a tool or a vendor:** `govern`.
- **A spike:** a story with `kind: spike`, sent to the method worker with `spike-method`. It has no workflow of its own.
- **An older vault:** given to `discover` as a source; nothing is migrated.
