---
type: source
title: "Core concepts of Red Hat's agentic software development life cycle"
source_type: vendor-blog
author: "Steven Huels (Red Hat, General Manager, AI Business Unit)"
date_published: 2026-07-27
url: "https://www.redhat.com/en/blog/building-future-core-concepts-red-hats-agentic-software-development-life-cycle"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, agentic-sdlc, red-hat, lifecycle-stages, gates, human-on-the-loop]
key_claims:
  - "The pipeline has four phases in order: Plan, Build, Verify, Ship."
  - "Plan starts from a request for feature enhancement and ends with epics and technical strategies grounded in what, why and how."
  - "A human approves the intent before autonomous work begins, and an engineer reviews the closing pull request at the end."
  - "In the loop means a human gates every step; on the loop means the system runs autonomously and humans steer at critical gates."
  - "Verify uses generated test plans and continuous evaluation gates that judge whether a feature is ready for release."
---

# Core concepts of Red Hat's agentic software development life cycle

A Red Hat blog post dated 2026-07-27 that describes how Red Hat's own engineering runs an agentic software development life cycle (SDLC). It is a primary vendor source about the vendor's internal practice. Confidence is medium: one source, read through a fetch summary, and a blog post, not a method specification.

## Phases

The post names four phases. The table lists them in order with what each produces.

| Phase | What happens | Output |
|---|---|---|
| Plan | A request for feature enhancement (RFE) is analyzed, turned into technical strategies and split into epics | Epics and technical strategies, each grounded in what, why and how |
| Build | Agents write first code drafts and apply automatic fixes; code is under active review | Code drafts, fixes, code in review |
| Verify | Test plans are generated; continuous evaluation gates judge release readiness | Test plans, gate results |
| Ship | Build system onboarding, documentation, final portfolio integration testing, release cadence | Onboarded build, documentation, releases |

## Roles

- Engineers define the feature, shape the solution and do the final review.
- AI agents are described as active, collaborative participants. The post names no agent types.
- Org Pulse is a dashboard on Red Hat OpenShift AI that the post calls the source of truth for leaders and teams. It is a tool, not a role.

## Human gates

The post names three points where a person acts.

1. Intent approval. A human checks the feature specification for accuracy and completeness and approves the intent before the autonomous run.
2. Steering at critical gates. The system alerts an engineer when it needs intervention.
3. Final engineering review of the closing pull request.

The evaluation gates in Verify are described as automated. The post does not say whether a person signs them off.

## In the loop and on the loop

The post contrasts two oversight models. In the loop: a human gates every step of the pipeline, which is safe and slow. On the loop: the system runs on its own and humans steer at critical gates instead of approving each minor action. Red Hat presents on the loop as its target.

> [!gap] The post states no readiness conditions before agents build beyond the approved intent. It does not mention context files, test prerequisites, greenfield or brownfield work, or adoption levels.

## Where it is used

- [[Agentic SDLC Stages in Published Practice]] compares this model with the others in the wiki.

(Source: [[redhat-agentic-sdlc-core-concepts]])
