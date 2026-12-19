---
type: source
title: "AWS Well-Architected Framework: Agentic AI Lens"
source_type: documentation
author: "Amazon Web Services"
date_published: 2026-06-10
url: "https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, governance, aws, well-architected, least-privilege, human-oversight, audit]
key_claims:
  - "Every agent operates within explicitly defined scope boundaries, with guardrails that hold whatever input it receives (bounded autonomy, AGENTSEC04)."
  - "Agent decisions are logged, traced and auditable, so a team can reconstruct what happened in any execution (AGENTOPS05)."
  - "Human review is tiered to the risk and reversibility of each agent action (AGENTREL02-BP05)."
  - "The reading path for a first agent is four practices: roles, success criteria and handoff procedures; atomic tasks and least-privilege permissions; agent identity and least-privilege access; input validation and output filtering before production."
  - "Agent permissions are separate from human permissions and start from none (AGENTSEC03, from a search excerpt)."
---

# AWS Well-Architected Framework: Agentic AI Lens

AWS's architecture guidance for agentic AI systems, published 2026-06-10. It extends the Well-Architected Framework with best practices for designing, deploying and running agents, organised by the six pillars. Each practice has an id: a question such as AGENTSEC03 and best practices under it such as AGENTSEC03-BP03.

Only the lens overview page was fetched (2026-12-19). It gives the principles, the practice titles and the reading paths. The body of each practice was not read. Confidence is medium for the titles and principles, which are quoted from the page, and low for anything about a practice's content, which comes from a search excerpt. The lens is one vendor's guidance and is written for agents that run as workloads on AWS, not for a coding agent on a developer's machine.

## Principles stated on the overview page

The lens says agents "invoke tools, modify data, and interact with external systems without explicit human instruction at each step", and that this "demands security controls, permission boundaries, and human oversight patterns purpose-built for autonomous operations" (medium).

Its responsible-AI section states five principles. Three bear on a readiness gate:

- Bounded autonomy: "Every agent operates within explicitly defined scope boundaries, with guardrails that constrain behavior regardless of inputs received" (AGENTSEC04). (medium)
- Transparency and explainability: "Agent decisions are logged, traced, and auditable, enabling teams to reconstruct exactly what happened during any execution" (AGENTOPS05). (medium)
- Human oversight: "Tiered oversight models match the level of human review to the risk and reversibility of each agent action" (AGENTREL02-BP05). (medium)

The other two are goal alignment through evaluation frameworks (AGENTOPS06) and organisational sustainability, which asks that agent adoption keeps human expertise and does not leave a system only its original developers understand (AGENTSUS03). (medium)

## Practices by reading path

The lens sorts its practices into four reading paths. The table lists the ones that concern scope, access, oversight, testing and records, with the path each sits in.

| Id | Title on the overview page | Reading path |
|---|---|---|
| AGENTOPS01 | Define agent roles, success criteria, and handoff procedures | Building your first agent |
| AGENTREL02 | Design for atomic tasks, least-privilege permissions, and clear instruction protocols | Building your first agent |
| AGENTSEC03 | Establish agent identity, least-privilege access, and strong authentication | Building your first agent |
| AGENTSEC08 | Validate inputs and filter outputs before going to production | Building your first agent |
| AGENTOPS05 | Implement tracing, anomaly detection, and operational dashboards | Moving to production |
| AGENTOPS06 | Establish testing and evaluation frameworks with LLM-as-judge | Moving to production |
| AGENTSEC04 | Implement guardrails and human-in-the-loop for critical decisions | Hardening an existing deployment |
| AGENTSEC07 | Protect human oversight and detect rogue agents | Hardening an existing deployment |

The ordering is itself a finding. Roles, success criteria, least privilege and identity come first, before the first agent is built. Tracing and evaluation come at the move to production. Human-in-the-loop for critical decisions is listed under hardening, after deployment. (medium)

## From search excerpts, not from the fetched page

- AGENTSEC03 calls for least-privilege principles, separate agent and human permissions, and strong authentication for agent identities. (low)
- AGENTSEC03-BP03 recommends starting with no permissions and adding only what each task requires. (low)
- The lens suggests conditions on access by region, resource tag, time window and source network. (low)
- The older Generative AI Lens has GENSEC05-BP01, "Implement least privilege access and permissions boundaries for agentic workflows". (low)

> [!gap] The practice bodies were outside the fetch budget. The wording of AGENTREL02-BP05 (tiered oversight), AGENTSEC04 (human-in-the-loop) and AGENTOPS05 (what is logged) is unread. The lens does not, on its overview page, state a single readiness checklist or a sign-off step before an agent first acts.

> [!gap] The lens names Kiro as an agentic development tool but gives no guidance on the overview page for coding agents working in a customer's repository.

Used in [[Project Qualification Gate for Coding Agents]]. Earlier AWS material on gates in agent-driven delivery is in [[aws-ai-dlc-phases-and-stages]] and [[aws-ai-dlc-workflows]].
