---
type: concept
title: "Project Qualification Gate for Coding Agents"
created: 2026-12-19
updated: 2026-12-19
tags: [concept, governance, readiness, gates, least-privilege, audit, fde]
confidence: medium
sources: ["[[nist-ai-600-1-generative-ai-profile]]", "[[aws-well-architected-agentic-ai-lens]]", "[[owasp-top-10-agentic-applications-announcement]]"]
---

# Project qualification gate for coding agents

What published governance frameworks ask of an organisation before an AI agent acts, and the checklist a project qualification gate can be built from. Three sources were read: the NIST generative AI profile (2024-07, full text), the overview of the AWS Agentic AI Lens (2026-06-10) and the OWASP announcement of its top ten for agentic applications (2025-12-09). Forward-deployed engineering playbooks and ISO/IEC 42001 are known here only from search excerpts.

The short answer: no source read publishes a readiness gate for a coding agent in a project. The frameworks supply the parts. NIST supplies the decision and the records: a go or no-go against written thresholds, an inventory entry, named oversight roles, stop criteria. AWS supplies the limits on the agent: defined scope, least-privilege access separate from human access, oversight tiered by risk and reversibility, auditable logs. OWASP supplies the names of the risks the limits answer. The checklist below assembles them, and each item says which source it rests on and how firmly.

## What each framework asks for

The table groups the findings under the three headings of the question. Ids are the sources' own.

| Heading | NIST AI 600-1 (voluntary, 2024-07) | AWS Agentic AI Lens (vendor guidance, 2026-06) | OWASP agentic top ten (2025-12) |
|---|---|---|---|
| Readiness and environment | Minimum thresholds reviewed in a go or no-go (GV-1.3-002). Test results shared with the release approver (MS-2.3-003). Risk tiers that consider dependencies on other systems (GV-1.3-001). Threat modelling (GV-3.2-005) | Roles, success criteria and handoff procedures defined first (AGENTOPS01). Inputs validated and outputs filtered before production (AGENTSEC08). Testing and evaluation frameworks (AGENTOPS06) | Risk names only: unexpected code execution (ASI05), supply chain (ASI04) |
| Access and least privilege | Nothing on agent privilege. Inventory of third parties with access, and approved provider lists (GV-6.1-007) | Explicit scope boundaries (AGENTSEC04). Agent identity, least-privilege access, strong authentication (AGENTSEC03). Atomic tasks and least-privilege permissions (AGENTREL02) | Risk names only: tool misuse (ASI02), identity and privilege abuse (ASI03) |
| Sign-off and audit | Roles and responsibilities documented (GOVERN 2.1, 3.2). Inventory entry with oversight roles, model versions, access modes (GV-1.6-003). Retention of test history (GV-1.5-003). Overrides documented (MS-4.2-004). Stop criteria and escalation (MG-2.4-002, MG-2.4-004) | Human review tiered to risk and reversibility (AGENTREL02-BP05). Decisions logged, traced and auditable (AGENTOPS05). Human-in-the-loop for critical decisions (AGENTSEC04) | "Agency comes with accountability", no mechanism stated |

(Sources: [[nist-ai-600-1-generative-ai-profile]], [[aws-well-architected-agentic-ai-lens]], [[owasp-top-10-agentic-applications-announcement]])

Three things hold across the sources (medium confidence):

- Scope and roles come before the build. AWS lists roles, success criteria, least privilege and identity under "building your first agent". NIST places roles and thresholds under Govern, the first of its four functions.
- The decision to proceed is a recorded go or no-go made by someone with named authority, against criteria written beforehand. NIST says this in GV-1.3-002, MS-2.3-003 and MS-4.2-005.
- A way to stop is defined in advance. NIST asks for deactivation protocols and written criteria. AWS asks for guardrails that hold "regardless of inputs received".

## The derived checklist

Thirteen items. The "Rests on" column names the source id. The confidence column rates how firmly the source supports the item as worded for a coding agent in a project, not the source's own reliability. Items marked low rest on a search excerpt or on an inference the source does not make.

| # | Gate item | What the gate checks | Rests on | Confidence |
|---|---|---|---|---|
| 1 | Scope and stage | The project's stage is recorded, and what the agent is for in this stage is written down | AWS AGENTSEC04 (explicit scope boundaries), AGENTOPS01 (roles, success criteria) | medium |
| 2 | Risk tier | The project has a risk tier that accounts for the systems it depends on and touches | NIST GV-1.3-001 | medium |
| 3 | Inventory entry | The agent setup is recorded: model and version, how it is accessed, who oversees it | NIST GV-1.6-001, GV-1.6-003 | medium |
| 4 | Approved tools | Every tool, server and provider the agent uses is on an approved list | NIST GV-6.1-007. Risk named by OWASP ASI02, ASI04 | medium |
| 5 | Access per environment | For each environment, what the agent may read and change is written, starts from nothing and is separate from the operator's own access | AWS AGENTSEC03, AGENTREL02. Risk named by OWASP ASI03. "Start from nothing" and "separate from human" are search excerpts | medium for least privilege, low for the two details |
| 6 | Working folder and isolation | The agent has a defined place to work and run code that limits what a wrong command reaches | Risk named by OWASP ASI05. AWS bounded autonomy. No source read states the control | low |
| 7 | Verified build and test commands | The commands that prove the work are recorded and have been run successfully once | NIST GV-1.3-002 (minimum thresholds), AWS AGENTOPS06. Inference: the sources speak of testing the AI system, not of a project's build commands | low |
| 8 | Success and exit criteria | What counts as done for this stage, and what ends it, are written before the build | AWS AGENTOPS01. [[umbrex-fde-playbook-lifecycle-and-timeline]]: both are Week 0 outputs, and the content of the exit criteria is not described | medium for success criteria, low for exit criteria |
| 9 | Oversight tiers | Each class of action has a named level of human review, set by risk and reversibility. Commit and deploy each have a named owner | AWS AGENTREL02-BP05, AGENTSEC04. NIST GOVERN 3.2 | medium |
| 10 | Record location | Where runs, test results and human overrides are recorded is fixed, and the history is kept | AWS AGENTOPS05. NIST GV-1.5-003, MS-4.2-004 | medium |
| 11 | Stop criteria and switch | The conditions that halt the agent are written, and there is a tested way to halt it | NIST GV-1.3-007, GV-1.7-001, MG-2.4-004 | medium |
| 12 | Incident path | Who is told when the agent causes harm, and how, is written with contacts | NIST GV-2.1-001, MG-2.3-001, MG-2.4-002 | medium |
| 13 | Go or no-go and re-review | A named person records the decision with pointers to the evidence for items 1 to 12. The gate is re-run on a set schedule and when access or tools change | NIST GV-1.3-002, MS-2.3-003, MS-4.2-005, GOVERN 1.5, MS-2.7-009 | medium for the decision, low for the re-run triggers |

