---
type: module
title: "Workers and the dispatch pipeline"
path: "agents/"
created: 2026-10-22
updated: 2026-12-19
tags:
  - architecture
  - module
  - workers
status: active
related:
  - "[[Plugin architecture overview]]"
  - "[[Skills and routing]]"
  - "[[Hooks and host adapters]]"
  - "[[Tester edits app code to prove a test bites]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
---

# Workers and the dispatch pipeline

Eight worker definitions in `agents/`, each under 4 KB. A worker is kept for a stated reason, which its first lines give: a constraint that cannot coexist with another worker's, or a review that must be independent.

The table lists each worker and why it is separate.

| Worker | Why it is separate | Its report ends with |
|---|---|---|
| `builder` | The only one that may change app code | `Status`, `Changed`, `Gates`, `Left running` |
| `tester` | Must never change app code; a test by the code's author proves less | `Status`, `Changed`, `Gates`, `Left running` |
| `reviewer` | Reviews a diff it did not write and never fixes | `Status`, `Verdict`, `Records`, `Left running` |
| `verifier` | Judges the running system and never fixes | `Status`, `Verdict`, `Records`, `Left running` |
| `design-reviewer` | An independent judgment of the built interface | `Status`, `Verdict`, `Records` |
| `deployer` | Acts outward only under an authorisation that names the action | `Status`, `Records`, `Left running` |
| `census` | Re-derives the dispatcher's own claims and is expected to refute them | `Status`, `Records` |
| `method-worker` | A method that needs its own context; it loads the method skill its dispatch names | `Status`, `Records` |

## What every worker shares

One copy of the shared rules: the skill `worker-rules`, preloaded by each definition through its `skills` field. A test fails when a definition repeats one of them.

## The pipeline

The delivery workflow, `workflows/delivery.json`, sets the order, and the session follows it with `adlc run next`. Per service the story touches: build, snapshot, test when the service has an end-to-end layer, the footprint check, review, the review gate (back to build on changes requested, at most three rounds), the design review and its gate when the project has a design system (back to build on changes requested), the cheap gates, verify and its gate when the service has an app to run (back to build on a failure). Then every gate command of each touched service is run again by the engine, the commit gate, the commit by the dispatcher, the merge of the story's requirement changes, and the close. No worker starts, skips or reorders a step. Closing the last open story of an epic closes the epic and moves it to the archive. The `deployer` is outside the workflow: the dispatcher sends it only on the operator's word after the commit, with their authorisation in the packet.

## What holds a worker to its role

- **The access hook** refuses an edit of app code by any worker but the builder, `rm` in a worker, a read of an env file, and a write under `.adlc/` that is not the command's ([[Hooks and host adapters]]).
- **The hand-back check** refuses a report with a line missing, a record that does not exist, or a gate with no exit code.
- **The footprint check** after the tester is the second line: every path that changed since the builder's snapshot must be a test file ([[Tester edits app code to prove a test bites]]).
- **The engine** re-runs the gate commands itself before the commit, whatever a worker reported.

No definition has been dispatched in a live run yet.
