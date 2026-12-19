---
type: synthesis
title: "ADLC v3 spec - workflows"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - specification
  - workflows
  - delivery-loop
status: draft
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
  - "[[Workers and the dispatch pipeline]]"
sources:
  - "[[spec-kit-workflows-overview]]"
  - "[[cca-professional-practitioner-guide]]"
  - "[[gitlab-ai-native-maturity-ladder]]"
---

# ADLC v3 spec - workflows

**What this page is.** The draft specification of a workflow as data and of the four workflows the plugin ships. It turns part 4 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. The format follows one spec tool's workflow format, reduced to what the plugin needs (Source: [[spec-kit-workflows-overview]]).

## Rules that are decided

- A workflow is a JSON document. A small number ship with the plugin; a project's two axes select one.
- The dispatcher follows the workflow and does not rule on its shape in a run.
- A run keeps the workflow it started with, is checkpointed, and can be resumed.
- A gate is a step of its own, with a recorded verdict.
- A project's edits to a workflow are committed in `.adlc/workflows/`.

## The format

```json
{
  "schema": "adlc.workflow/1",
  "id": "delivery",
  "version": "1.0.0",
  "description": "One story from contract to commit",
  "applies": { "phase": ["design", "iteration"], "autonomy": ["delegated", "rewired", "orchestrated"] },
  "inputs": { "epic": { "type": "string", "required": true }, "story": { "type": "string", "required": true } },
  "steps": [
    { "id": "open", "type": "script", "run": "adlc run record open --story {{inputs.story}}" },
    { "id": "census", "type": "worker", "worker": "census", "if": "story.scope == 'unmeasured'", "produces": ["census.md"] },
    { "id": "contract-gate", "type": "gate", "who": "{{profile.review.contract}}", "options": ["approve", "reject"], "on_reject": "retry" }
  ]
}
```

**A step** has an `id`, a `type`, an optional `if`, and an optional `produces` list of the files it must leave in the story's change folder.

| Type | What runs | Fields |
|---|---|---|
| `skill` | The dispatcher loads a skill and does the work in the main context | `skill` |
| `worker` | The dispatcher dispatches a worker and waits for its report | `worker`, `packet` (what to pass) |
| `script` | A command, usually `adlc ...`; a non-zero exit fails the step | `run` |
| `gate` | A decision by a person or a check | `who` (`operator` or `check`), `options`, `on_reject` (`abort`, `retry`, or a step id to return to), `check` (the command, when `who` is `check`) |
| `fan-out` | The same steps once per item, for independent items | `over` (for example `story.services`), `steps` |

**Conditions.** `if` is an expression over three objects: `profile` (the delivery profile), `story` (the story's frontmatter) and `steps` (earlier steps' recorded results). The first version supports `==`, `!=`, `in`, `and`, `or`, `not` and literals. A step whose condition is false is recorded as skipped with the condition as the reason.

**Produces.** A step that names files is not complete until they exist. This is what the hand-back hook checks for a worker step.

**Loops.** There is no loop step. A fix round is the gate's `on_reject` returning to an earlier step id, with a `max_rounds` on the gate; after the last round the run stops for the operator.

## The four workflows

Which one runs is chosen from the profile: `phase` and `autonomy` against each workflow's `applies`. The operator can name another for one run, and the run records it.

### delivery

One story from contract to commit. It carries the current loop's stages, with its branches as conditions.

