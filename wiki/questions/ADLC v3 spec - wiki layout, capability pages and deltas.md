---
type: synthesis
title: "ADLC v3 spec - wiki layout, capability pages and deltas"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - specification
  - knowledge-management
  - wiki-structure
status: draft
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[Knowledge Management in AI-Enabled SDLCs]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[ADLC v3 spec - workflows]]"
sources:
  - "[[openspec-concepts]]"
  - "[[github-gh-aw-repository-knowledge-layout]]"
  - "[[github-docs-copilot-memory-and-instructions]]"
---

# ADLC v3 spec - wiki layout, capability pages and deltas

**What this page is.** The specification of a version 3 vault's wiki: the tree, the format of a capability page, a change folder, a decision record and a requirement delta, and what the reader must do with them. It turns parts 2 and 9 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. The page formats, the index, the delta check and merge and the lint are built (work package 2 of [[ADLC v3 implementation plan]]): templates in `templates/pages/`, the parser in `adlc/pages.py`, a fixture vault in `evals/_fixtures/v3-library/`. The reader's part is not built. The decided rules are listed first.

## Rules that are decided

- A requirement is a section of its capability page. The register of all requirements is generated.
- A story's records live in its epic's change folder and are archived with it.
- Pages are plain Markdown for content. Registers, the board and links by id are data from the index.
- The BA pass drafts the capability list from the PRD and the domains, and the operator approves it before any requirement is written.
- A page shows the current state only. History is in the change that made it and in the archive.

## The tree

```
wiki/
├── product/          prd.md, context.md, one page per domain
├── capabilities/     one page per capability
├── changes/
│   ├── <EPIC-ID>/
│   │   ├── <EPIC-ID>.md                 the epic: goal, rulings, gate verdicts, as built at close
│   │   └── <STORY-ID>/
│   │       ├── <STORY-ID>.md            the story: acceptance, requirement changes, open points
│   │       ├── contract.md
│   │       ├── review.md
│   │       └── verification.md
│   └── archive/<EPIC-ID>/               a closed epic, moved whole
├── decisions/        DEC-0001 <title>.md, numbered, append only
├── guides/           user docs, tutorials, runbooks
├── sources/          one page per ingested source
└── meta/             the upstream ledger, the log
```

A service's code wiki uses the same change path for that service's records: `changes/<EPIC-ID>/<STORY-ID>/` with its own contract, review and verification, plus `architecture/` for the service's drivers, domain model and decision records. The epic page links each service's folder.

No folder holds a register. No page is a generated list.

## A capability page

One page per capability, named by what a user can do. It is the page a person opens to understand a feature.

```markdown
---
type: capability
title: "Borrow a book"
domain: "Lending"
status: live            # planned | in-progress | live | retired
owner: "product"
---

# Borrow a book

## Purpose
Two or three sentences a newcomer can read: who uses this and what it lets them do.

## Plan and status
What is built, what is in flight (links to the changes), what is next.

## Requirements

### FR-101 Borrow an available book
The system MUST let a member with no overdue loan borrow a book that is on the shelf.

- status: implemented
- since: EPIC-901

#### Scenario: a book on the shelf
- GIVEN a member with no overdue loan
- WHEN they borrow a book that is on the shelf
- THEN the loan is recorded and the due date is shown

#### Scenario: an overdue loan
- GIVEN a member with an overdue loan
- WHEN they try to borrow a book
- THEN they are told which loan is overdue, and no loan is recorded

### NFR-101 Checkout time
A checkout MUST complete within 2 seconds at the 95th percentile.

- status: specified
```

Format rules.

- A requirement heading is the id, a space and a short title. The id is `FR`, `NFR`, `SR` or `BR`, a hyphen and a number, never renumbered.
- The first paragraph is the requirement in one or two sentences with MUST, SHOULD or MAY. It states what a user or a downstream system can observe, not how it is built.
- The small list under it carries `status` and `since`. Nothing else: who approved it and why it changed are in the change. `since` is the epic whose story last wrote the requirement's text.
- A requirement is a level-3 heading under `## Requirements`. A level-3 heading there that is not an id and a title is reported by `adlc index build`.
- A scenario is a given, when, then list. A requirement without a scenario is allowed for a non-functional requirement that states its own threshold, sample and instrument.
- A lite page (the default) has the purpose, the plan and the requirements. A capability that crosses services, exposes a contract or handles personal data adds sections for those, and nothing forces them otherwise.

