---
type: source
title: "GitLab AI-native playbook: maturity ladder"
source_type: vendor-playbook
author: "GitLab"
date_published: undated
url: "https://about.gitlab.com/ai-native-playbook/about/maturity-ladder/"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, agentic-sdlc, gitlab, maturity-model, adoption-stages, readiness]
key_claims:
  - "The ladder has six stages: 0 Ad hoc, 1 Assisted, 2 Delegated, 3 Rewired, 4 Orchestrated, 5 AI-native."
  - "Stage 2 means repositories are agent-ready and engineers hand agents bounded tasks and review the output; review becomes the bottleneck."
  - "Stage 3 means the delivery system is rebuilt for agent speed: continuous delivery, small changes, modular code, automated checks, layered review."
  - "Moving from stage 3 to 4 requires proving that a workflow runs with earned, bounded autonomy behind a designed human review line."
  - "The ladder ranks how far an organization has changed the way it builds and ships, not which model or tool it uses."
---

# GitLab AI-native playbook: maturity ladder

One page of GitLab's public AI-native playbook. It ranks an established engineering organization by how far it has changed the way it builds and ships software. The page carries no date and no author, and was fetched 2026-12-19. Under the program rules an undated page is not a high-confidence source. Confidence is medium for the stage names and definitions, which are the page's own, and low for anything inferred from them.

## Stages

The table lists the six stages with the page's definitions, shortened.

| Stage | Name | Definition |
|---|---|---|
| 0 | Ad hoc | No sanctioned use, or scattered individual use with no policy |
| 1 | Assisted | Tools for personal productivity: autocomplete, chat, boilerplate. Adoption is high, delivery to customers is flat |
| 2 | Delegated | Repositories are agent-ready, engineers hand agents bounded tasks and review the output, a champion network is live. Review becomes the bottleneck |
| 3 | Rewired | The delivery system is rebuilt for agent speed, and one hard use case runs in production end to end |
| 4 | Orchestrated | Workflows run autonomously where that is earned, governance is built into the flow, several agents are coordinated across bounded domains |
| 5 | AI-native | Business outcomes move, roles are reshaped, the organization runs and governs agents at scale. The page calls it a direction of travel |

## What each step up requires

These are the page's readiness conditions for moving between stages.

| Move | Condition |
|---|---|
| 0 to 1 | Safe, sanctioned access and a clear statement of what is allowed |
| 1 to 2 | Stop measuring usage; get teams to delegate real, bounded work to agents |
| 2 to 3 | Make the codebase and its context agent-ready; rebuild the delivery system to absorb the new volume safely |
| 3 to 4 | Prove that a workflow runs with earned, bounded autonomy behind a designed human review line |
| 4 to 5 | Tie the operating model to business outcomes; reshape roles and skill building |

## Human review

The page names three review ideas and no formal approval gates.

- Senior engineer review at stage 2, with merge request review time as the diagnostic.
- Layered, risk-tiered review at stage 3.
- A deliberately designed human review line at stages 3 and 4.

## Roles by stage

The page does not define roles per stage. Read from the definitions: at stage 1 engineers use tools for their own work; at stage 2 agents take bounded tasks and engineers review; at stages 3 and 4 agents run workflows and people design and hold the review line. This reading is an inference. Confidence low.

> [!gap] The page says it adapts existing AI maturity models for established engineering organizations and names none of them. It does not distinguish greenfield from brownfield work. It was read through a fetch summary; the other pages of the playbook were not read.

## Where it is used

- [[Agentic SDLC Stages in Published Practice]] uses the ladder as the one published adoption-stage model fetched in this research.
- [[Agentic Orchestration Levels]] is the wiki's own four-level ladder; the two were built independently.

(Source: [[gitlab-ai-native-maturity-ladder]])
