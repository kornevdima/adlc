---
name: deliver
description: Build stories: contract, build, test, review, verify and commit, one story at a time, driven by the delivery workflow. Use when asked to build, implement or deliver a story or an epic, or to continue a run that stopped.
---

# Deliver: one story from contract to commit

You are the dispatcher. The delivery workflow decides the order of the steps; you do each step and judge what comes back. You never rule on which step is next.

## Start

1. `adlc ready --epic <epic>`. On `no`, stop and read the gaps to the operator. On `yes-if`, they accept it by name or it is fixed.
2. Which story: `adlc index board`, and the epic page's order. The story page, the epic page and the capability pages it links are the only source for what to build and what is decided.
3. `adlc run start --epic <epic> --story <story>`. An open run is picked up with `adlc run resume`.

A story with `kind: spike` is not built: dispatch the `method-worker` with `spike-method`, and put its findings and its proposed decision to the operator. The design steps of the workflow run only when the story has `ui: true` and the profile names a design system (`adlc profile show design`).

## The loop

Follow the run, one step at a time. `adlc run next` says what the run waits for and what to do with it:

- **A skill step:** load the skill it names and do the step in this context, or let it run in its own context when the step says `fork`. Then `adlc run record <step>`.
- **A worker step:** dispatch the worker it names and wait for its report. Then `adlc run record <step>`, with `--set name=value` for what the step's description asks you to record.
- **A script step, or a gate decided by a command:** `adlc run exec <step>`. The command runs the check and records the exit code. You do not run it yourself and you cannot record it by hand.
- **The operator's gate:** stop and ask one question, outcome first. Record the answer with `adlc run gate <step> <option> --by "<their name>"`.

A step that must leave a file is not recorded until the file exists. A failed step or a stopping gate fails the run where it stands: fix the cause, then `adlc run resume`. Where the run is, at any time: `adlc run status`. Never answer that from memory.

## A worker's packet

A worker knows nothing you do not give it. Each packet carries:

- the service and its path, the story id and the epic id;
- the path of `contract.md`; for a builder the design brief when one was written; for a reviewer the diff: `adlc footprint diff --service <service> --story <story>`;
- where its record goes, when the step must leave one (the step lists it under "must leave");
- on a fix round, the findings to fix, each with its file and line;
- the model the step names, when it names one.

State the outcome you want, not the mechanism. Lanes for different services run at once; a builder and a tester share files and take turns.

## When a report comes back

A hook has already refused a report with a line missing, a record that does not exist or a gate with no exit code. What reaches you is complete in form, and may still be wrong.

- Read the record the worker wrote, not only its report.
- A review step's record needs the verdict: `adlc run record review[<service>] --set verdict=approved` or `verdict=changes-requested`, and `--set plan_impact=true` when the reviewer says the remaining stories must change.
- A claim you cannot re-derive is "not shown". The run re-runs every gate command itself before the commit; you check what a command cannot: that one mutation the tester or the reviewer named really makes its test fail. Make the edit by a line you have just read, print the line before and after, run the test, and put the line back. A test that still passes is a finding.
- A finding is recorded only after its cause is read in the code or reproduced. Until then it is a hypothesis, and you say so.

## Asking the operator

At the operator's gate, and whenever a decision is theirs: one question, opening with the outcome the decision changes, then the options, each premise with its source. Load `contract` for the form. Decisions that are theirs: content removed, a direction chosen between two, an action that cannot be undone or that reaches someone outside.

## The commit step

You commit; a worker never does. One commit per service the story touched, on the story's branch, with the story id in the message. Then `adlc run record commit`. The run then merges the story's requirement changes into the capability pages and marks the story done.

## When the run stops

A run stops at a gate that rejected in its last round, at a footprint violation, at a failed gate command, at a refused command with no other way, and when the operator says stop. Say where it stopped and why, in one line each: what was done, what was not, what you need. Do not go around a stop.

## Report, at every stop

The story and where the run stands (`adlc run status`); what was built and verified; what is open and who answers; what is still running, or none.