## A story and its requirement delta

The story page carries what it changes about the requirements.

```markdown
---
type: story
id: US-901
epic: EPIC-901
kind: feature
status: in-progress
services: [<service>]
---

# US-901 Let a member hold up to five loans

## Acceptance
...

## Requirement changes

### MODIFIED FR-101 in [[Borrow a book]]
base: 3f9a1c
The system MUST let a member with no overdue loan borrow a book that is on the shelf, up to five loans at once.

#### Scenario: a sixth loan
- GIVEN a member with five loans
- WHEN they try to borrow a book
- THEN they are told the limit, and no loan is recorded

### ADDED SR-101 Record who changed a loan limit in [[Borrow a book]]
The system MUST record who changed a member's loan limit and when.

## Open
One line per open point: what is needed, who answers.
```

Delta rules.

- Four kinds: `ADDED`, `MODIFIED`, `IMPLEMENTED`, `REMOVED`, each naming the id and the capability page as a plain link with no alias.
- `IMPLEMENTED` is for a requirement the story builds as the page already states it. It carries `base` and no text, and the merge sets the requirement's status and `since` and leaves its text alone. Without it a requirement written as `specified` at discovery would never become `implemented`.
- `ADDED` carries the new requirement's title between the id and `in`. `MODIFIED` may carry one, which renames the requirement; without one the title stays.
- `MODIFIED`, `IMPLEMENTED` and `REMOVED` carry `base` as the first line under the heading: the short hash of the requirement when the delta was written. The hash covers the title, the statement and the scenarios. It leaves out the `status` and `since` lines and blank lines, so a change of status does not move a base. `adlc index resolve <id>` prints it.
- `adlc delta check <story>` passes when every base matches the page, every added id is free, and every modified or removed id is on the page the delta names. `--all` checks every open story not yet merged, and notes a requirement that two of them change.
- `adlc delta merge <story>`, run when the story closes, rewrites the capability page: an added requirement goes at the end of the requirements section, a modified one replaces its section, a removed one is deleted. It writes `status: implemented` and `since: <the story's epic>`, sets `merged: <date>` in the story's frontmatter and rebuilds the index. A second merge of the same story changes nothing.
- When anything in a story's delta fails the check, the merge stops and writes nothing, not even the changes that were fine. The dispatcher resolves it, keeping the requirement that matches what is built, rewrites the delta on the new base and records the choice on the story.
- A new id is taken with `adlc index next <prefix>`, which counts the capability pages and the open stories' deltas, so two stories never mint the same number in one session. Two operators can: the index build reports an id two open stories add, and the merge stops on an id that already exists.
- Until its story merges, an added requirement is in the index with the status `proposed` and the story page as its place, so a link to it resolves.

## A domain page and its terms

`product/<Domain>.md` says what the domain is responsible for and holds the project's terms: a `## Terms` section, one line per term, `- **Term**: its definition`. A term is defined on one domain page; the index reports one defined twice with different words. A project that writes in a second language adds a `## Terms in translation` table, the term first, then a column per language. `adlc index build` reads both into the index's `terms`, and `adlc index glossary` prints them with the id families, the tree of domains, capabilities and requirements, and a line for every id. No glossary page is committed.

## Closing an epic

An epic is closed when every one of its stories is done. The command does it when the last one is marked done: the epic's status becomes `done` and `changes/<EPIC-ID>/` moves to `changes/archive/<EPIC-ID>/`, in the product wiki and under the same path in each service's code wiki. An epic page that appears again outside the archive is reported by the index as an id on two pages.

## A decision record

Numbered, append only, one folder for product decisions. A service's architecture decisions live in its code wiki's `architecture/` in the same form. A ruling on a tool or a vendor is a decision record with four more frontmatter lines: `scope: governance`, `tool`, `use_case` and `expires`. The index reports a governance record that names no tool or purpose, or whose date does not parse.

```markdown
---
type: decision
id: DEC-0007
status: accepted          # proposed | accepted | superseded
decided_by: "the operator"
decided_on: 2026-12-19
evidence: "[[US-902]]"
superseded_by:
---

# DEC-0007 A loan is renewed once

## Context
## Decision
## Alternatives considered
Each with why it was not chosen.
## Consequences

## Rules
The decision restated as MUST and MUST NOT lines an agent can follow.
```

