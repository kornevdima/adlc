---
type: synthesis
title: "Reader work for ADLC v3"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - reader
status: open
related:
  - "[[ADLC v3 implementation plan]]"
  - "[[ADLC v3 spec - wiki layout, capability pages and deltas]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
---

# Reader work for ADLC v3

**What this page is.** The work the operator's reader needs so that it presents a version 3 vault, written as nine stories the operator files in the reader's own project. Nothing here was changed in the reader's repository. The plugin's side is done: the contract is `references/reader-contract.md` in the plugin, and every story below names the file and the fields it reads and the `adlc` command that prints the same answer, so each can be checked against the command.

**Before any of them.** A reader that knows only the 1.3 layout shows a version 3 vault as plain pages with unresolved links wherever a link is an id. The pages still read. Stories 1 and 2 remove most of that.

## The stories

The table lists the stories in the order that gives a person the most first. Sizes are an estimate, not measured.

| # | Story | Reads | Check against | Size |
|---|---|---|---|---|
| 1 | Follow a link written as an id to its page and section | `.adlc/local/index.json`: `ids[<id>].page`, `.section` | `adlc index resolve <id>` | Small |
| 2 | Build the index when the file is missing or older than the pages | The pages, or a call to `adlc index build` | `adlc index build` | Small if it calls the command |
| 3 | Show the registers: requirements, stories, bugs, epics, decisions | `index.json`: `registers`, each id's entry | `adlc index register <name>` | Small |
| 4 | Show the board: each open epic's stories by status | `index.json`: story and bug entries, `epic`, `status`, `archived` | `adlc index board` | Small |
| 5 | Open an epic as one thing: its page, its stories, each story's records in the wiki and in every service's code wiki | `index.json`: `records`, `service_records` | `adlc index change <epic>` | Medium |
| 6 | Put capabilities first in navigation, each with its requirements, and working records one step back | `index.json`: `capabilities`; the tree | `adlc index capabilities` | Medium |
| 7 | Show where a run stands and the readiness verdict, when their files are on the machine | `.adlc/local/runs/<run>/state.json` and `workflow.json`; the newest `.adlc/local/readiness/<date>-<epic>.json` | `adlc run status`, `adlc ready --epic <id> --last` | Medium |
| 8 | Mark a fact past its date | `.adlc/local/facts.jsonl`: `recheck` | `adlc facts check` | Small |
| 9 | Check the `schema` number of every file it reads and refuse one it does not know, naming the file and the number | The `schema` field of each file | The schemas in the plugin's `schemas/` folder | Small |

## What each story must hold

1. **A link by id.** `[[FR-101]]` opens the capability page at the requirement's heading. A link whose id is not in the index is shown as plain text, not as a broken link to create. A requirement an open story adds resolves to that story's page.
2. **The index.** It is rebuilt, never edited and never merged. The reader does not commit it.
3. **Registers.** A register is a view. The reader has no page for one and does not write one.
4. **The board.** Columns in the order `planned`, `ready`, `in-progress`, `review`, `blocked`, `done`, then any other status by name. Archived epics only when asked.
5. **An epic as one thing.** `service_records` paths are from the vault root, since they point into the services' code wikis; every other `page` is from `wiki/`.
6. **Navigation.** Three entries by kind of reader: someone building (the capability and its change), the operator (the board, the gates, what is open) and someone reviewing (the change folder with every record).
7. **Run and readiness.** Both are one operator's files and are absent on another machine. The reader then shows the readiness line and the gate lines from the epic page's `Gates` section, which every checkout has.
8. **Facts.** Reading a fact does not confirm it; the reader shows the date and nothing else.
9. **Versions.** A field the reader does not know is ignored. A number it does not know stops that view, with a message.

## What the reader can drop

What a 1.3 vault needed and a version 3 vault does not have: the board page and the register pages as Markdown, the glossary's id tables, the hot cache, the per-folder index and changelog pages, and the frontmatter fields the plugin used to own on a story page.

## Not verified

- The reader's code was not read for this page. The sizes assume it already parses frontmatter and resolves wikilinks by file name.
- No reader has opened a version 3 vault. The fixture vault in the plugin, `evals/_fixtures/v3-library/`, is the smallest one to try it on.
