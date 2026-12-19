---
type: module
title: "Plugin architecture overview"
path: "."
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - overview
status: active
related:
  - "[[Skills and routing]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Scripts]]"
  - "[[Hooks and host adapters]]"
  - "[[Shared references]]"
  - "[[Evals]]"
  - "[[Use cases and modes]]"
  - "[[Release and upstream flow]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
---

# Plugin architecture overview

The plugin at version 3.0.0, as built. It keeps a project's knowledge in a Markdown wiki and builds stories from it with agents, and it holds its rules with checks wherever a check can hold them. The reasons for the design are on [[Proposed architecture for project scaffolding and rule enforcement]]; this page says what is in the repository.

## The layers

The table lists each part, where it is and what it owns.

| Part | Where | Owns |
|---|---|---|
| The command | `bin/adlc`, the package `adlc/` | Every read and write of a vault's `.adlc/` folder, the index, the delta merge, the run engine, the checks ([[Scripts]]) |
| The schemas | `schemas/` | The shape of each file under `.adlc/`, nine of them |
| The workflows | `workflows/` | The order of steps for delivery, discovery, manual work and research, as data ([[Use cases and modes]]) |
| The hooks | `hooks/hooks.json` | The rules a tool call or a hand-back must pass ([[Hooks and host adapters]]) |
| The skills | `skills/` | Twelve a person runs and sixteen only agents load ([[Skills and routing]]) |
| The workers | `agents/` | Eight definitions ([[Workers and the dispatch pipeline]]) |
| The references | `references/` | Method documents and conventions, loaded by route ([[Shared references]]) |
| The templates | `templates/` | A vault's `AGENTS.md`, the seven page formats, the ignore file |
| The evals | `evals/` | Ten cases for the operator skills ([[Evals]]) |

## How a request moves

1. A person runs an operator skill, or asks in words and the vault's `AGENTS.md` routes the task to one.
2. A skill that follows a workflow starts a run: `adlc run start`. The run's folder under `.adlc/local/runs/` holds the workflow as it was, the inputs, the state and a log.
3. `adlc run next` says what the run waits for. The session does a skill step itself, dispatches a worker for a worker step, calls `adlc run exec` for a script step or a gate decided by a command, and asks the operator at the operator's gate.
4. A worker's tool calls pass the access hook. Its report passes the hand-back check before the dispatcher sees it.
5. When a story closes, its requirement changes are merged into the capability pages, and the index is rebuilt.

## What is in a vault

A vault has `wiki/` for content a person reads and `.adlc/` for what a script reads. Two entries of `.adlc/` are committed, the profile and the project's edits to a workflow; everything else is under `.adlc/local/`, which is one operator's. The layout is on [[ADLC v3 spec - wiki layout, capability pages and deltas]] and the folder on [[ADLC v3 spec - the adlc folder, schemas and command]].

## What this repository also is

This folder is the plugin's source and also a wiki about the plugin, under `wiki/`. That wiki is still in the layout of version 1: it has a hot cache, a log, per-folder indexes and changelogs. It has not been brought over to the version 3 layout.

## Not verified

No session has yet run the plugin end to end on a real story. The unit tests cover the command, the hooks and the prompts' references to each other; ten eval cases cover the operator skills, and in one of them a session took a delivery run as far as the contract gate. No worker has been dispatched in a run. See [[ADLC v3 implementation plan]], "Not verified".
