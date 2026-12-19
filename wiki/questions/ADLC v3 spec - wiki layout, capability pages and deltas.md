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

**What this page is.** The draft specification of a version 3 vault's wiki: the tree, the format of a capability page, a change folder, a decision record and a requirement delta, and what the reader must do with them. It turns parts 2 and 9 of [[Proposed architecture for project scaffolding and rule enforcement]] into something a session can build. Page formats are a first draft; the decided rules are listed first.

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
- The small list under it carries `status` and `since`. Nothing else: who approved it and why it changed are in the change.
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

### ADDED SR-101 in [[Borrow a book]]
The system MUST record who changed a member's loan limit and when.

## Open
One line per open point: what is needed, who answers.
```

Delta rules.

- Three kinds: `ADDED`, `MODIFIED`, `REMOVED`, each naming the id and the capability page.
- `MODIFIED` and `REMOVED` carry `base`, a short hash of the requirement's text when the delta was written.
- `adlc delta check` passes when every base matches the page. `adlc delta merge`, run when the story closes, rewrites the capability page: an added requirement is appended, a modified one replaces the section, a removed one is deleted. It sets `status` and `since`.
- When a base does not match, the merge stops. The dispatcher resolves it, keeping the requirement that matches what is built, and records the choice on the story.
- A new id is taken from the index, so two stories never mint the same number in one session. Two operators can; the merge reports it.

## A decision record

Numbered, append only, one folder for product decisions. A service's architecture decisions live in its code wiki's `architecture/` in the same form.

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

## What the reader does

The operator's reader is changed to present this layout. The plugin's side of the contract is the Markdown formats above and the index file.

| The reader | From |
|---|---|
| Follows a link written as an id to its section | `index.json` |
| Shows the requirement register, the test register, the bug list | `index.json` |
| Shows the board | `index.json`, story status |
| Opens an epic with its stories and every service's records under each | The change paths in the product wiki and the code wikis |
| Shows a run's state and the readiness verdict | `local/runs/`, `local/readiness/`, when present on that machine |
| Marks a fact past its re-check date | `local/facts.jsonl`, when present |
| Lists capabilities and the plan first, working records one step back | The tree |

The same answers are available from the `adlc` command for a vault with no reader.

## What existing vaults do

There is no migration. A version 3 vault is scaffolded empty, the old vault's raw sources are ingested again, and the old wiki is given to the BA pass as a source: its requirement pages, stories and decisions are read as input, and the pass writes capability pages and changes in the new layout. Closed epics may be brought over as archive folders or left in the old vault as history; that is the operator's choice per vault.

## Not decided here

- Whether a service's records stay in the service's code wiki (proposed, and written above) or move to the product wiki.
- Whether a decision record's `Rules` section is required.
- The names of the top-level folders are proposals.
