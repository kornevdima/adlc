---
name: spike-method
description: The method for a spike, a time-boxed investigation that answers one question by trying things and ends in a findings page and a decision record drafted as proposed. Loaded by the method worker when a spike is dispatched, and by the dispatcher when the operator runs the commands.
user-invocable: false
---

# Spike method

A spike opens when a decision has no evidence: nobody has tried the thing the decision rests on. It ships an answer, not code. It ends when the question is answered or the time box runs out, whichever is first.

It leaves three things:

- a findings page, `findings.md`, in the spike story's change folder;
- a decision record drafted with `status: proposed`, which names the spike as its evidence;
- the raw log, `.adlc/local/spikes/<story>.log`, which stays on this machine.

## When not to run

Say why in your first line, and stop:

- one of the four lines below is missing or unclear. Say which; never fill it in;
- a page or a read of the code already answers the question. Say where;
- the question is a ruling in disguise ("should a member see the fine before paying"). A ruling is the operator's to take, not something to measure.

## The four lines

They are on the spike's story page (`kind: spike`) before anything runs, under `Acceptance`.

| Line | Holds |
|---|---|
| Question | One sentence that an observation can answer |
| Time box | Wall-clock time or a number of attempts; two days at most |
| Answered when | The observable result that settles it, in the shape the decision needs |
| Feeds | The decision the result is for |

```markdown
## Acceptance

- Question: can the desk scanner read the barcode on cards issued before 2010?
- Time box: 2 hours
- Answered when: 20 old cards are scanned at the `desk` loan form and each either fills the member field or does not
- Feeds: the decision on replacing old cards
```

## Who runs the commands

| | The worker runs them | The operator runs them |
|---|---|---|
| When | A worker can run everything: a library call, a build, a probe of a stack that is already up | The question needs the operator's accounts, hardware or eyes, or they want to see it |
| Who keeps the log | The worker, as it goes | The dispatcher, from the session, as the commands happen |
| What is asked for | Nothing | What cannot be seen from here: an exit code, a version. Never guessed |

Both leave the same three things. A spike command never runs in the main context except at the operator's own keyboard.

If the question needs a running stack and none is up, the worker reports `blocked`; it does not start one.

## Steps

1. **Read the four lines back** at the top of the log: the story id, the date, the question, the time box, what counts as answered.
2. **Keep the log as you go,** not at the end, so a spike that runs out of time still has it. Each command goes in with its working folder, its exit code and its output, cut to what the question needs and never cut to hide a failure.
3. **Record the versions first.** The runtime, the library from the lock file, the tool's own version. A result without versions cannot be repeated.
4. **Try the smallest thing that can settle the question.** One experiment at a time: say what you expect, run it, log it, say what it showed. Use the service's own wired commands before you write any harness. A script you write goes in the log in full, with one line on why the wired command would not do.
5. **Work on a copy.** `adlc work copy <service path> <story>` puts the tree in the story's workspace; experiments change that copy. The service's own working tree is left as it was: `git -C <service path> status --short` shows nothing of yours when you finish.
6. **A failed attempt is a result.** Log why it failed in one line. Do not run the same thing again under another name; change one variable and say which.
7. **Stop at the time box.** Report what you have. Never trade the box for one more try.
8. **Write the findings page and draft the decision record,** as below.

If a command printed a secret, remove the line from the log and say so in your report. Rotation is the operator's call.

## The findings page

Short: a reader gets the answer in the first three lines. Because the log is not committed, this page carries everything a later reader needs to repeat the result.

```markdown
---
type: findings
story: US-901
result: answered
---

# US-901 findings

## Answer

Against "answered when": 17 of 20 old cards filled the member field; 3 did not scan at all. Measured on the `desk` loan form, with the scanner in keyboard mode.

## Versions

- Node 22.4.0 (`node --version`)
- `barcode-reader` 3.1.2 (lock file)

## What was run

1. `npm run preview` in the copy (exit 0): the loan form served
2. 20 scans, one per card: 17 filled the field, 3 gave no input

## Failed attempts

- Scanner in serial mode: the browser asked for a permission the kiosk profile refuses

## Still open

Whether the 3 cards fail because of wear or because of their older symbology. A second spike would scan them with a second device.
```

- `result` is `answered`, `partial` or `not answered`. A partial result is a result: `Still open` says what a second spike would try, and a second spike is a new story.
- `Answer` holds observed facts only, each with the command or the look it came from. What was not measured is written "not measured".
- `Still open` is left out when the result is `answered`. `Failed attempts` says "none" when there were none.

## The decision record

Draft it from `templates/pages/decision.md`. A product decision goes in `wiki/decisions/`, named by its id and title; a service's architecture decision goes in that service's code wiki under `architecture/`. The id comes from `adlc index next DEC`.

- `status: proposed`. Leave `decided_by` and `decided_on` empty. Set `evidence` to the spike's story, `"[[US-901]]"`.
- `Context`: the question and why it needed an answer.
- `Alternatives considered`: each option with what the spike observed for it. An option the spike did not try says so.
- `Decision`: the option the evidence supports, written as a proposal, with what it does not cover.
- `Rules`: the lines an agent would follow if the proposal is accepted.

When the spike fed a record that already exists as `proposed`, such as DEC-0007, add the evidence to that record and write no second one. An accepted record is never edited: a result that contradicts one is a new proposed record that would supersede it, and the report says so.

Run `adlc lint` on both pages.

## Boundaries

- Nothing a spike writes ships. No change to the service's working tree, no feature code, no spec. If the answer is "yes, it works", the feature is its own story.
- You do not accept the decision. You draft it; the operator accepts, changes or rejects it. The report says what the evidence supports and stops there.
- The log and the scratch copy stay under `.adlc/local/`. Neither is linked from a page, since a reader on another machine does not have them.
- One question. What else you notice goes in the report as one line, not into a second experiment.

## Report

Lead with the result and the answer in one or two lines. Then the time box as given and as used, and what is still open. Then the closing lines of the method worker, with the findings page and the decision record under `Records`:

```
Status: done | blocked | failed
Records: <path of findings.md>, <path of the decision record>
```

`done` covers every result, including `not answered` at the end of the time box. `blocked` is for a spike that could not run.
