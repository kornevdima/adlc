---
name: research
description: Research a topic and file what was found: a plan of questions, source pages read in full, and a synthesis. Use when asked to research, investigate, compare options or find out how something is done elsewhere.
---

# Research: one topic to filed pages

The research workflow. Its outcome is source pages, each written from a page that was read in full, and one synthesis page.

## Start

`adlc run start --workflow research --input topic="<the topic>"`. Add `--input broad=true` when the topic is wide enough that the operator should see the questions first.

## The loop

Follow the run, one step at a time. `adlc run next` says what the run waits for and what to do with it:

- **A skill step:** load the skill it names and do the step in this context, or let it run in its own context when the step says `fork`. Then `adlc run record <step>`.
- **A worker step:** dispatch the worker it names and wait for its report. Then `adlc run record <step>`, with `--set name=value` for what the step's description asks you to record.
- **A script step, or a gate decided by a command:** `adlc run exec <step>`. The command runs the check and records the exit code. You do not run it yourself and you cannot record it by hand.
- **The operator's gate:** stop and ask one question, outcome first. Record the answer with `adlc run gate <step> <option> --by "<their name>"`.

A step that must leave a file is not recorded until the file exists. A failed step or a stopping gate fails the run where it stands: fix the cause, then `adlc run resume`. Where the run is, at any time: `adlc run status`. Never answer that from memory.

## The steps

1. **`plan`.** Three to seven questions that together answer the topic, and for each, where to look first. Record them: `adlc run record plan --set questions='["<question>", ...]'`.
2. **`plan-gate`,** only for a broad topic: the operator accepts or changes the questions.
3. **`answer`,** once per question, at the same time: `answer-question` runs in its own context and files a source page for each page it read.
4. **`verify`.** Check every claim the answers make against a source page. A claim that rests on a search excerpt, or on a page nobody read, is dropped.
5. **`synthesize`.** One page under `wiki/sources/` or `wiki/guides/`: the answer to the topic first, then what each question found, what the sources disagree on, and what is not known.

## Where to look

GitHub first, read as files: official documentation repositories, a tool's own repository, repositories in wide use. A website when the material is not on GitHub. A search result tells you where to read; it is never a source.

## Rules

- Every claim carries its address and the date it was read.
- A source's own claims about itself are marked as such.
- The budget follows the question: a narrow one needs one good source, a contested one needs the two sides.
