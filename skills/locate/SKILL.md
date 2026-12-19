---
name: locate
description: How to find a page, a requirement, a story or a decision in an ADLC vault: by id through the index, by register, then by search. Loaded by anything that needs to find something in the wiki; not something a person runs.
user-invocable: false
---

# Locate

Find things in this order. Stop at the first that answers.

## 1. By id

`adlc index resolve <id>` prints the page, the section, the status and, for a requirement, its capability and its base hash. `--json` gives the file's full path.

It works for a requirement (`FR-101`), a story (`US-901`), an epic (`EPIC-901`) and a decision (`DEC-0007`). A requirement that an open story adds resolves to that story, with the status `proposed`.

## 2. By register

When you do not have the id:

- `adlc index register requirements` (also `stories`, `bugs`, `epics`, `decisions`, `approvals`); `--status <status>` narrows it.
- `adlc index glossary` prints what the project's words mean: what each family of ids is, the domains with their capabilities and terms, and one line for every id. `adlc index glossary <term or id>` prints one definition and where it lives. Read it before you ask what a word of the project means.
- `adlc index board` shows each open epic's stories by status; `--all` adds archived epics.
- The capability pages are the map of the product: list `wiki/capabilities/` and read the `Purpose` of the one that fits.

## 3. By search

- The project's code search tool, when it names one, also searches prose: ask it for documentation, not code.
- Otherwise search the wiki for the words a person would have used, then read the page; do not answer from a search excerpt.
- `wiki/sources/` holds what was ingested. A source page says what its source says and where it is silent.
- A closed epic is under `wiki/changes/archive/`. It is history: it says why something changed, not what is true now.

## What to give back

The page and the section, as a link by id when there is one. Say which of the three ways found it, and say plainly when nothing was found: a guess at a page name is worse than "not in the wiki".

Count with a literal search only when the question is "how many places": then give the count and the command.
