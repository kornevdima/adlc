---
type: source
title: "Forward deployed engineering: bringing enterprise LLM applications to production (ZenML summary of a Jarvis interview)"
source_type: secondary-summary
author: "ZenML LLMOps Database, summarizing an interview with Colin Jarvis (OpenAI)"
date_published: 2025
url: "https://www.zenml.io/llmops-database/forward-deployed-engineering-bringing-enterprise-llm-applications-to-production"
confidence: low
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, fde, forward-deployed-engineering, openai, evals, engagement-stages]
key_claims:
  - "The interview names no formal phases. The order embed, define evals, build, pilot for trust, expand, extract product is reconstructed from its examples."
  - "No LLM-based code counts as done until verification exists. Customer experts write the labeled eval sets."
  - "At Morgan Stanley the pipeline took 6 to 8 weeks and the trust-building pilot about 4 more months."
  - "Engagements are selected for value in the tens of millions to low billions and for sitting at the core of the customer's business."
---

# ZenML summary of a Colin Jarvis interview on OpenAI FDE (2025)

A third-party written summary of a video interview with Colin Jarvis, who leads OpenAI's forward-deployed engineering team. The page gives the year 2025 and no exact date. The video itself was not checked. Confidence is low for every claim here: one secondhand summary, read through a fetch summary. It is filed because it carries the durations and the eval rule that OpenAI's own essay ([[openai-what-fde-means]]) leaves out.

## Order of work, reconstructed

The source names no phases. The fetch summary reconstructs this order from the cases described. (low confidence)

| Step | What happens | What it produces | Duration given |
|---|---|---|---|
| Embed and map the domain | Engineers sit on site and map the value chain to pick the highest-value target | A chosen target (verification, in the semiconductor case) | "several weeks" |
| Define evals before building | Customer experts label evaluation sets, for example expert trajectories of 20 or more actions | Labeled eval sets | not given |
| Build the pipeline | Retrieval tuning, guardrails, basic evals | A working pipeline | 6 to 8 weeks (Morgan Stanley) |
| Pilot and build trust | Pilots, user feedback, eval refinement, verification tools | Adoption by the users | about 4 more months (Morgan Stanley) |
| Expand across use cases | The same team takes further use cases | 10 use cases in the semiconductor case | not given |
| Extract product | Patterns move into frameworks and products | Swarm, then the Agents SDK, then AgentKit | not given |

## Gates the source describes

- Feasibility: 10 trials in the Playground. Seven or eight successes suggest the use case works in production. This is the only numeric threshold. (low)
- Done: "no LLM-based code is considered done until verification exists". (low)
- Hard constraints are checked deterministically every time, not by the model (automotive supply chain case). (low)
- Go-live at Morgan Stanley was gated by advisor trust and adoption, which reached 98%. No accuracy threshold is given. (low)

## Selection

Problems worth tens of millions to low billions, at the core of the business. The portfolio is split between engagements with a clear product hypothesis and engagements that yield research learnings. The team turns down services work that does not advance those goals. No walk-away list is given. (low)

## Feedback into product

Reuse was about 20% for the first customer and about 50% after two or three more. The stated lesson: generalizing too early fails, and going deep on one customer's problem surfaces the reusable pattern. (low)

> [!gap] The source describes no handover step and no closing criteria. The step table is a reconstruction, not a model OpenAI published.

Used in [[Forward-Deployed Engineering Engagement Stages]].
