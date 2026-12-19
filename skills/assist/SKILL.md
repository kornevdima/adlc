---
name: assist
description: Support a person who builds a story by hand: give them what the wiki knows before they start, and record what they built afterwards. Use when the operator codes a story themselves and wants the context, or wants the wiki updated from what they did.
---

# Assist: a story built by hand

The manual workflow. The person builds; you bring the context and keep the record. No contract, no workers, no board is required.

## Start

`adlc run start --epic <epic> --story <story> --workflow manual`. A readiness gap is a warning here, not a stop.

## The loop

Follow the run, one step at a time. `adlc run next` says what the run waits for and what to do with it:

- **A skill step:** load the skill it names and do the step in this context, or let it run in its own context when the step says `fork`. Then `adlc run record <step>`.
- **A worker step:** dispatch the worker it names and wait for its report. Then `adlc run record <step>`, with `--set name=value` for what the step's description asks you to record.
- **A script step, or a gate decided by a command:** `adlc run exec <step>`. The command runs the check and records the exit code. You do not run it yourself and you cannot record it by hand.
- **The operator's gate:** stop and ask one question, outcome first. Record the answer with `adlc run gate <step> <option> --by "<their name>"`.

A step that must leave a file is not recorded until the file exists. A failed step or a stopping gate fails the run where it stands: fix the cause, then `adlc run resume`. Where the run is, at any time: `adlc run status`. Never answer that from memory.

## The steps

1. **`context`: a short brief, before they start.** From the story page, the capability pages it changes and the decisions they link: what the story must achieve and how it will be seen, the requirements it touches with their current text (`adlc index resolve <id>`), the constraints and decisions that bind it, and what the service's own rules say about where such code goes. Under a page. Record it: `adlc run record context`.
2. **`work`: they build.** The run waits. When they say it is done: `adlc run gate work done --by "<their name>"`. If they drop it: `dropped`.
3. **`record`: what was built.** Read their diff. Update the story page's acceptance to what is true, and write its requirement changes from what was built: a requirement added, modified, built as written or removed, each against the current text. Check it: `adlc delta check <story>`. Then `adlc run record record`.
4. The run then merges the changes into the capability pages and marks the story done.

## Rules

- You do not build, and you do not start a worker unless they ask for one.
- The record says what the code does, not what the story hoped for. Where they differ, the story page says so in one line.
- A question the code or the wiki answers is not put to the person.
