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

**What this page is.** The specification of a workflow as data and of the four workflows the plugin ships. The four files (`workflows/`), the condition evaluator (`adlc/expr.py`) and the run engine (`adlc run`, in `adlc/run.py`) are built: work package 3 of [[ADLC v3 implementation plan]]. The skills and workers the steps name are built too; no run has yet been driven by a live session. It turns part 4 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. The format follows one spec tool's workflow format, reduced to what the plugin needs (Source: [[spec-kit-workflows-overview]]).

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
| `skill` | The dispatcher loads a skill and does the work in the main context | `skill`, `fork` |
| `worker` | The dispatcher dispatches a worker and waits for its report | `worker`, `packet` (what to pass) |
| `script` | A command, usually `adlc ...`; a non-zero exit fails the step | `run` |
| `gate` | A decision by a person or a check | `who`, `options`, `on_reject`, `max_rounds`, `check`, `verdict_from`, `operator_if` |
| `fan-out` | The same steps once per item, for independent items | `over` (for example `story.services`), `as`, `steps` |

**Conditions.** `if` is an expression over `profile` (the delivery profile), `story` (the story's frontmatter), `inputs` (the run's inputs), `steps` (what earlier steps recorded) and, inside a fan-out, the item. It supports `==`, `!=`, `in`, `not in`, `and`, `or`, `not`, brackets and literals. A path that leads nowhere is null, and null is false. A step whose condition is false is recorded as skipped with the condition as the reason, and a skip is not decided again when the run is resumed.

**Templates.** `{{inputs.story}}`, `{{profile.review.contract}}`, `{{service.name}}` and `{{run.id}}` are filled in a command, a gate's `who` and a `produces` name. A template with no value stops the step: a command with a hole in it does not run.

**Produces.** A step that names files is not complete until they exist, and `adlc run record` refuses it until then. A name without a folder is a file in the story's change folder. In a fan-out over services it is the same change path in that service's code wiki, `<service path>/wiki/changes/<epic>/<story>/`. A name with a folder is relative to `wiki/`.

**A gate.** The first of its `options` passes; any other is a rejection.

- `who` is `operator`, `check`, or a template that the profile resolves to one of them. `operator_if` is a condition that makes the gate the operator's whatever `who` says: the commit gate uses it for a story whose risk is high.
- An operator's gate pauses the run until `adlc run gate <step> <option> --by "<name>"`. The verdict, the name and the date are recorded in the run and written into the epic page's `Gates` section.
- A gate decided by a check has `check`, a command whose exit code is the verdict, or `verdict_from`, a path to a value an earlier step recorded (the review gate reads `steps.review.verdict`). A person cannot record the verdict of such a gate. A gate written as `who: check` with neither is refused when the workflow is loaded.
- A gate whose `who` the profile resolves to `check` and that has no check of its own passes with the note that the gates before it stand. This is the commit gate above the delegated level (decision D4).
- `on_reject` is `stop` (the default: the run fails at the gate and can be resumed), `abort` (the run ends), `retry` (back to the step before the gate) or the id of an earlier step beside the gate.

**Loops.** There is no loop step. A fix round is the gate's `on_reject` returning to an earlier step, with `max_rounds` on the gate. A rejection in the last round fails the run at the gate; one more round is the operator's call, `adlc run resume --by "<name>"`, and the grant is logged.

**A fan-out.** `over` is a list of names, or an object whose keys are the names. The items are fixed when the fan-out is reached. Each item has its own lane through the inner steps, and `adlc run next` lists one waiting step per lane, so the dispatcher can run the lanes in parallel. A step in a lane is named `build[<item>]`; `build[2]` names the second item's. `as` names the item in conditions and templates (`item` by default); `as: service` also brings that service's fields from the profile, so `service.layers` and `service.path` work. Inside a lane, `steps.review` is that lane's own review. Outside it, each field is the list of the lanes' values, which is why the reconcile step asks `true in steps.review.plan_impact`. A fan-out inside a fan-out is not supported.

