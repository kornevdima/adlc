---
type: concept
title: "Palantir Forward-Deployed Engagement Stages"
created: 2026-12-19
updated: 2026-12-19
tags: [concept, palantir, forward-deployed, stages, gates, roles]
confidence: medium
sources: ["[[palantir-10k-fy2020-business-model]]", "[[palantir-aip-bootcamp-flyer-2024]]", "[[pragmatic-engineer-forward-deployed-engineers]]"]
---

# Palantir forward-deployed engagement stages

Palantir publishes one formal stage model for a customer account: Acquire, Expand, Scale. It is a financial classification made at year end, not a delivery process with signed gates. The sequence people usually quote (bootcamp, pilot, production, expansion) is assembled from marketing text and earnings-call anecdotes. Palantir publishes no exit criteria or sign-off roles for it.

## The published model: Acquire, Expand, Scale

The table lists each phase with its activity and its test. The source is the fiscal 2020 annual report, so the model predates bootcamps and is potentially stale. (Source: [[palantir-10k-fy2020-business-model]], high confidence for the definitions, filed 2021.)

| Phase | Activity | Test at December 31 |
|---|---|---|
| Acquire | Short-term pilots at no or low cost to the customer; Palantir carries the loss | Under $100,000 revenue in the year |
| Expand | Palantir invests to understand the customer's problems and show value; still a loss | Over $100,000 revenue, negative contribution margin |
| Scale | Customer grows self-sufficient on the platform, with operations and maintenance support | Over $100,000 revenue, positive contribution margin |

Three properties matter for anyone copying the model:

1. The tests are outcomes measured after the fact (revenue and margin), not deliverables checked before the next stage starts.
2. Customers move back and forth between phases.
3. Staffing follows a continuous review of revenue growth and margin potential, and people can stay on an account even when that lowers margin in the short term. No gate releases or withholds them.

## The bootcamp as the entry step

An AIP Bootcamp is a one-to-five-day working session where the customer builds initial use cases alongside Palantir engineers and AI specialists. Its stated output is deployed initial use cases and a tactical plan to onboard and train users for the minimum viable product. (Source: [[palantir-aip-bootcamp-flyer-2024]], medium confidence, vendor marketing, 2024.)

Search excerpts of Palantir earnings calls add how a bootcamp leads on. They were not fetched in full, so each line is low confidence:

- Q3 2023 call (November 2023): bootcamps are named as the go-to-market approach for AIP and deliver real workflows on customer data in five days or less, against one to three months before.
- Q2 2024 call (August 2024): one customer signed a seven-figure deal 16 days after a bootcamp. Another went from a bootcamp prototype to a paid pilot in 25 days and then into initial production. Palantir described its approach as a combination of bootcamps and pilots aimed at production use cases.

These are single anecdotes chosen by the company. They show an order of events (bootcamp, paid pilot, production) and nothing about criteria.

## The sequence as it can be assembled

The table maps the commonly quoted sequence to what the sources support. The last two columns are the ones the question asks for, and they are mostly empty.

| Step | What happens | What must be true to move on | Who signs off | Confidence |
|---|---|---|---|---|
| Bootcamp | One to five days; customer builds initial use cases on the platform with Palantir engineers | Not published. Stated output: deployed initial use cases and a user onboarding plan | Not published | Medium for the activity |
| Pilot (inside Acquire) | Short-term deployment at no or low cost in the 2020 filing; a paid pilot in the 2024 anecdote | Not published. In practice a commercial event: the customer signs | Not published. By inference, the customer, through a contract | Low |
| Production (roughly Expand) | Use cases run on live data; Palantir invests to show value | Not published as a gate. The year-end test is revenue over $100,000 | Not published | Low for the mapping |
| Expansion (roughly Scale) | More use cases; customer builds on the platform itself | Not published as a gate. The year-end test is a positive contribution margin | Not published | Low for the mapping |

> [!gap] Palantir publishes no mapping between bootcamp, pilot, production and expansion and the phases Acquire, Expand and Scale. The mapping in the table is an inference made on this page and is low confidence.

> [!gap] No source read here gives exit criteria, a checklist or a named approver for any step. The only published tests are the year-end revenue and contribution margin thresholds.

## Roles

**Delta** is Palantir's name for a forward-deployed software engineer. Deltas deploy the platforms to customers, and their mandate is to achieve technical outcomes for the customer. Success is measured by impact on the customer's goal. A product engineer (Dev) holds one capability for many customers; a Delta holds many capabilities for one customer. When the platform blocks a build, Deltas configure data models or commit fixes to the platform. (Source: [[pragmatic-engineer-forward-deployed-engineers]], medium confidence, 2025-08-12.) A search excerpt quoting Palantir's definition places Deltas inside Business Development (low confidence, not fetched).

**Echo** is the name used for a deployment strategist. Search excerpts of third-party commentary and one Palantir job posting describe the split this way (low confidence, none fetched):

- The Delta owns the technical build. The Echo owns the customer's mission, stakeholders, adoption and the organizational navigation.
- A deployment strategist finds the relevant datasets by working through the customer's problems and workflows, and works with forward-deployed engineers to build stable data pipelines.
- A job posting has the Delta turn use case requirements into production-grade solutions and coordinate with the Echo for deployment readiness.
- The roles overlap: a Delta needs customer context, an Echo needs technical skill.
- Core product engineers later generalize what Echo and Delta teams built for later customers.

> [!gap] The Palantir blog post "Dev versus Delta" returned an access error, and no Palantir-authored description of the Echo role was read. Which role decides that a pilot is ready for production, or that an engagement should stop, is not published in any source read here.

## What this means for a stage model that borrows from it

- Stage names can be borrowed (bootcamp, pilot, production, expansion; or Acquire, Expand, Scale). Gates cannot, because Palantir publishes none. A harness that wants gates needs its own criteria, in the shape set out in [[Gates as Checkpoints Without Documents]].
- Palantir's own tests are commercial. Movement is marked by a contract or a margin figure, not by a delivery checklist.
- One other published forward-deployed stage model surfaced: scoping, validation, delivery, described for OpenAI in [[pragmatic-engineer-forward-deployed-engineers]]. It was not researched further here.