| Step | Type | Condition | Leaves behind |
|---|---|---|---|
| `open` | script | | The story marked in progress in the run |
| `census` | worker (census) | `story.scope == 'unmeasured'` | `census.md` |
| `contract` | skill | | `contract.md`, the requirement delta on the story page |
| `delta-check` | gate (check) | | `adlc delta check` passes |
| `contract-gate` | gate | who: `profile.review.contract` | The verdict on the epic page |
| `design-brief` | skill (fork) | `story.ui and profile.design` | `design-brief.md` |
| `build` | worker (builder), fan-out over `story.services` | | The code; exit codes in the report |
| `snapshot` | script | | A snapshot ref per service |
| `test` | worker (tester) | `'e2e' in service.layers` | Specs; exit codes |
| `footprint` | gate (check) | | `adlc footprint check` passes |
| `review` | worker (reviewer) | | `review.md` with a verdict; on reject, back to `build`, at most 3 rounds |
| `design-review` | worker (design review) | `story.ui and profile.design` | The design review section of `review.md` |
| `cheap-gates` | gate (check) | | Lint, typecheck and unit exit 0 for every touched service |
| `verify` | worker (verifier) | `service.runnable` | `verification.md`; on fail, the run stops and a defect story is filed |
| `reverify` | script, then gate (check) | | The workers' evidence commands re-run; one mutation shown to bite |
| `commit-gate` | gate | who: `profile.review.commit` | The verdict |
| `commit` | script | | The commit with the story's id |
| `delta-merge` | script | | The capability pages updated |
| `close` | script | | The story done, the index rebuilt |
| `reconcile` | skill | `steps.review.plan_impact == true` | Changes to the remaining stories |

Branches that used to be rulings in a run and are now conditions: a service with no end-to-end layer skips `test`; a service with no runnable app skips `verify` and `reverify` stands in; a story with no user interface skips both design steps; a story on settled scope skips `census`.

### discovery

From sources to an approved backlog. It replaces the BA pass.

| Step | Type | Leaves behind |
|---|---|---|
| `ingest` | skill (fork), fan-out over new sources | Source pages, the manifest |
| `product` | skill | `product/prd.md`, the domain pages |
| `capabilities-draft` | skill | A proposed capability list with one line each |
| `capabilities-gate` | gate (operator) | The approved list; nothing is written to `capabilities/` before it |
| `requirements` | skill, fan-out over capabilities | Capability pages with requirements and scenarios |
| `architecture` | skill (fork), fan-out over services | The service's drivers, domain model and decision records |
| `backlog` | skill | Epic folders and story pages with their requirement deltas |
| `commercial-check` | gate (check) | No effort, staffing or rate figures copied from a statement of work |
| `backlog-gate` | gate (operator) | The accepted backlog and the first release |

### manual

A story built by hand, with the wiki as context and record. It is the workflow for the assisted level.

| Step | Type | Leaves behind |
|---|---|---|
| `context` | skill | A short brief: what the wiki knows, the acceptance, the constraints |
| `work` | gate (operator) | The person says the work is done |
| `record` | skill | The story page updated; the requirement delta written from what was built |
| `delta-merge` | script | The capability pages updated |

No contract, census, worker or board is required. Workers run only when the person asks for one.

### research

One topic to filed pages.

| Step | Type | Leaves behind |
|---|---|---|
| `plan` | skill | The questions and, per question, where to look first |
| `plan-gate` | gate (operator), only when the topic is broad | The accepted questions |
| `answer` | skill (fork), fan-out over questions | Source pages, each read in full |
| `verify` | skill | Each claim checked against a page that was read; an unread excerpt is dropped |
| `synthesize` | skill | The synthesis page |

Source rule for `answer`: GitHub first (official documentation repositories, tools in wide use, working repositories), read as files. A website is used when the material is not on GitHub. A search excerpt is never filed as a claim.

## What the dispatcher does

1. `adlc ready` for the epic; stop on `no`.
2. `adlc run start` with the workflow chosen from the profile.
3. Loop: `adlc run next` returns the next step. Run it by its type. `adlc run record` stores the result.
4. At a gate with `who: operator`, stop and ask one question, outcome first. Record the verdict with a name and a date, in the run and on the epic page.
5. On a failed step, follow `on_reject` or stop with the run paused.
6. `adlc run status` answers "where are we" at any time; the dispatcher never answers it from memory.

## Not decided here

- The default of `profile.review.contract` and `profile.review.commit` per autonomy level. Proposed: `operator` for the contract at the delegated level and `check` above it; `check` for the commit unless the story's risk is high.
- Whether `manual` and `research` need run state at all, or only a log line.
- The expression language is the smallest that covers the tables above; anything more waits for a need.