**Readiness.** A workflow says what a start does with the readiness verdict: `require` (the default when the workflow has an epic input), `warn` or `none`. The verdict is computed from the profile at the start, not read from an old file; a `yes-if` needs the accepted record that `adlc ready --accept` writes (decision D6).

## The four workflows

Which one runs is chosen from the profile: `phase` and `autonomy` against each workflow's `applies`. The operator can name another for one run, and the run records it.

### delivery

One story from contract to commit. It carries the current loop's stages, with its branches as conditions.

| Step | Type | Condition | Leaves behind |
|---|---|---|---|
| `open` | script | | The story's status set to in progress on its page |
| `census` | worker (census) | `story.scope == 'unmeasured'` | `census.md` |
| `contract` | skill | | `contract.md`, the requirement delta on the story page |
| `delta-check` | gate (check) | | `adlc delta check` passes; a failure returns to `contract`, at most 3 rounds |
| `contract-gate` | gate | who: `profile.review.contract` | The verdict on the epic page; a rejection returns to `contract` |
| `design-brief` | skill (fork) | `story.ui and profile.design` | `design-brief.md` |
| `services` | fan-out over `story.services` | | The nine steps below, once per service |
| `build` | worker (builder) | | The code |
| `snapshot` | script | | A snapshot ref for the service |
| `test` | worker (tester) | `'e2e' in service.layers` | Specs |
| `footprint` | gate (check) | `'e2e' in service.layers` | `adlc footprint check` passes; a failure stops the run for a ruling |
| `review` | worker (reviewer) | | `review.md`, and the recorded `verdict` |
| `review-gate` | gate (check, from `steps.review.verdict`) | | On `changes-requested`, back to `build`, at most 3 rounds |
| `design-review` | worker (design reviewer) | `story.ui and profile.design` | The design review, and the recorded `verdict` |
| `design-gate` | gate (check, from `steps.design-review.verdict`) | `story.ui and profile.design` | On `changes-requested`, back to `build`, at most 3 rounds |
| `cheap-gates` | gate (check) | | Lint, typecheck and unit exit 0, for the ones the service has |
| `verify` | worker (verifier) | `service.runnable` | `verification.md`, and the recorded `verdict` |
| `verify-gate` | gate (check, from `steps.verify.verdict`) | `service.runnable` | On `fail`, back to `build`, at most 3 rounds |
| `reverify` | fan-out over `story.services`, one gate (check) `all-gates` | | Every gate command of the service run again by the engine, whatever the workers reported |
| `commit-gate` | gate | who: `profile.review.commit`; the operator's when `story.risk == 'high'` | The verdict |
| `commit` | skill | | The commit with the story's id, made by the dispatcher |
| `delta-merge` | script | | The capability pages updated |
| `close` | script | | The story's status set to done |
| `reconcile` | worker (method worker) | `true in steps.review.plan_impact` | Changes to the remaining stories |

The last step, `close`, marks the story done. When that was the last open story of its epic, the command also sets the epic done and moves its folder to `changes/archive/`, in the product wiki and in each service's code wiki.

Not in the workflow yet: showing that one mutation bites at `reverify`. The engine re-runs the gate commands; the mutation is still the dispatcher's act and has no check.

Branches that used to be rulings in a run and are now conditions: a service with no end-to-end layer skips `test`; a service with no runnable app skips `verify` and `reverify` stands in; a story with no user interface skips both design steps; a story on settled scope skips `census`.

### discovery

From sources to an approved backlog. It replaces the BA pass. It takes one optional input, `old_vault`: the folder of an older vault to read as a source.

