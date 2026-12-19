---
name: discover
description: Turn sources into an approved backlog: ingest what was dropped in, write the PRD, agree the capability list, then write capability pages, each service's architecture and the epics and stories. Use for a new project, a new batch of sources, or to bring an older vault into the version 3 layout.
---

# Discover: from sources to an approved backlog

The discovery workflow. Its outcome is a capability list the operator approved, a capability page for each, and epics with stories that each say which requirements they change.

## Start

1. Put the sources in `.raw/`. They are never changed. An older vault is a source too: give its path, and its requirement pages, stories and decisions are read as input.
2. `adlc run start --workflow discovery`

## The loop

Follow the run, one step at a time. `adlc run next` says what the run waits for and what to do with it:

- **A skill step:** load the skill it names and do the step in this context, or let it run in its own context when the step says `fork`. Then `adlc run record <step>`.
- **A worker step:** dispatch the worker it names and wait for its report. Then `adlc run record <step>`, with `--set name=value` for what the step's description asks you to record.
- **A script step, or a gate decided by a command:** `adlc run exec <step>`. The command runs the check and records the exit code. You do not run it yourself and you cannot record it by hand.
- **The operator's gate:** stop and ask one question, outcome first. Record the answer with `adlc run gate <step> <option> --by "<their name>"`.

A step that must leave a file is not recorded until the file exists. A failed step or a stopping gate fails the run where it stands: fix the cause, then `adlc run resume`. Where the run is, at any time: `adlc run status`. Never answer that from memory.

## What each step leaves

| Step | Leaves |
|---|---|
| `ingest` | One page per new source under `wiki/sources/`, by `ingest-source`, once per source |
| `product` | `wiki/product/prd.md` and the domain pages |
| `capabilities-draft` | A proposed capability list, one line each, shown to the operator. Record it: `adlc run record capabilities-draft --set capabilities='["<name>", ...]'` |
| `capabilities-gate` | The operator's approval. Nothing is written under `wiki/capabilities/` before it |
| `capability-page` | One capability page per approved capability, with its requirements and scenarios |
| `service-architecture` | Each service's drivers, domain model and decision records in its code wiki |
| `backlog` | Epic folders and story pages under `wiki/changes/`, each story with its requirement changes |
| `commercial-check` | A check that no effort, staffing or rate figure was copied from a statement of work |
| `backlog-gate` | The operator accepts the backlog and names the first release |

## Rules

- The capability list is the operator's to approve. Put it to them as a list of what a user can do, not as a document structure.
- A requirement keeps the id it had in a source or an older vault. A new one takes its id from `adlc index next <prefix>`.
- A capability page that many stories will change gets its requirements written once, here. After that only a story's merge changes them.
- Independent items run at once: sources, capability pages, services.

## Report

The capabilities approved, the pages written, the epics and stories with their count, what the sources did not answer, and what the operator must still decide.
