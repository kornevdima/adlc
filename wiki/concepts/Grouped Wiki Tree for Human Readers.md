---
type: concept
title: "Grouped Wiki Tree for Human Readers"
created: 2026-12-19
updated: 2026-12-19
confidence: low-medium
tags:
  - concept
  - information-architecture
  - wiki-structure
  - navigation
status: draft
related:
  - "[[SDLC Wiki Concerns]]"
  - "[[LLM Wiki Pattern]]"
  - "[[Knowledge Layer and Work Tracker Split]]"
  - "[[Lifecycle Artifacts and Decision Levels]]"
  - "[[Multi-Agent Communication Taxonomy]]"
sources:
  - "[[nngroup-flat-vs-deep-hierarchies]]"
  - "[[multi-agent-memory-architecture-perspective-2026]]"
  - "[[wiki-tree-structure-search-pass]]"
  - "[[backstage-system-model]]"
---

# Grouped wiki tree for human readers

Published guidance supports replacing a long row of top-level type folders with a few groups, a landing page per group, and the detailed registers one level down. It does not supply a tested layout for an agent-written delivery wiki. The comparison at the end of this page is an inference from that guidance, not a published result.

## What each approach recommends

The table lists each approach, what it says, what stands behind it and how sure this wiki is of the claim.

| Approach | What it recommends | Evidence behind it | Confidence |
|---|---|---|---|
| NN/g, flat versus deep (2013) | Avoid both extremes. Keep content few layers down, keep categories specific and non-overlapping, group a long list under headings, add a level only when one level cannot hold the categories or a category page adds context. Check with card sorting and tree testing. | Practitioner article with worked examples, no study cited. (Source: [[nngroup-flat-vs-deep-hierarchies]]) | medium |
| Menu breadth and depth research | Moderate breadth performs best; thematic grouping helps even very broad menus. | Research summaries seen in search results only; one older summary found breadth better than depth. (Source: [[wiki-tree-structure-search-pass]]) | low |
| Diataxis, complex hierarchies | Where the four doc types meet product areas or user types, nest them and give each level a landing page that is an overview, not a list of links. | Framework author's page; three fetches failed, so known from a search summary only. (Source: [[wiki-tree-structure-search-pass]]) | low |
| arc42 building block view | Describe the system in levels, each level opening only selected blocks of the one above, same template at every level, relevance before completeness. | Template documentation, search summary only. (Source: [[wiki-tree-structure-search-pass]]) | low |
| Backstage system model | Group components into systems and systems into domains; the grouping levels are optional. | Primary documentation already in the wiki. (Source: [[backstage-system-model]]) | medium |
| Requirement hierarchies | Link every lower requirement to a parent and keep the link in both directions. | One project's process and vendor guides, search summary only. No standard found that places functional requirements under features in the file tree. (Source: [[wiki-tree-structure-search-pass]]) | low |
| Agent memory, 2025 to 2026 | Keep a private layer per agent and a shared layer, with a rule that decides where each item is written; shared stores need coordination and access control. | One preprint abstract read, two more papers and vendor posts as search summaries. (Source: [[multi-agent-memory-architecture-perspective-2026]], [[wiki-tree-structure-search-pass]]) | low-medium |

## Numeric guidance

No source read in this pass gives a target number of top-level items or levels. (Source: [[nngroup-flat-vs-deep-hierarchies]])

- NN/g treats a 32-item list as hard to scan and a 16-item list as easier, and says specific content three levels below the home page takes too many clicks. These are examples in the article, not thresholds. Confidence: medium.
- Research summaries point to moderate breadth. Confidence: low.

> [!gap] No verified threshold
> A rule such as "at most seven top-level folders" or "at most three levels" is not supported by anything read here. The right count for a given vault is found by tree testing with real reader tasks.

## Flat by type versus grouped tree, for this case

The case: one vault per project, more than thirteen top-level folders named after artifact types, written by agents in business-analysis, architecture, build, test, review and verification roles, read by people in a rendered site with the folder tree in the sidebar. This layout follows the original [[LLM Wiki Pattern]], extended by the folder groups in [[SDLC Wiki Concerns]].

The rows below are reasoning from the sources above. Confidence for the whole table is low-medium.

| Question | Flat, one folder per type | Grouped tree |
|---|---|---|
| Can a reader scan the top level? | No. The list is long and several types overlap in a reader's mind (requirements, features, epics, stories), which is the failure NN/g describes for broad levels. | Yes, when the groups are few, specific and do not overlap. |
| Can a reader open a feature and understand it? | Only by visiting several folders and following links. | Yes, when the feature page is a landing page that summarises the feature and its plan and links down to its requirements, stories and tests. This is the Diataxis landing-page idea and the arc42 level idea applied to a feature. |
| Are the detailed registers kept? | Yes, they are the tree. | Yes, one level down. NN/g warns that deeper content needs a shortcut, so each register keeps its own index page. |
| Can an agent find and write a record? | Easy. The path follows from the type and the id. | Needs care. If a record's path depends on its feature, the path changes when the record is regrouped, and links and scripts break. Keeping records in type folders inside a small number of groups avoids this. |
| Where do records about many features go (a sprint, a release, a decision)? | In their type folder, no problem. | They cannot live under one feature. They need a shared group. |
| Who owns a record? | Unclear from the tree. | A per-role group shows it. Agent-memory writing recommends this split of private and shared layers with a write rule. |

## What follows for the layout

Three moves are supported, in falling order of evidence.

1. Fewer, specific top-level groups with type folders inside them. This is grouping a long list, which NN/g recommends over both a long flat list and deep nesting. It keeps every record's folder stable. Confidence: medium.
2. The feature page as the reader's entry point. It carries the summary and the plan, and it links to the functional requirements, stories, test cases and verification records that trace to it. The registers stay whole in their own folders, and the roll-up is by parent link, which is what requirements practice asks for. Confidence: low-medium.
3. Per-role working records beside shared registers. Records one role writes and others rarely read (for example review records, census records, run ledgers) go in a group for that role. Registers several roles write or read (requirements, decisions, bugs, gaps) stay shared, each with one stated owner role. Confidence: low.

> [!gap] Not tested
> No published study or field report compares these layouts for an agent-written wiki. Moving a requirement file physically under its feature folder is not recommended by any source read here; a requirement that serves two features would have no single home.

> [!gap] Not answered
> How the docs site should order the groups, and whether per-role groups should be hidden from the default reader view, is not covered by the sources.

## Related

- [[SDLC Wiki Concerns]] describes the opt-in folder groups per role that produced the current breadth.
- [[Knowledge Layer and Work Tracker Split]] separates pages that stay true from items that move through states, which is one candidate for the top-level split.
- [[Lifecycle Artifacts and Decision Levels]] lists the artifact types and their levels.
