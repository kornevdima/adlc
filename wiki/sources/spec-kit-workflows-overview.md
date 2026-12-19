---
type: source
title: "Spec Kit: workflows overview (multi-step processes as data)"
source_type: official-documentation
author: "GitHub (github/spec-kit)"
date_published: 2026-12
url: "https://github.com/github/spec-kit/blob/main/docs/workflows/overview.md"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, spec-driven, workflows, gates, resumable-runs]
key_claims:
  - "A workflow is a YAML definition that chains agent commands, prompts, shell tasks, control flow and human review gates into a repeatable, resumable run."
  - "The bundled specification workflow runs specify, plan, tasks and implement, with review gates after the specification and after the plan."
  - "A gate asks for a verdict on an interactive terminal and pauses otherwise; a paused run is resumed by its run id, and a verdict can be supplied as a named input."
  - "A run keeps the workflow definition saved when it started; updating the installed workflow does not change an existing run."
  - "The documentation tells the reader to review a workflow's source, companion scripts and overlays before use."
---

# Spec Kit: workflows overview (multi-step processes as data)

Pages from the workflows documentation of Spec Kit, GitHub's spec-driven development toolkit (about 156,000 stars when read on 2026-12-19), read from the repository: the overview, the authoring page with the bundled definition, the schema and execution sections of the reference, and the gate section of the step types. The pages on expressions, functions, overlays and catalogs were seen as file names only.

## What a workflow is

A workflow automates a multi-step process through a YAML definition. It chains agent commands, prompts, shell tasks, control flow and human review gates into a run that can be repeated and resumed. The page separates this from the commands a person runs by hand and from CI workflows.

## Gates and resumable runs

- The bundled specification workflow runs four steps (specify, plan, tasks, implement) with a review gate after the specification and another after the plan. A bug-fix workflow has a gate after the assessment.
- On an interactive terminal a gate asks for a verdict. Otherwise the run pauses, and the person reviews the output and resumes the same run by its id.
- A verdict can be given without a terminal as a named input to the resume command. Approving one gate does not approve another.
- A run keeps the workflow definition that was saved when it started. Updating the installed workflow applies to new runs only.

## A caution the page states

Review a workflow's source before installing and using it, including companion scripts, called workflows, custom step packages and overlays. Being listed in a catalog is not evidence of a code review.

## The definition format

A definition has a schema version, workflow metadata (an id, a name, a version in three parts), what it requires (a tool version and the agent integrations it can run on), typed inputs, optional outputs and a list of steps. A step has an id and a type. The default type runs an agent command; the others are a prompt, a shell task, a platform step, a gate, and control flow: if with then and else, switch, while, do-while, fan-out, fan-in and a call to another workflow. A later step reads an earlier one's output by expression.

A gate has a message, its options (for example approve and reject), what a rejection does (abort or retry) and optionally the named input that carries its verdict. A verdict that matches no option fails the gate.

## Execution and state

A run is checkpointed to disk and moves through created, running, completed, paused, failed and aborted. Paused and failed runs can be resumed: completed steps are replayed into the context without running again. A branch once selected is not re-evaluated on resume. A failed checkpoint stops the run. Steps return results and do not edit the execution state themselves.

The table is the tool's own list of where things are kept in a project.

| What | Where | Format |
|---|---|---|
| Installed workflow definitions | `.specify/workflows/<id>/workflow.yml` | YAML |
| The registry of installed workflows | `.specify/workflows/workflow-registry.json` | JSON |
| Project-local edits to a workflow | `.specify/workflows/overlays/<id>/` | YAML |
| A run's state | `.specify/workflows/runs/<run>/state.json` | JSON |
| A run's resolved inputs | `.specify/workflows/runs/<run>/inputs.json` | JSON |
| The definition the run started with | `.specify/workflows/runs/<run>/workflow.yml` | YAML |
| A run's event log, append only | `.specify/workflows/runs/<run>/log.jsonl` | JSONL |

> [!gap] The expression language, the overlay rules and the fan-out semantics were not read.

## Related

- [[spec-kit-research]]
- [[openspec-concepts]]
- [[Proposed architecture for project scaffolding and rule enforcement]]
