---
type: concept
title: "Forward-Deployed Engineering Engagement Stages"
created: 2026-12-19
updated: 2026-12-19
tags: [concept, fde, forward-deployed-engineering, engagement-stages, gates]
confidence: medium
sources: ["[[openai-what-fde-means]]", "[[zenml-openai-fde-interview-summary]]", "[[posthog-fde-engagement-lifecycle]]"]
---

# Forward-deployed engineering engagement stages

How vendors other than Palantir, xAI and Anthropic stage a forward-deployed engineering (FDE) engagement, and which stages they share. Three sources were read: OpenAI's own essay (2026-10-22), a secondhand summary of a 2025 interview with OpenAI's FDE lead, and PostHog's undated public handbook.

The short answer: no vendor read here publishes a full stage model with exit criteria for the build itself. OpenAI publishes an order of work with no named stages. PostHog publishes named stages with written triggers, but they cover the commercial pipeline and treat delivery as one stage. The common denominator below is assembled from both and is medium confidence at best.

## What each vendor publishes

OpenAI names no stages. The rows are the order of work in its essay and in the interview summary. PostHog's rows are its own stage names.

| Vendor | Stage or step | What it produces | Gate to the next | Confidence |
|---|---|---|---|---|
| OpenAI | Start with the outcome: embed, map the domain, pick the target | A chosen high-value target | Value in the tens of millions to low billions, core to the business | low (interview summary) |
| OpenAI | Define evals with the customer's experts | Labeled eval sets | "no LLM-based code is considered done until verification exists" | low (interview summary), medium that evals are built with the customer (essay) |
| OpenAI | Do what it takes: build | A working pipeline held to a production standard | Feasibility heuristic: 7 or 8 successes in 10 trials | low |
| OpenAI | Pilot and build trust | Adoption, refined evals, verification tools | User trust and adoption, eval scores rising (60%, 80%, above 90% in one case) | low to medium |
| OpenAI | Follow with scale: more teams, more use cases | Reusable plugins and skills, a second team onboarded in a day | none stated | medium (essay) |
| OpenAI | Extract into product, define gaps for Research | Product features, frameworks | none stated | medium |
| PostHog | Opportunity | A qualified opportunity | The customer agrees to a scoping call or asks for a proposal | medium |
| PostHog | Scoping | A proposal: outcome, milestones, timeline, price, definition of done | The proposal is sent | medium |
| PostHog | Pending acceptance | A signed proposal | The customer signs | medium |
| PostHog | Active engagement | Deliverables and a handover | The customer's named owner approves the final deliverable and the handover is done | medium |
| PostHog | Closed | A closure record, a retro, product feedback | none | medium |

(Sources: [[openai-what-fde-means]], [[zenml-openai-fde-interview-summary]], [[posthog-fde-engagement-lifecycle]])

## The common denominator

Six stages appear in at least two of the three sources, or in one source plus the generic lists described below. Each row names what the stage produces and the gate that ends it.

| Stage | Produces | Gate | Seen in |
|---|---|---|---|
| 1. Qualify | A named problem and its value | The problem is worth the engagement and the customer wants it | OpenAI selection criteria, PostHog opportunity |
| 2. Scope | A measurable outcome, milestones and a definition of done, written before the build | The customer accepts the scope | PostHog scoping and acceptance, OpenAI "start with the outcome" |
| 3. Prove | A working slice on real data with evals written by the customer's experts | The evals pass a stated bar | OpenAI (evals first, 10-trial heuristic) |
| 4. Pilot | The system on real work for a limited group, with people checking results | Users trust and adopt it, measured results hold | OpenAI (Morgan Stanley, tax pilot) |
| 5. Production and handover | A running system the customer owns, with reusable parts | A named customer owner approves the deliverable and the handover | PostHog active engagement, OpenAI production standard |
| 6. Feed back | A retro, product gaps, reusable patterns moved into the product | none, the loop closes | OpenAI and PostHog both |

Three things hold across the sources (medium confidence):

- The outcome and its measure are written before the build. PostHog calls it a shared definition of done. OpenAI builds evals with the customer's experts first.
- Every gate that is written down is an action by a named customer party: agrees, signs, approves. No source describes a vendor-internal sign-off as the gate.
- The engagement does not end at delivery. Both vendors close with feedback to the product teams.

> [!gap] Stages 3 and 4 rest on OpenAI alone, and only on a secondhand summary for their gates. PostHog has no prototype or pilot stage. No source read in full gives exit criteria for the move from pilot to production.

> [!gap] Search results on 2026-12-19 suggested vendor-neutral playbooks with seven stages, one written exit condition per stage and a rule that a failed exit returns the engagement to the previous stage. A follow-up pass read the two pages named and found none of that in them. What one of them does publish is a five-part timeline with a decision at the end of each part and a Week 0 that settles sponsorship, access, success criteria and exit criteria before the engagement starts: see [[umbrex-fde-playbook-lifecycle-and-timeline]]. The other names no stages: see [[insight-partners-how-four-companies-run-fde-motions]]. The origin of the seven-stage list is unknown.

> [!gap] Nothing was found for Databricks, Scale AI, Sierra, Cohere, Google Cloud or Microsoft. One search returned only generic playbooks. Their staging is not published in any source this research reached.

## Differences worth keeping

- PostHog gates on commercial events (proposal sent, signed). OpenAI gates on evidence (evals, adoption). A harness that wants both needs two kinds of gate.
- PostHog prices new work as a new quote inside the same engagement. OpenAI expands by onboarding further teams onto reusable parts.
- PostHog has explicit non-success endings: partial delivery, canceled, lost, disqualified, and a pause with a two-month limit. OpenAI describes none.

## Relation to existing pages

The gate shape here, deliverables in, criteria applied, one decision out, is the one in [[Gates as Checkpoints Without Documents]]. The handoffs between stages map to [[Software Lifecycle Inputs and Handoffs]]. The eval-before-build rule is the same idea as a [[Validation Contract]].
