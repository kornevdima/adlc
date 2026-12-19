---
type: source
title: "NIST AI 600-1: AI Risk Management Framework, Generative AI Profile"
source_type: standard
author: "National Institute of Standards and Technology (NIST)"
date_published: 2024-07-26
url: "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, governance, nist, ai-rmf, readiness, go-no-go, audit]
key_claims:
  - "The profile lists suggested actions, each with an id, under the four AI RMF functions: Govern, Map, Measure, Manage. They are voluntary, not requirements."
  - "GV-1.3-002: set minimum thresholds for performance or assurance and review them as part of deployment approval (go or no-go)."
  - "MS-2.3-003: share pre-deployment test results with the people who hold release approval authority."
  - "GV-1.6-003: an inventory entry for a generative AI system records human oversight roles, the underlying models and versions, and access modes."
  - "GV-6.1-007: inventory every third party with access to organisational content and keep a list of approved technology and service providers."
  - "GV-1.7-001, MG-2.4-002 and MG-2.4-004: the system can be deactivated, the criteria for deactivation are written and reviewed, and incidents that meet them are escalated."
  - "The profile says nothing about least privilege for an agent or about coding agents."
---

# NIST AI 600-1: AI Risk Management Framework, Generative AI Profile

The companion to the NIST AI Risk Management Framework (AI RMF 1.0) for generative AI, published July 2024 and approved by the NIST Editorial Review Board on 2024-07-25. The PDF was fetched on 2026-12-19 and its text read directly, so the wording below is the document's own. Confidence in the wording is high. Confidence in applying it to a coding agent in a project is medium at best, because the document is written about deploying a generative AI system, not about letting an agent act inside a software project.

The profile is voluntary. It calls its items "suggested actions". It is not a certifiable standard and it sets no requirement.

## Suggested actions that bear on a readiness gate

The table lists the actions that concern conditions before deployment, roles, records and stopping. Each id is the document's own. GV is Govern, MS is Measure, MG is Manage.

| Id | Suggested action (document wording, shortened where marked) | Bears on |
|---|---|---|
| GV-1.3-001 | "Consider the following factors when updating or defining risk tiers for GAI", among them "Dependencies between GAI and other IT or data systems" (shortened) | Risk tier per project |
| GV-1.3-002 | "Establish minimum thresholds for performance or assurance criteria and review as part of deployment approval ('go/'no-go') policies, procedures, and processes, with reviewed processes and approval thresholds reflecting measurement of GAI capabilities and risks." | A go or no-go decision against written thresholds |
| GV-1.3-007 | "Devise a plan to halt development or deployment of a GAI system that poses unacceptable negative risk." | A stop plan |
| GV-1.5-003 | "Maintain a document retention policy to keep history for test, evaluation, validation, and verification (TEVV), and digital content transparency methods for GAI." | Where test and verification records are kept |
| GV-1.6-001 | "Enumerate organizational GAI systems for incorporation into AI system inventory and adjust AI system inventory requirements to account for GAI risks." | An inventory |
| GV-1.6-003 | Inventory entries include "Human oversight roles and responsibilities" and "Underlying foundation models, versions of underlying models, and access modes" (shortened) | What the inventory entry records |
| GV-1.7-001 | "Protocols are put in place to ensure GAI systems are able to be deactivated when necessary." | A way to switch the agent off |
| GV-2.1-001 | "Establish organizational roles, policies, and procedures for communicating GAI incidents and performance to AI Actors and downstream stakeholders" (shortened) | Who is told about an incident |
| GV-3.2-003 | "Define acceptable use policies for GAI interfaces, modalities, and human-AI configurations" (shortened) | Acceptable use |
| GV-3.2-005 | "Engage in threat modeling to anticipate potential risks from GAI systems." | Threat model |
| GV-6.1-007 | "Inventory all third-party entities with access to organizational content and establish approved GAI technology and service provider lists." | Approved tools and providers |
| MS-2.3-003 | "Share results of pre-deployment testing with relevant GAI Actors, such as those with system release approval authority." | Evidence reaches the approver |
| MS-2.7-009 | "Regularly assess and verify that security measures remain effective and have not been compromised." | Re-checking controls |
| MS-4.2-004 | "Monitor and document instances where human operators or other systems override the GAI's decisions." | A record of overrides |
| MS-4.2-005 | "Verify and document the incorporation of results of structured public feedback exercises into design, implementation, deployment approval ('go'/'no-go' decisions), monitoring, and decommission decisions." | Go or no-go decisions are documented |
| MG-2.3-001 | Incident response and recovery plans include "Points-of-Contact (POC), Contact information, notification format" (shortened) | Incident contacts |
| MG-2.4-002 | "Establish and maintain procedures for escalating GAI system incidents to the organizational risk management authority when specific criteria for deactivation or disengagement is met" (shortened) | Escalation |
| MG-2.4-004 | "Establish and regularly review specific criteria that warrants the deactivation of GAI systems in accordance with set risk tolerances and appetites." | Written stop criteria |

The subcategory texts these actions sit under are also relevant (high confidence, document wording):

- GOVERN 1.5: "organizational roles and responsibilities are clearly defined, including determining the frequency of periodic review."
- GOVERN 2.1: roles, responsibilities and lines of communication for mapping, measuring and managing AI risks "are documented and are clear to individuals and teams throughout the organization."
- GOVERN 3.2: policies "define and differentiate roles and responsibilities for human-AI configurations and oversight of AI systems."
- MANAGE 2.4: mechanisms are in place, "and responsibilities are assigned and understood, to supersede, disengage, or deactivate AI systems that demonstrate performance or outcomes inconsistent with intended use."
- MANAGE 4.1: post-deployment monitoring plans cover "appeal and override, decommissioning, incident response, recovery, and change management."

Appendix A.1 lists governance tools that apply to generative AI, including "Auditing and assessment", "Change-management controls", "Impact assessments", "Incident response" and "Risk-based controls". Appendix A.1.8 states that "Documentation practices including logging, recording, and analyzing GAI incidents" and "change management records, version history and metadata" help the people who respond to incidents. It also notes that third-party plugins often have "inconsistent or insufficient access control".

## What the profile does not say

> [!gap] The profile contains no action on least privilege, permission scoping, sandboxing or environment isolation for an agent. The word "privileges" appears only in a description of attackers. A readiness gate cannot cite this document for access rules.

> [!gap] The profile predates the 2025 and 2026 wave of coding agents. It does not mention agents that edit code, run commands, commit or deploy. Every mapping from its actions to a project qualification gate is an inference by analogy: "deployment approval" in the profile means releasing an AI system, not letting an agent start work in a repository.

> [!gap] The base framework, AI RMF 1.0 (NIST AI 100-1, 2023), was not read in this research. Subcategory wording above comes from the profile, which repeats it.

Used in [[Project Qualification Gate for Coding Agents]]. The go or no-go shape matches [[Gates as Checkpoints Without Documents]].
