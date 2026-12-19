---
name: ba-prd
description: >
  Writes the product requirements document of a vault at wiki/product/prd.md, with the context
  page and one page per domain: purpose, users, what a user can do when the work is done, scope,
  non-goals, quality, open questions. Keeps the document at the why and the what; the how belongs
  to each service's architecture pages. It is the first step of discovery, written from the
  source pages, and it feeds the capability list.
---

# BA PRD

Writes the one page that says what the product is for and what it will do, for a reader who decides or builds. It comes first: the capability list, the capability pages with their requirements and the backlog are all drawn from it. A vault has one PRD.

## Reference files

Read before processing input:
- `references/ba/ba-suite-orientation.md` for the shared conventions
- `references/writing-style.md` for the sentences; the PRD is read by people who did not write it

## Scope boundaries

**This method covers:** `wiki/product/prd.md`, `wiki/product/context.md` and one page per domain, `wiki/product/<Domain>.md`, written in the product step of discovery.

**This method does not cover:**
- the capability list and the capability pages with their requirements (the next discovery steps)
- epics and stories (ba-user-story-factory, from the capability pages)
- architecture: drivers, domain model, decision records (the architecture method, in each service's code wiki)
- business cases and solution assessments (each a proposed decision record)

## Input handling

Input: the source pages under `wiki/sources/` that the dispatch names, never the raw files, and each accepted ruling on a tool (`adlc index register approvals --status accepted`), whose compliance scope may require something of the product.

What each kind of source adds:

| Source | Effect |
|---|---|
| Interviews and intake notes | Purpose and outcome in the product owner's words, cited |
| A stakeholder analysis | The users section names roles, not an undifferentiated "user" |
| A statement of work or a proposal | Scope and non-goals; its effort, staffing and price figures are left out |
| An older vault given as a source | What was already decided, with its ids kept |

Clarification rule: if the sources disagree on who the product is for, ask one question naming the two readings; otherwise proceed and list the disagreement under open questions.

## Processing steps

### Step 1: Purpose

One paragraph: the problem, for whom, and how one would notice it is solved. Every sentence cites a source page. No mechanism, no technology.

### Step 2: Users

One line per role: who they are, what they come to the product for, roughly how many when a source says. Roles, never names.

### Step 3: What a user can do when the work is done

The outcomes, in the user's words, one line each, grouped by role. Each line cites its source page. The capability list is drawn from this section: every outcome must land in exactly one capability.

### Step 4: Scope

What the product covers, in plain words.

### Step 5: Non-goals

What a source asked for, or a reader might expect, that the product will not do, each with the reason in one line. A non-goal with no reason is an open question, not a non-goal.

### Step 6: Quality

The thresholds the sources state: how fast, how many, how available, what must be protected. Only what a source states; a number nobody gave is an open question. These become `NFR` and `SR` sections on the capability pages.

### Step 7: Open questions

What the sources do not settle, one per line, each naming who can answer it and what it blocks. Two sources that disagree are an open question.

### Step 8: The context page and the domain pages

`context.md`: the services, the outside systems, and who depends on whom, as a list or a Mermaid diagram. One page per domain: what it is responsible for, the services that implement it, its relations to the other domains, and a `## Terms` section with one line per term, `- **Term**: its definition`.

## Output specification

The page `wiki/product/prd.md`:

```markdown
---
type: product
title: "Product requirements"
status: draft
---

# Product requirements

## Purpose
## Users
## What a user can do
## Scope
## Non-goals
## Quality
## Open questions
```

Rules:
- The page holds the current state only; no dated update blocks.
- The how stays out: no component names, no technology choices, no data model.
- A link to anything with an id is the id alone; every table has a lead-in; totals as numbers.
- No office file is written here. The `export` skill renders one from the page on request.

## Quality checklist

- [ ] Every sentence in Purpose and in the outcomes cites a source page
- [ ] Users are roles; no person is named
- [ ] Each non-goal has a reason
- [ ] No mechanism, component or technology appears
- [ ] Open questions name who answers and what each blocks
- [ ] No effort, staffing, rate or budget figure from a statement of work
- [ ] `adlc lint wiki/product/prd.md` reports no finding to fix
