---
type: source
title: "Wiki tree structure: search pass (web search synthesis)"
source_type: web-search-synthesis
author: "various, see the list"
date_published: 2026-12-19
url: "several, listed per item"
confidence: low
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, information-architecture, diataxis, arc42, requirements, agent-memory]
key_claims:
  - "Diataxis has a page on complex hierarchies where its four types meet a second structure such as product areas or user types."
  - "arc42 documents building blocks as levels, each level opening selected blocks of the level above."
  - "Menu research summaries report that moderate breadth performs best and that thematic grouping helps broad menus."
  - "Requirements practice links each lower requirement to a parent; no source found says a standard requires grouping by feature."
  - "2025 to 2026 agent-memory writing describes private-only, shared and hybrid layouts with a rule for where each item is written."
---

# Wiki tree structure: search pass

One page for the findings of five web searches run on 19 December 2026 for the question of how to group a large agent-written wiki for human readers. Everything here was read as a search result summary, not as the full page, unless the item says otherwise. Confidence is low for every claim on this page for that reason. The two sources that were read in full have their own pages: [[nngroup-flat-vs-deep-hierarchies]] and [[multi-agent-memory-architecture-perspective-2026]].

## Diataxis in complex hierarchies

- Page: https://diataxis.fr/complex-hierarchies/ (Daniele Procida, undated). Three fetch attempts returned HTTP 404, so the page text was not read.
- Search summary: the page covers the case where the four Diataxis types (tutorial, how-to guide, reference, explanation) meet a second structure, usually topic areas or very different user types. Its example nests landing pages at each level, with the four types under each product or topic section. It says a complex structure stays easy to navigate when it is logical and follows a pattern that fits user needs.
- Search summary, from the framework's repository: a contents page is an overview, not a bare list of links.
- Two adopters, also from summaries: the Ubuntu for developers docs keep toolchain landing pages outside the sidebar tree as cross-link hubs (https://ubuntu.com/developers/docs/STRUCTURE/). The XWiki documentation guide pins its type landing pages in a fixed order and keeps separate landing pages per audience: user, administrator, developer (https://dev.xwiki.org/xwiki/bin/view/Community/DocGuide/LandingPages/).

> [!gap] Diataxis page not read
> Whether the page prefers topic first then type, or type first then topic, and whether it gives a limit on list length, is not verified.

## arc42 building block view

- Pages: https://docs.arc42.org/section-5/ and https://faq.arc42.org/questions/B-10 (arc42, undated).
- Search summary: section 5 is a hierarchy of black boxes and white boxes. Level 0 is the context view, level 1 is the whole system opened as a white box, and each further level opens selected blocks of the level above. Each opened block uses the same white-box template. The whole hierarchy is not drawn in one diagram.
- Search summary: arc42 prefers relevance to completeness. Describe the blocks that are important, surprising, risky, complex or volatile, and leave out the ordinary ones.

## Menu breadth and depth research

- Page: Human Factors International newsletter, "Breadth vs. depth, we revisit this question" (https://www.humanfactors.com/newsletters/breadth_vs_depth_we_revisit_this_question.html, undated).
- Search summary: Larson and Czerwinski concluded that moderate breadth gives the best user performance. A computational model cited there predicts that both very deep and very broad menus hurt learning and use. Grouping items by theme improves performance even for the broadest menus. An earlier issue of the same newsletter (March 1999) concluded that breadth beats depth.
- A survey from TU Graz covers the same literature (https://courses.isds.tugraz.at/iaweb/surveys/ws2011/g4-survey-breadth-depth.pdf, 2011); it was not read.

> [!gap] Study figures not verified
> The Larson and Czerwinski study is commonly cited as a 1998 experiment on 512 items that compared an 8 by 8 by 8 tree with 16 by 32 and 32 by 16 trees and found the three-level tree slowest. Those figures come from general knowledge, were not seen in this pass, and are low confidence until the paper is read.

## Requirement hierarchies

- ISO/IEC/IEEE 29148:2018, table of contents only (hosted by DIN): the system requirements specification lists purpose, scope, an overview with system functions and user characteristics, then functional requirements. Nothing found says the standard requires grouping by feature.
- Eclipse SCORE process requirements (https://eclipse-score.github.io/score/main/process/process_areas/requirements_engineering/guidance/requirements_process_reqs.html, undated): every feature requirement and component requirement links to at least one parent requirement, with a back-link so the trace runs both ways. This is one project's process.
- Jama Software guides (vendor, undated): requirements form layers from business need down to component, and each decomposition step records a parent to child link.
- Dean Leffingwell, "Features, use cases, requirements, oh my!" (IBM Rational white paper, 2003): treats features and functional requirements as separate levels. Only its contents list was seen.

> [!gap] No standard found for feature-first requirement layout
> The sources agree on parent and child links between levels. None of them, as read, says where the files go. Grouping functional requirements under a feature in the folder tree is a layout choice built on those links, not a published rule.

## Agent memory: private, shared, hybrid

- "A survey of agent memory in the second half" (arXiv 2602.06052, February 2026), summary only: three layouts are private-only, shared workspace and hybrid. Hybrid keeps a private layer and a shared layer, and a policy decides where each new item is written.
- "Collaborative memory: multi-user memory sharing in LLM agents with dynamic access control" (arXiv 2505.18279, May 2025), summary only: a write policy turns raw interaction logs into memory fragments and assigns each to a private or a shared tier.
- Vendor posts from Atlan and MindStudio (2025 to 2026), summary only: private stores drift apart and produce conflicting definitions of the same entity; shared memory kept in a git repository makes every change recorded, attributable and reversible; role-scoped memory goes in a separate store per role.

> [!gap] Nothing found on human readers of agent memory
> None of these sources addresses how a person browses an agent-written knowledge base, or whether per-agent records should sit beside shared registers in one tree.

## Not found

- No source on feature folders or vertical slices applied to documentation trees. The wiki's existing page [[Vertical Slices for Agent Tasks]] covers slices for tasks, not for docs.
- No source on how Backstage TechDocs or a large open handbook orders its sidebar. The catalog model is in [[backstage-system-model]].
- No published comparison of flat-by-type against grouped trees for agent-written wikis.

Used in [[Grouped Wiki Tree for Human Readers]].
