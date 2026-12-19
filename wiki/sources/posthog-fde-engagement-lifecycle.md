---
type: source
title: "FDE engagement lifecycle (PostHog handbook)"
source_type: company-handbook
author: "PostHog"
date_published: undated
url: "https://posthog.com/handbook/forward-deployed-engineering/fde-engagement-lifecycle"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, fde, forward-deployed-engineering, posthog, engagement-stages, gates]
key_claims:
  - "Five pipeline stages: opportunity, scoping, pending acceptance, active engagement, closed."
  - "Every stage change has one written trigger, and each trigger is a customer action or a sent document."
  - "Scoping ends with a short proposal: measurable outcome, milestones, rough timeline, price and a shared definition of done."
  - "An engagement closes when the customer's named owner approves the final deliverable and the handover is done."
  - "Closing has six types, and a retro on closed engagements carries product gaps back to the product teams."
---

# FDE engagement lifecycle (PostHog handbook)

PostHog's public handbook page for its forward-deployed engineering (FDE) team. It is the only source found in this research that publishes stages with a written exit trigger for each. The page is undated and fetched 2026-12-19, so it is not a high-confidence source under the program rules. Confidence is medium: a primary, operational document from one vendor, read through a fetch summary. PostHog sells a product analytics platform, not a foundation model, so its engagements are smaller than OpenAI's.

## Stages and gates

The stages are a sales and delivery pipeline. Build work is one stage, not several.

| Stage | Activities | Output | Exit trigger (as quoted by the fetch) |
|---|---|---|---|
| Opportunity | Qualify: a real problem, revenue at stake, whether the customer can self-serve, fit with a standard package, whether the customer wants help | A qualified opportunity | "Once the customer agrees to a scoping call, or asks an FDE for a formal proposal, the opportunity moves to scoping." |
| Scoping | Discovery, confirm access to code, data and the project, classify and estimate, price per milestone. Free, so time-boxed | A short proposal: measurable outcome, milestones, rough timeline, price, a shared definition of done | "Once a formal FDE engagement proposal has been sent to a customer, the engagement moves to pending acceptance." |
| Pending acceptance | Answer questions, update the proposal if scope changes, pencil in a kickoff date | A signed proposal or a closure | "Once the customer signs, the engagement moves to active engagement." |
| Active engagement | Kickoff, delivery with a weekly sync and a weekly written update, new work as a new priced quote, handover | The agreed deliverables and a completed handover | "Once the customer's named owner approves the final deliverable and the handover is done, the engagement moves to closed." |
| Closed | Record the stage it closed from, run a retro, document learnings | A closure record, retro notes, product feedback | none |

## Other rules

- Closure types: completed, partial delivery, canceled, assisted, lost, disqualified. (medium)
- An active engagement can pause. Restart conditions are agreed with the customer. After two months paused, the team decides to restart or cancel. (medium)
- An opportunity with no update in 30 days drops out of the pipeline view. (medium)
- At handover the relationship returns to the account owner, who owns pricing, contracts and renewals. (medium)
- Check-ins are recommended one, two and three months after completion. (medium)
- Product feedback goes to the product engineering teams. A quarterly retro across all closed engagements sets the next quarter's objectives. (medium)

> [!gap] The page defines no prototype, pilot or production stages inside active engagement, and no durations per stage.

Used in [[Forward-Deployed Engineering Engagement Stages]]. The gate shape matches [[Gates as Checkpoints Without Documents]].
