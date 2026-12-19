---
name: discover
description: Turn sources into an approved backlog: ingest what was dropped in, write the PRD, agree the capability list, then write capability pages, each service's architecture and the epics and stories. Use for a new project, a new batch of sources, or to bring an older vault into the version 3 layout.
---

# Discover: from sources to an approved backlog

The discovery workflow. Its outcome is a capability list the operator approved, a capability page for each, and epics with stories that each say which requirements they change.

## Start

1. Put the sources in `.raw/`. They are never changed. `adlc sources status` lists what is new or changed since the last ingest.
2. An older vault is a source too. `adlc sources vault <its folder>` lists every page in it that has an id, by kind: its requirements, stories and decisions are read as input, and its closed epics are brought over as archive folders or left behind, as the operator chooses.
3. `adlc run start --workflow discovery`, with `--input old_vault="<its folder>"` when there is an older vault.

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
| `baseline` | A note of the capability pages that exist as the run starts |
| `ingest` | One page per new or changed source under `wiki/sources/`, by `ingest-source`, once per source. After each: `adlc sources record <file> --page <page>` |
| `sources-recorded` | A check that nothing under `.raw/` is left unrecorded |
| `product` | `wiki/product/prd.md` and the domain pages |
| `capabilities-draft` | The whole capability list, one line each, shown to the operator. Record it: `adlc run record capabilities-draft --set capabilities='["<name>", ...]'` |
| `capabilities-untouched` | A check that no capability page was written yet. A failure stops the run |
| `capabilities-gate` | The operator's approval of the list |
| `capability-page` | One capability page per approved capability, with its requirements and scenarios |
| `capabilities-match` | A check that the pages are exactly the approved list |
| `ids-kept` | With an older vault: a check that each of its requirement ids is in this wiki |
| `service-architecture` | Each service's drivers, domain model and decision records in its code wiki |
| `architecture-gate` | The operator's ruling on the services' architecture: one question per service, with what its method reported as open. A rejection runs the architecture step again |
| `backlog` | Epic folders and story pages under `wiki/changes/`, each story with its requirement changes |
| `backlog-fits`, `index-clean`, `links-resolve` | Checks: every story's changes fit, every id parses once, every link by id resolves |
| `commercial-check` | A check that no effort, staffing or rate figure was copied from a statement of work |
| `questions-answered` | A check that no story carries a line that starts with `Blocking:` under its `## Open`. When it fails, put each such question to the operator, one at a time; write the answer where it belongs (a requirement, the story, a proposed decision), take the line out, then `adlc run resume` |
| `backlog-gate` | The operator accepts the backlog and names the first release |

## Rules

- The capability list is the operator's to approve. Put it to them as a list of what a user can do, not as a document structure.
- A requirement keeps the id it had in a source or an older vault. A new one takes its id from `adlc index next <prefix>`. One that is not carried over is dropped by the operator's word, never silently: `adlc sources drop <id> --why "<reason>" --by "<their name>"`.
- The capability list is the whole list, with the capabilities the vault already has: the pages must match it exactly.
- A capability page that many stories will change gets its requirements written once, here. After that only a story's merge changes them.
- Independent items run at once: sources, capability pages, services.

## Report

The capabilities approved, the pages written, the epics and stories with their count, what the sources did not answer, and what the operator must still decide.