A record is never edited after it is accepted; a change of mind is a new record that supersedes it.

## Links

A link to anything with an id is written as the id alone, `[[FR-101]]` or `[[US-901]]`. The index maps the id to its page and section. The reader and `adlc index resolve` follow it. In an editor that knows nothing of the index the link shows as unresolved text, which is accepted: the page still reads.

A link to a page without an id is an ordinary wikilink to its file name.

## The index and the checks

`adlc index build` reads every capability page, every epic and story folder under `changes/` and `changes/archive/`, and every decision record, and writes `.adlc/local/index.json`. Every other `index`, `delta` and `lint` command rebuilds it first, so it is never read stale.

- **An entry** has the kind (`requirement`, `epic`, `story`, `bug`, `decision`), the page, the title and the status. A requirement adds its section, capability, `since` and `base`. A story adds its epic, services, the records present in its folder, its changes and its merge date. An archived epic or story is marked.
- **A story's status** is whatever its frontmatter says. The board orders the columns `planned`, `ready`, `in-progress`, `review`, `blocked`, `done`, then any other status by name. A story with `kind: bug` is in the bug register.
- **`adlc index build` reports and exits 1 on:** an id on two pages, an epic folder with no epic page, a story folder with no story page, a story whose frontmatter names another epic than its folder, a capability page with no requirements section, a heading that does not parse.
- **`adlc index register <name>`** prints `requirements`, `stories`, `bugs`, `epics`, `decisions`, `approvals` or `tests`. `approvals` is the decision records with `scope: governance`, each with its tool, purpose and review date, marked `soon` or `expired`; `--tool <name>` narrows it to one vendor. The test register is empty until a later package fills it.
- **`adlc index board`** prints the stories of each open epic by status; `--all` adds archived epics.

`adlc lint` runs three checks over the wiki, or over the files and folders it is given.

| Check | What it reports | Not checked |
|---|---|---|
| `writing` | The writing checker's findings marked `fix`; `--strict` adds the ones marked for review | `log.md` |
| `history` | History kept in a page: a dated update block, "superseded by", "(was ...)" | `changes/archive/`, `decisions/`, `sources/`, `meta/` |
| `links` | A link written as an id that the index does not hold | `changes/archive/`, `sources/` |

After a merge removes a requirement, a link to its id from an open page is a `links` finding: the page still describes something that is gone.

## What the reader does

The operator's reader is changed to present this layout. The plugin's side of the contract is written down in `references/reader-contract.md` in the plugin (work package 8 of [[ADLC v3 implementation plan]]): the files, the paths, what each view reads, and how the files are versioned. The reader's own work is on [[Reader work for ADLC v3]], as stories for its backlog. The table below is the short form.

| The reader | From |
|---|---|
| Follows a link written as an id to its section | `index.json` |
| Shows the requirement register, the test register, the bug list | `index.json` |
| Shows the board | `index.json`, story status |
| Opens an epic with its stories and every service's records under each | `index.json`: each story's `records` and `service_records` |
| Shows a run's state and the readiness verdict | `local/runs/`, `local/readiness/`, when present on that machine |
| Marks a fact past its re-check date | `local/facts.jsonl`, when present |
| Lists capabilities and the plan first, working records one step back | The tree |

The same answers are available from the `adlc` command for a vault with no reader.

## What existing vaults do

There is no migration. A version 3 vault is scaffolded empty, the old vault's raw sources are ingested again, and the old wiki is given to the BA pass as a source: its requirement pages, stories and decisions are read as input, and the pass writes capability pages and changes in the new layout. Closed epics may be brought over as archive folders or left in the old vault as history; that is the operator's choice per vault.

Built (work package 7 of [[ADLC v3 implementation plan]]): `adlc sources vault <folder>` lists what the old vault holds by id, the discovery workflow takes the old vault as its `old_vault` input, and its `ids-kept` gate stops the run while a requirement id of the old vault is neither in the new wiki nor dropped by a person's word. Nothing copies a page: the BA pass writes each one in the new layout.

A service's records stay in the service's code wiki, and are committed with its code, also when the service is a worktree of the vault's repository. Ruled on 2026-12-19.

## Not decided here

- Whether a decision record's `Rules` section is required.
- The names of the top-level folders are proposals.
