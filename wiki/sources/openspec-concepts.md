---
type: source
title: "OpenSpec: concepts (specs as the source of truth, changes as folders)"
source_type: official-documentation
author: "Fission-AI (OpenSpec maintainers)"
date_published: 2026-12
url: "https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, spec-driven, knowledge-management, requirements, changes, deltas, brownfield]
key_claims:
  - "Knowledge is split into two areas: specs, which describe how the system currently behaves, and changes, which are proposed modifications."
  - "Specs are organised by domain, one folder and one spec page per capability, with the requirements and their scenarios inside that page."
  - "A change is a folder holding a proposal, a design, a task list and the delta specs for what it adds, modifies or removes."
  - "When a change is archived its deltas merge into the specs, and the change folder moves to an archive with its context."
  - "A spec is a behaviour contract, not an implementation plan."
  - "Rigor is progressive: a lite spec by default, a full spec for cross-team, contract, migration or security changes."
---

# OpenSpec: concepts (specs as the source of truth, changes as folders)

The concepts page of OpenSpec, a spec-driven development tool with about 77,000 stars on GitHub when read on 2026-12-19. The page was read from the repository: its philosophy, the specs section and the changes and artifacts sections. The delta-spec and archive sections were read in outline.

## Two areas

- **`specs/`** is the source of truth for how the system behaves now.
- **`changes/`** holds proposed modifications, one folder each, until they are merged.

The page gives the reason for the split: several changes can be in flight without conflict, a change can be reviewed before it touches the main specs, and archiving a change merges its deltas into the source of truth.

## Specs are grouped by capability, and requirements live inside the page

```
openspec/specs/
├── auth/spec.md
├── payments/spec.md
├── notifications/spec.md
└── ui/spec.md
```

The page suggests grouping by feature area, by component or by bounded context. One spec page has a purpose, then requirements, and each requirement has scenarios in a given, when, then form. Requirement strength uses the RFC 2119 words. There is no file per requirement: a reader opens the capability and sees its requirements together.

A spec holds observable behaviour, inputs, outputs, error conditions and external constraints. It leaves out internal names, library choices and step-by-step plans. The page's test: if the implementation can change without changing externally visible behaviour, the detail does not belong in the spec.

## A change is a folder

```
openspec/changes/add-dark-mode/
├── proposal.md     why and what
├── design.md       how
├── tasks.md        the checklist
└── specs/          delta specs, per capability touched
```

The page lists four benefits: everything for the change is in one place, changes run in parallel, the archived folder keeps the reasoning, and a folder is easy to review. The artifacts build on each other in the order proposal, specs, design, tasks, implementation.

## Two changes on the same requirement

From the tool's team workflow and workflows pages, read on the same day. Changes are separate folders and do not collide until they are archived. If two changes modify the same requirement, archiving the second conflicts in the capability's spec file; the page says to resolve it like any merge conflict, keeping the requirement that reflects reality, and calls the case rare. A bulk archive detects changes that touch the same spec, checks what is implemented and applies them in chronological order. Before archiving, the spec is made to match what the code does, because archiving makes the spec the record of truth.

## Stated philosophy

Four principles: fluid and not rigid, with no phase gates; iterative; easy, with minimal ceremony; and brownfield first, since most work modifies an existing system. Rigor is progressive: a lite spec by default (short behaviour-first requirements, scope and non-goals, a few acceptance checks) and a full spec for higher risk.

> [!gap] The "no phase gates" principle is the tool's own position and differs from gated delivery methods. The page gives no evidence for it, and it says nothing about governance, sign-off or audit.

## Related

- [[Knowledge Management in AI-Enabled SDLCs]]
- [[spec-kit-research]]
- [[kiro-specs-docs]]
- [[Agentic Lifecycle Methods Compared]]
