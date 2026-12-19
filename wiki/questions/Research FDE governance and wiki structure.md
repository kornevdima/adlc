---
type: synthesis
title: "Research: FDE governance and wiki structure"
created: 2026-12-19
updated: 2026-12-19
tags:
  - research
  - forward-deployed-engineering
  - governance
  - agentic-sdlc
  - wiki-structure
status: developing
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[Forward-Deployed Engineering Engagement Stages]]"
  - "[[Palantir Forward-Deployed Engagement Stages]]"
  - "[[Anthropic Deployment Phases and Partner Certification]]"
  - "[[SpaceX Super Intelligence Partner Network]]"
  - "[[Agentic SDLC Stages in Published Practice]]"
  - "[[Project Qualification Gate for Coding Agents]]"
  - "[[Grouped Wiki Tree for Human Readers]]"
  - "[[Agentic Lifecycle Methods Compared]]"
  - "[[Gates as Checkpoints Without Documents]]"
  - "[[SDLC Wiki Concerns]]"
sources:
  - "[[palantir-10k-fy2020-business-model]]"
  - "[[palantir-aip-bootcamp-flyer-2024]]"
  - "[[pragmatic-engineer-forward-deployed-engineers]]"
  - "[[spacexsi-partner-network-announcement]]"
  - "[[spacexsi-transformation-partner-program]]"
  - "[[howtoai-grok-partner-network]]"
  - "[[claude-enterprise-administrator-guide]]"
  - "[[four-role-based-claude-certifications]]"
  - "[[anthropic-forward-deployed-engineer-posting]]"
  - "[[openai-what-fde-means]]"
  - "[[zenml-openai-fde-interview-summary]]"
  - "[[posthog-fde-engagement-lifecycle]]"
  - "[[umbrex-fde-playbook-lifecycle-and-timeline]]"
  - "[[insight-partners-how-four-companies-run-fde-motions]]"
  - "[[redhat-agentic-sdlc-core-concepts]]"
  - "[[microsoft-ai-led-sdlc-azure-github]]"
  - "[[gitlab-ai-native-maturity-ladder]]"
  - "[[nist-ai-600-1-generative-ai-profile]]"
  - "[[aws-well-architected-agentic-ai-lens]]"
  - "[[owasp-top-10-agentic-applications-announcement]]"
  - "[[nngroup-flat-vs-deep-hierarchies]]"
  - "[[multi-agent-memory-architecture-perspective-2026]]"
  - "[[wiki-tree-structure-search-pass]]"
  - "[[cca-professional-practitioner-guide]]"
  - "[[github-fde-and-agentic-sdlc-repositories]]"
---

# Research: FDE governance and wiki structure

## Overview

The research was run to check the open architecture proposal against published practice before its stages and its readiness gate are fixed, and to inform a decision on the wiki's folder tree. Eight questions were answered from 23 web sources, and a GitHub pass the operator asked for added two more. The main result: vendor web pages on forward-deployed practice give stage names and one usable pre-start checkpoint, but almost no gates. The gates and the life cycle are in the certification and method material on GitHub, in the agentic life cycle models and in the governance frameworks.

Most sources were read through fetch summaries with short quotes, so no claim here is rated above medium unless it says so.

## Key findings

### Forward-deployed engineering: stage names exist, gates mostly do not

- **No vendor read publishes a staged engagement method with exit criteria.** One vendor's only formal model, Acquire, Expand, Scale, is a year-end financial classification of an account by revenue and margin, and customers move both ways with nobody signing a change (Source: [[palantir-10k-fy2020-business-model]], high). Bootcamp, pilot, production and expansion appear in a flyer and in earnings anecdotes with no exit criteria and no approver (Source: [[Palantir Forward-Deployed Engagement Stages]]).
- **Two accreditations exist and neither publishes phases.** One partner network names a Forward Deployed Engineer accreditation for its transformation partners; its curriculum and any phase model sit behind the partner portal (Source: [[spacexsi-partner-network-announcement]], [[SpaceX Super Intelligence Partner Network]]). The other vendor has four role-based certifications and partner tiers ranked by counts of certified people, customers and references; they certify a person and rank a firm, and define no engagement stages (Source: [[four-role-based-claude-certifications]], [[Anthropic Deployment Phases and Partner Certification]]).
- **A common order of work can be assembled:** qualify, scope, prove, pilot, production and handover, feed back. The prove and pilot stages rest on one vendor's essay and a secondhand interview summary (Source: [[Forward-Deployed Engineering Engagement Stages]], [[openai-what-fde-means]], [[posthog-fde-engagement-lifecycle]], medium at best).
- **Every written gate in these sources is an action by a named customer party** (agrees, signs, approves), never a sign-off inside the vendor (Source: [[posthog-fde-engagement-lifecycle]], medium).
- **The one published pre-start checkpoint is a "Week 0".** A vendor-neutral playbook settles sponsorship, the first workflow, an access plan, success criteria, a communication cadence, an escalation path and exit criteria before the engagement starts, and ends Week 0 in proceed, revise or delay. Access requests (a sandbox, sample data, security approval, credentials, logs) are started before the timeline begins. It then gives a checkpoint at week 2, a production, iterate or stop decision at week 6, and a disposition at week 12 (Source: [[umbrex-fde-playbook-lifecycle-and-timeline]], medium; undated, no author).
- **A search excerpt that promised more was wrong.** Seven stages with a written exit condition each and a fall-back rule were attributed to two pages; both were read and contain neither (Source: [[umbrex-fde-playbook-lifecycle-and-timeline]], [[insight-partners-how-four-companies-run-fde-motions]]).