| Step | Type | Leaves behind |
|---|---|---|
| `baseline` | script | The capability pages that exist as the run starts, noted in the run's folder |
| `ingest` | skill (fork) | A source page per new or changed file under `.raw/`, each recorded with `adlc sources record` |
| `sources-recorded` | gate (check) | `adlc sources status --pending` passes; a failure returns to `ingest` |
| `product` | skill | `product/prd.md`, the domain pages |
| `capabilities-draft` | skill | The whole capability list with one line each, recorded in the run |
| `capabilities-untouched` | gate (check) | No capability page was written since the baseline. A failure stops the run |
| `capabilities-gate` | gate (operator) | The approved list |
| `requirements` | fan-out over the approved list, one skill step `capability-page` | Capability pages with requirements and scenarios |
| `capabilities-match` | gate (check) | The pages are exactly the approved list. A failure stops the run |
| `ids-kept` | gate (check), only with `old_vault` | Every requirement id of the older vault is in this wiki or was dropped by a person's word. A failure stops the run |
| `architecture` | fan-out over the profile's services, one skill step (fork) | The service's drivers, domain model and decision records |
| `architecture-gate` | gate (operator), only when the profile has services | The operator's ruling on the services' architecture. A rejection returns to `architecture`, whose lanes all run again, at most 3 rounds |
| `backlog` | skill | Epic folders and story pages with their requirement changes |
| `backlog-fits`, `index-clean`, `links-resolve` | gates (check) | `adlc delta check --all`, `adlc index build` and the link and history checks of `adlc lint` pass; a failure returns to `backlog` |
| `commercial-check` | gate (check) | No effort, staffing or rate figures in the product, capability and change pages |
| `questions-answered` | gate (check) | `adlc lint --only questions wiki/changes` passes: no story has a line that starts with `Blocking:` under its `## Open`. A failure stops the run until each question was put to the operator and its line removed |
| `backlog-gate` | gate (operator) | The accepted backlog and the first release |

"Nothing is written to `capabilities/` before the operator approves the list" is held by three checks, not by a sentence: the baseline, the check before the gate, and the match after the pages are written. The list is the whole list, so a run on a vault that already has capabilities names them too.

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
2. `adlc run start --epic <id> --story <id>`. The workflow is chosen from the profile's phase and autonomy; `--workflow` names another, and the run records who chose.
3. Loop on what `adlc run next` returns. Each waiting step says what to do with it:
   - a skill or a worker step: do it, then `adlc run record <step>`, with `--set name=value` for what later steps read (the review's `verdict`) or `--status failed --why "..."`;
   - a script step or a gate decided by a command: `adlc run exec <step>`. The engine runs the command and records the exit code; the dispatcher cannot record either by hand;
   - the operator's gate: ask one question, outcome first, then `adlc run gate <step> <option> --by "<name>"`.
4. A failed step or a stopping gate fails the run where it stands. `adlc run resume` runs the failed step again once the cause is fixed.
5. `adlc run status` answers "where are we" at any time, from the run's folder alone; the dispatcher never answers it from memory.

Every command that moves a run prints where the run is and what it waits for next. `adlc run list` shows every run, `adlc run abort --by "<name>"` ends one, and `adlc run workflow [<id>]` prints a workflow as this project runs it.

## A project's edits

A project changes a shipped workflow with a file of edits, `.adlc/workflows/<id>.json`, committed with the profile.

```json
{
  "schema": "adlc.workflow-override/1",
  "id": "delivery",
  "base": "1.0.0",
  "why": "one service, no design system",
  "changes": [
    { "op": "remove", "step": "design-brief" },
    { "op": "set", "step": "review-gate", "fields": { "max_rounds": 2 } },
    { "op": "insert", "after": "contract", "new": { "id": "glossary", "type": "skill", "skill": "page-dialect" } }
  ]
}
```

- Three operations: `remove` a step, `set` fields on a step (a null removes the field), `insert` a new step `after` or `before` another. A step inside a fan-out is named by its id like any other.
- `base` is the shipped version the edits were written for. When the plugin ships another version the start stops, so the edits are read against the new workflow before they apply.
- The result is checked like a shipped workflow, so an edit cannot remove the step a gate returns to or leave a check gate without its check.
- A run keeps the workflow it started with; an edit applies to the next run.

## Not decided here

- The default of `profile.review.contract` and `profile.review.commit` per autonomy level. Proposed: `operator` for the contract at the delegated level and `check` above it; `check` for the commit unless the story's risk is high.
- Whether `manual` and `research` need run state at all, or only a log line. Built with run state, like the other two.
- The expression language is the smallest that covers the tables above; anything more waits for a need.
- In `discovery`, ingest is one step whose skill handles its own batch, since the list of new sources is not in the run; the check after it holds that nothing is left.
