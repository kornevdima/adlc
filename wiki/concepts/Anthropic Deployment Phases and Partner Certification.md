---
type: concept
title: "Anthropic Deployment Phases and Partner Certification"
created: 2026-12-19
updated: 2026-12-19
confidence: medium
tags:
  - anthropic
  - forward-deployed-engineering
  - governance
  - certification
  - enterprise-rollout
status: draft
related:
  - "[[claude-enterprise-administrator-guide]]"
  - "[[four-role-based-claude-certifications]]"
  - "[[anthropic-forward-deployed-engineer-posting]]"
  - "[[claude-ai-native-sdlc-playbook]]"
  - "[[AI-Native SDLC Playbook vs ADLC]]"
  - "[[Agentic Lifecycle Methods Compared]]"
  - "[[Gates as Checkpoints Without Documents]]"
---

# Anthropic deployment phases and partner certification

Anthropic publishes no phase model for a forward-deployed engineering (FDE) engagement, and its partner accreditation defines no engagement stages. It publishes three nearby things: a four-phase rollout of Claude Enterprise for administrators, a six-stage delivery lifecycle for building software with Claude, and role-based certifications with partner tiers. This page says what each one defines, so a project's stages are aligned to what exists and not to a model nobody published.

## What Anthropic publishes

The table lists each published item, whether it has stages, and whether it has gates.

| Published item | What it stages | Stages | Gates |
|---|---|---|---|
| Claude Enterprise administrator guide | Adoption of the product inside one company | Technical Setup, Change Management & Launch, Enablement & Training, Scaling Adoption | One: the pre-launch checklist that closes phase 1 |
| AI-Native SDLC Playbook | Delivery of software with agents | Plan, Design, Build, Test, Deploy, Maintain | Stages 1 to 5 each end in one: an accepted artifact, passing checks or a named approval. Stage 6 feeds back into stage 1. |
| Role-based certifications | Nothing. They certify a person's knowledge by role. | None | An exam per credential |
| Partner tiers (services track) | Nothing. They rank a firm by counts. | Select, Preferred, Global Premier are ranks, not stages | A periodic tier review against documented evidence |
| FDE role description | Nothing. It lists responsibilities. | None | None |

(Sources: [[claude-enterprise-administrator-guide]], [[claude-ai-native-sdlc-playbook]], [[four-role-based-claude-certifications]], [[anthropic-forward-deployed-engineer-posting]].)

## The claim that Anthropic defines FDE phases

> [!gap] No Anthropic page found in this research names phases for an FDE or applied-AI engagement. The FDE posting mentions "the lifecycle of an engagement" once and does not break it down. This is an absence in public material, checked with four searches and three fetched pages on 2026-12-19. An internal or partner-only method may exist behind the partner login; it was not readable.

What the FDE material does say, at medium confidence from one mirrored posting: the engineer works inside the customer's systems, ships production applications, delivers MCP servers, sub-agents and agent skills, and codifies repeatable deployment patterns back to Product and Engineering. A second posting, seen only as a search result, describes the arc as rapid prototyping to production deployment (low confidence).

Whether xAI publishes FDE phases was not checked here; that comparison belongs to another question in the same plan.

## The claim that Anthropic has an FDE accreditation

Anthropic has an accreditation, and it is not specific to FDE work. Four certifications exist as of 2026-07-23: Associate, Developer and Architect at foundation level, and Architect at professional level. Exams are open only to Claude Partner Network members and are proctored through Pearson (Source: [[four-role-based-claude-certifications]], medium confidence). The Architect: Professional exam covers integration architecture, governance and evaluation, which is the closest any credential comes to delivery practice.

A firm's tier is a count of certified practitioners, deployed customers and public references. The top tier requires 1,000 certified practitioners, 100 customers across three regions and 15 public endorsements (medium confidence, one Anthropic article). The lower-tier thresholds come from third-party write-ups (low confidence).

> [!gap] The exam blueprints and Partner Academy course outlines were not read. If any Anthropic material tests a staged engagement method, it is there.

## What a project can align to

Two published sequences are usable as stage definitions, and they answer different questions.

1. For how the software gets built, the six stages of the playbook, each ending in a committed artifact and an approval. The plugin already maps to it in [[AI-Native SDLC Playbook vs ADLC]].
2. For how a client organisation takes the tool on, the four phases of the administrator guide: setup with a checklist gate, launch with metrics and champions, training, then scaling with governance reviews. The pilot it describes is 50 to 100 users for 2 to 4 weeks before expansion by department.

Neither covers the front of an engagement: qualifying the client, scoping, a statement of work, or handover at the end. Stage names for those cannot be taken from Anthropic. Any such names are the project's own and should be labelled so.

## Confidence

- No public FDE phase model: medium. Absence of evidence within a bounded search.
- Four rollout phases and their content: medium. One primary page, undated, read through a summarising fetch.
- Four certifications and the top-tier thresholds: medium. One dated primary article.
- Lower partner tiers, prices, renewal: low. Search results and third-party pages only.