### What the GitHub pass added

The web pass searched vendor sites and found little. The operator pointed at GitHub, where course and certification material is public. Two pages record it: [[cca-professional-practitioner-guide]] and [[github-fde-and-agentic-sdlc-repositories]].

- **The professional architect certification does define a life cycle:** discovery, design, handoff, monitoring, iteration, held as a chain of obligations in which a phase output counts only if a later phase consumes it (Source: [[cca-professional-practitioner-guide]], medium; a community book built from the vendor's documentation and exam guide).
- **Discovery has a written exit:** the measured baseline, the target, the constraints and the owner, agreed in writing by people who can commit.
- **A feasibility verdict is a deliverable before the build:** yes; yes if, with the condition written and owned; or no, with what would change the answer.
- **Acceptance criteria come before the evaluation,** and each pins a threshold, a sample size and an instrument.
- **Handoff has a test:** the receiving team can run, diagnose and change the system without the builder. It needs the reasoning behind decisions, the operating procedures and a set of checks.
- **Enforcement is stated as doctrine.** A guardrail needs a point of control outside the model that can turn the action down. Memory files are context and do not bind; a hook is enforcement. A convention written into a memory file and treated as a control is a named anti-pattern.
- **Human review is routed by harm** (reversibility, repeatability, who bears it), with triggers written in advance.
- **One community method names a sign-off per stage:** discover, specify (product owner), design (tech lead), build, test (human reviewer), release (release owner), operate (Source: [[github-fde-and-agentic-sdlc-repositories]], low; readme only).
- **A sibling skills collection states the same direction as the proposal's part 6:** rules should shrink over time, and mechanical rules are promoted to deterministic checks.
- **The same book gives design doctrine for a harness** (from its chapter summaries): a settled path is a workflow, not an agent, and a variation that can be written down in advance is a branch; a second agent is justified only by incompatible instructions or independent sub-tasks; one component owns sequencing; a contradiction in a prompt is removed, never arbitrated; code-based checks come before model-based and human review; a reviewer must know nothing of what wrote.
- **Nothing on the xAI accreditation's content is on GitHub.**

### The agentic life cycle: one spine and two gates

- **Seven published models agree on the spine:** intent, spec, plan, build, verify, review, ship, operate, with operations findings fed back as new intent (Source: [[Agentic SDLC Stages in Published Practice]], medium to high).
- **Two human gates are shared by nearly all:** approval of the intent or spec before agents build, and human review of the pull request before merge. A named release approval and a human sign-off on verification are stated by fewer (Source: [[Agentic SDLC Stages in Published Practice]], [[redhat-agentic-sdlc-core-concepts]], [[microsoft-ai-led-sdlc-azure-github]]).
- **A maturity ladder is published with a condition per step:** ad hoc, assisted, delegated, rewired, orchestrated, AI-native. Moving from delegated to rewired needs an agent-ready codebase and a rebuilt delivery system; the next step needs a workflow proven to run with bounded autonomy behind a designed review line (Source: [[gitlab-ai-native-maturity-ladder]], medium; undated).
- **Method depth follows the size of the change, not the project type,** in three methods (Source: [[Agentic SDLC Stages in Published Practice]], medium).
- **The one vendor rollout guide with phases** is for administrators: technical setup, change management and launch, enablement and training, scaling adoption. Only the first has a stated gate, an 11-item checklist before launch (Source: [[claude-enterprise-administrator-guide]], medium).

### Governance before an agent builds

- **No source read publishes a readiness gate for a coding agent in a project.** The gate is assembled from parts (Source: [[Project Qualification Gate for Coding Agents]], medium).
- **A voluntary risk profile supplies the decision and the records:** a go or no-go against written thresholds, an inventory entry with oversight roles and model versions, retained test history, documented overrides, stop criteria and an incident path (Source: [[nist-ai-600-1-generative-ai-profile]], high for wording: the document's text was read directly).
- **One vendor's agent guidance supplies the limits:** explicit scope, an agent identity with least-privilege access, oversight tiered by risk and reversibility, auditable logs (Source: [[aws-well-architected-agentic-ai-lens]], medium for the practice titles; the practice bodies were not read).
- **The risk list names the hazards and no verified controls:** tool misuse, identity and privilege abuse, unexpected code execution, supply chain (Source: [[owasp-top-10-agentic-applications-announcement]]).

### Wiki structure

- **A few specific, non-overlapping top-level groups, each with a landing page, and the registers one level down** (Source: [[nngroup-flat-vs-deep-hierarchies]], [[Grouped Wiki Tree for Human Readers]], medium; the article is from 2013).
- **The feature page as the reader's entry point,** with a summary and the plan, rolling its requirements, stories and tests up by parent link. No source supports moving requirement files under a feature folder, and a path that depends on the feature breaks links when a feature is regrouped (Source: [[Grouped Wiki Tree for Human Readers]], low to medium; inference).
- **A private layer per agent beside a shared layer, with a write rule and one owner per shared register** (Source: [[multi-agent-memory-architecture-perspective-2026]], low to medium; abstract only, and it does not address human readers).
- **No number is published** for how many top-level folders or levels is right (Source: [[nngroup-flat-vs-deep-hierarchies]]).

## What this means for the proposal

These are readings of the findings for [[Proposed architecture for project scaffolding and rule enforcement]], not decisions.

1. **Stages (part 2).** The three stage names in the proposal have no published counterpart. Two published axes could replace them: the maturity ladder for how far the project has handed work to agents, and a life cycle for where a project is in its life. For the second, the certification's five phases (discovery, design, handoff, monitoring, iteration) are the best-sourced, with written exits for discovery and handoff; the forward-deployed order of work (qualify, scope, prove, pilot, production and handover, feed back) covers the commercial front that the certification leaves out. They are different axes, and a project has a position on each.
2. **The readiness gate (part 4) matches two published checkpoints:** the playbook's "Week 0" (access, sponsorship, success and exit criteria; proceed, revise or delay) and the certification's feasibility verdict (yes, yes if, no, in writing before the build). The discovery exit adds four fields the gate should carry: baseline, target, constraints, owner.
3. **The delivery profile (part 1) lacks six things the sources ask for:** a risk tier, an inventory entry with the model and version, success and exit criteria written before the build, stop criteria with a way to halt, an incident path, and a recorded go or no-go by a named person with a re-review. Access should cover writes as well as reads and be separate from the operator's own.
4. **Checks in place of prose (part 5) and smaller prompts (part 6) are the certification's own doctrine,** not only a reading of two vaults: a rule in a memory file informs and does not bind, and a guarantee needs a control outside the model. The plugin's worker rules written as prose are the named anti-pattern.
5. **Two proposed fields rest on the vaults' evidence, not on a published control:** the project-local working folder and the gate commands run once before they are accepted.
6. **The loop's existing human gates already match the two shared ones** (contract or spec before the build; review before the commit). The research gives no reason to add gates between them.
7. **The wiki tree.** Group the type folders under a few top-level groups without changing how a page is found by type and id; make the feature page the entry that links down; give each role a working-record area and each shared register one owner. The plugin's opt-in folder kits per role are what made the top level broad.

## Key entities

- [[SpaceX Super Intelligence Partner Network]]: the partner network whose launch names a Forward Deployed Engineer accreditation; its phases are not public.

## Key concepts

- [[Forward-Deployed Engineering Engagement Stages]]: the six-stage common denominator and what each vendor publishes.
- [[Palantir Forward-Deployed Engagement Stages]]: the published financial phases against the commonly quoted delivery sequence.
- [[Anthropic Deployment Phases and Partner Certification]]: the rollout phases, the certifications and the partner tiers.
- [[Agentic SDLC Stages in Published Practice]]: the shared spine, the shared gates and the maturity ladders.
- [[Project Qualification Gate for Coding Agents]]: a 13-item checklist, each item traced to a source.
- [[Grouped Wiki Tree for Human Readers]]: flat by type against a grouped tree for an agent-written wiki.

## Contradictions

- **The operator's premise against the sources.** The premise was that forward-deployed practice, and two vendors' accreditations, define the stages. The web pass found the accreditations and no phases. The GitHub pass then showed that one vendor's professional certification does carry a life cycle with written exits, so the premise holds for that vendor through its certification material and not through its public pages. For the other vendor the accreditation's content is still unknown.
- **The web pass against the GitHub pass.** The web pass concluded that the vendor publishes no phase model; the certification material contradicts that for the architect role. The web pass searched engagement and partner pages and did not look at certification study material.
- **Gate type.** One source gates on commercial events (a proposal sent, a signature), another on evidence (evaluations passing, adoption). A harness that follows both needs both kinds.
- **Access timing.** The playbook's timeline settles access in Week 0; its life cycle chapter spreads access over four stages (asked, listed, validated, configured). The two are compatible and the source does not map them.
- **Where oversight sits.** The risk profile defines oversight roles first, under governance; the vendor guidance lists human review of critical decisions under hardening an existing deployment.
- **Spec review.** Six life cycle models gate the spec; one demonstration sends a generated spec to the coding agent with no stated review.
- **Breadth against depth.** An older usability summary concluded breadth beats depth; later guidance says both extremes fail.

## Open questions

- What the two accreditations actually teach. Both sit behind a partner login; portal access is the only route.
- The certifiable management-system standard for AI was not read (a paid standard); no checklist item cites it.
- No consultancy life cycle model was read; several surfaced in search only.
- The verified mitigations of the agentic risk list, and the bodies of the vendor guidance's practices, were not read.
- The origin of the seven-stage list with exit conditions is unknown. One three-phase model (scoping, validation, delivery) is recorded as existing, with no outputs or exit conditions.
- The content of "exit criteria", and who decides at any gate, is stated by no forward-deployed source.
- No source defines an "agent-ready repository" in checkable terms.
- No source tests a folder layout for an agent-written wiki or gives a numeric limit; the page on combining document types with product areas could not be fetched.
- No source names the proposal's three project situations as one set; the mapping onto the maturity ladder is an inference.

## Sources

Forward-deployed engineering:
- [[palantir-10k-fy2020-business-model]]: annual report, fiscal 2020
- [[palantir-aip-bootcamp-flyer-2024]]: vendor flyer, 2024
- [[pragmatic-engineer-forward-deployed-engineers]]: article, 2025-08-12
- [[spacexsi-partner-network-announcement]]: launch post, 2026-10-22
- [[spacexsi-transformation-partner-program]]: program page, undated
- [[howtoai-grok-partner-network]]: secondary explainer
- [[four-role-based-claude-certifications]]: vendor article, 2026-07-23
- [[anthropic-forward-deployed-engineer-posting]]: mirror of a closed job posting
- [[openai-what-fde-means]]: vendor essay, 2026-10-22
- [[zenml-openai-fde-interview-summary]]: secondhand summary of a 2025 interview
- [[posthog-fde-engagement-lifecycle]]: public handbook, undated
- [[umbrex-fde-playbook-lifecycle-and-timeline]]: playbook chapters 12 and 13, undated
- [[insight-partners-how-four-companies-run-fde-motions]]: panel recap, 2026-07-27

Agentic life cycle and governance:
- [[claude-enterprise-administrator-guide]]: vendor guide, undated
- [[redhat-agentic-sdlc-core-concepts]]: article, 2026-07-27
- [[microsoft-ai-led-sdlc-azure-github]]: one author's demonstration, 2026-02-05
- [[gitlab-ai-native-maturity-ladder]]: vendor playbook page, undated
- [[nist-ai-600-1-generative-ai-profile]]: 2024-07
- [[aws-well-architected-agentic-ai-lens]]: overview page, 2026-06-10
- [[owasp-top-10-agentic-applications-announcement]]: announcement, 2025-12-09

From GitHub:
- [[cca-professional-practitioner-guide]]: community book for the professional architect certification, 2026-12
- [[github-fde-and-agentic-sdlc-repositories]]: search pass, readme outlines, 2026-12-19

Wiki structure:
- [[nngroup-flat-vs-deep-hierarchies]]: article, 2013-11-10
- [[multi-agent-memory-architecture-perspective-2026]]: position paper abstract, 2026
- [[wiki-tree-structure-search-pass]]: search summaries only
