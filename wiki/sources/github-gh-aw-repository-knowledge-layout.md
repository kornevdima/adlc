---
type: source
title: "GitHub Agentic Workflows repository: how an agent-built codebase organises what it knows"
source_type: github-repository
author: "GitHub (github/gh-aw)"
date_published: 2026-12-19
url: "https://github.com/github/gh-aw"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, github, knowledge-management, agents-md, skills, decision-records, memory]
key_claims:
  - "The repository's agent instruction file is about 935 words: rules and a routing table, with everything else loaded on demand from skills."
  - "It keeps about 1,257 decision records in one numbered folder, each with a narrative part for people and a normative part in RFC 2119 terms."
  - "A decision record names its deciders, and an agent is listed among them."
  - "It documents three memory stores with different lifetimes: a cache with seven-day retention, files on a dedicated git branch, and a managed comment on the issue or pull request."
  - "It caps what must fit at the front of an instruction file and puts examples and detail after."
---

# GitHub Agentic Workflows repository: how an agent-built codebase organises what it knows

`github/gh-aw` is GitHub's own repository for its agentic workflows tool, with about 5,900 stars and commits on the day it was read, 2026-12-19. It is a working codebase in which agents do much of the development, so its layout is practice and not a proposal. The file tree, the `AGENTS.md` file, one decision record and the memory pattern page were read through the GitHub API.

## A short always-loaded file and a routing table

The root `AGENTS.md` is about 935 words. It says what to load: only `AGENTS.md` (rules and routing) and `SKILL.md` (capabilities) at the start, and task-specific guidance lazily through local skills. It holds eleven critical rules that always apply, then a table that maps a task to a skill directory ("workflow review" to one skill, "documentation" to another, and so on). The repository has about 197 files under `.github/skills`.

One of the critical rules is about the file itself: a prompt-file query may expose only the first 8,000 bytes, so the objective, the mandatory constraints, the task routes, the verification and the stop conditions are kept within 7,500 bytes, with examples and detail after.

## Decision records for two readers

`docs/adr/` holds about 1,257 records named by number and slug. The record read has two parts:

- **Part 1, narrative, for people:** context, decision, the alternatives considered with why each was not chosen, consequences (positive, negative, neutral).
- **Part 2, a normative specification** in RFC 2119 terms, ending with a conformance section.

The header gives the date, the status and the deciders, and the deciders listed are a person and an agent.

## Where other knowledge sits

- `specs/`: specifications by topic, some with a compliance folder beside them.
- `scratchpad/`: developer notes by topic (architecture, code organisation, naming, command patterns).
- `research/`: research notes.
- `docs/src`: the published documentation site.
- `.changeset/`: one file per change for the changelog.

## Three memory stores by lifetime

The table is from the repository's memory pattern page.

| Store | Best for | Where it lives |
|---|---|---|
| Cache memory | Temporary state, short-term caching | The build cache, seven-day retention |
| Repo memory | Historical data, trends, long-lived state | Files on a dedicated git branch |
| Comment memory | Follow-up context on one issue or pull request | A managed comment on that item |

The decision record on comment memory explains a design choice that bears on agent-kept records: memory is given to the agent as ordinary local Markdown files, placed before the run and synced back after it, because an agent asked to call a tool to save memory forgets, does it inconsistently or saves only the end of the run. It also records the cost: memory files always injected into the context grow the prompt even when they are not relevant.

## What was not read

> [!gap] Only one of about 1,257 decision records was read, so the two-part form is confirmed for that record and not for all. The skills, the specs and the scratchpad pages were seen as file names only.

## Related

- [[Knowledge Management in AI-Enabled SDLCs]]
- [[agents-md-spec]]
- [[madr-markdown-decision-records]]
- [[nygard-documenting-architecture-decisions]]