## How the planned readiness gate compares

The plugin's planned gate has six fields: the project's stage, a working folder, what the agent may read in each environment and with which tool, the verified build and test commands, where records go, who commits and deploys (see [[Proposed architecture for project scaffolding and rule enforcement]]).

| Planned field | Checklist item | Support in the sources |
|---|---|---|
| Project stage | 1 | Supported as scope (AWS). The stage itself comes from forward-deployed practice, see [[Forward-Deployed Engineering Engagement Stages]] |
| Working folder | 6 | Weak. The risk is named, the control is unread |
| Read access per environment and tool | 4, 5 | Supported (AWS, NIST GV-6.1-007). The sources also ask about write access and about access separate from the human's |
| Verified build and test commands | 7 | By inference only |
| Where records go | 10 | Supported (AWS, NIST) |
| Who commits and deploys | 9 | Supported (AWS tiered oversight, NIST roles) |

The sources ask for six things the planned gate does not name: a risk tier (2), an inventory entry with model and version (3), success and exit criteria (8), stop criteria and a way to halt (11), an incident path (12), and a recorded go or no-go with a re-review (13). Item 13 fits the decision line in [[Gates as Checkpoints Without Documents]]: one verdict, a deciding role, pointers to evidence.

## Forward-deployed playbooks

None was fetched. The lines below are search excerpts from 2026-12-19 and are low confidence.

- The Umbrex playbook settles access in a Week 0 before the engagement: it defines the systems, data, environments, documentation and people needed, and says requests for a sandbox, sample data, security approval, API credentials, logs or user interviews are started before the timeline begins. Week 0 ends in proceed, revise or delay (Source: [[umbrex-fde-playbook-lifecycle-and-timeline]]; read through a fetch summary). (medium)
- An earlier search excerpt attributed entry criteria, exit criteria and kill triggers to an Insight Partners article. The article was read in a follow-up pass and contains none of them (Source: [[insight-partners-how-four-companies-run-fde-motions]]).
- PostHog's scoping stage confirms access to code, data and the project before the proposal is sent (Source: [[posthog-fde-engagement-lifecycle]], medium).

These agree with items 5, 8 and 11. They are the only material found that ties access to a point before the build starts.

## Contradictions and limits

- "Require" is too strong for what was read. NIST AI 600-1 is voluntary and calls its items suggested actions. The AWS lens is one vendor's best practice. Only ISO/IEC 42001 is a certifiable standard with requirements, and it was not read.
- NIST and AWS place human oversight differently. NIST defines oversight roles under Govern, the first of its four functions. AWS lists human-in-the-loop for critical decisions under "hardening an existing deployment", after production, although its tiered oversight practice (AGENTREL02-BP05) sits under a first-agent question. A gate that follows NIST asks for the roles before the first build.
- NIST's "deployment approval" means releasing an AI system to users. Using it for letting an agent begin work in a repository is this page's analogy, not the document's claim.

> [!gap] ISO/IEC 42001:2023 was not read. It is a paid standard. Secondary guides found by search disagree on control titles: A.6.2.5 is given as "AI system deployment", "AI system change management" and "AI system configuration and deployment", and Annex A is counted as 38 or 39 controls. The areas the guides agree on are A.3 for internal organisation and roles, A.5 for impact assessment, A.6 for the life cycle including an event-log control at A.6.2.8, and A.9 for use of AI systems (all low confidence). No checklist item above cites ISO/IEC 42001.

> [!gap] No OWASP mitigation is verified. The full Top 10 for Agentic Applications, "Agentic AI: Threats and Mitigations" and the excessive agency entry of the LLM top ten were not fetched. Items 4, 5 and 6 cite OWASP for the risk name only. Item 6, the working folder, has no verified control behind it in any source read.

> [!gap] No source read addresses coding agents in a customer's repository. Microsoft and Google agent governance guidance, and the vendors' own enterprise guidance for coding agents, were not searched. The wiki's [[claude-enterprise-administrator-guide]] was not re-read for this page.

> [!gap] The bodies of the AWS practices were not read, so the tiers in AGENTREL02-BP05 and the list of what AGENTOPS05 logs are unknown.

## Relation to existing pages

The decision shape is in [[Gates as Checkpoints Without Documents]]. The stages a project moves through are in [[Forward-Deployed Engineering Engagement Stages]]. Per-stage approval gates in an agent-driven lifecycle are in [[aws-ai-dlc-phases-and-stages]]. Tool and vendor approval before a build is the subject of [[Product Management Layer Skill]], which covers checklist item 4.
