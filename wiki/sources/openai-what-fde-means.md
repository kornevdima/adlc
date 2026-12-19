---
type: source
title: "What FDE means at OpenAI (Jarvis, 2026)"
source_type: vendor-essay
author: "Colin Jarvis, Head of Forward Deployed Engineering, OpenAI"
date_published: 2026-10-22
url: "https://openai.com/index/forward-deployed-engineering-means/"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, fde, forward-deployed-engineering, openai, engagement-stages]
key_claims:
  - "The essay names no engagement phases. It gives an order of work: start with the outcome, do what it takes to succeed, then follow with scale."
  - "Each engagement builds evals with the customer's experts and a solution held to a production standard."
  - "Where models already do the job, the team makes the solution repeatable with Product. Where they fall short, it defines the gap with the customer and Research."
  - "Reuse is the scale step: a second team onboarded in one day after a two-month first deployment."
---

# What FDE means at OpenAI (Jarvis, 2026)

Colin Jarvis leads forward-deployed engineering (FDE) at OpenAI. This essay is OpenAI's own description of the function. The page was read through a fetch summary, not the full text, so quoted fragments are verified only as far as that summary goes. Confidence is medium: one first-party source, written to present the team well.

## What the essay says about staging

The essay defines no named phases. It uses "scoping" once, in a telecom example where the model scored about 60% on production evals at that point. It states an order of work instead: "Start with the outcome, do what it takes to succeed, then follow with scale." (medium confidence)

> [!gap] OpenAI publishes no stage model with exit criteria. Discovery, proof of value, pilot and handover are not defined terms in this essay. Any OpenAI stage table is a reconstruction from its examples.

## What an engagement produces

- A working solution built "to a standard we can stand behind in production". (medium)
- Evals built with the customer's engineers. In the semiconductor case the evals tested whether the model generated useful tests and diagnosed chip failures correctly. (medium)
- Reusable building blocks: Codex-based plugins and skills, controlled centrally by the customer's AI centre of excellence, so that later teams onboard faster. (medium)
- A defined capability gap for Research when the model falls short. In the voice case, successive model snapshots were tracked against the customer's requirements. (medium)

## How progress is measured

The essay reports outcomes and eval scores, not stage gates. All figures are vendor-reported (low to medium confidence).

- Semiconductor: about 48% time saved through directed test generation, a 22% median performance improvement, production and early adoption in 3 to 6 months.
- Tax: about 50% higher throughput in the pilot, 90% precision and recall on rental-property returns after six weeks of engineering and practitioner review.
- Voice: evals rising from about 60% to 80% and then above 90% over six months.
- Reuse: a second team onboarded in one day after a two-month first deployment.

## Feedback into product

The essay states that what the team learns shapes OpenAI's products. Common building blocks from deployments moved into the product, and the voice model improvements now serve several deployments. (medium)

## What is absent

The essay names no deployment lead role, no go or no-go criteria, no handover step and no definition of when an engagement closes.

Used in [[Forward-Deployed Engineering Engagement Stages]]. The 2025 interview summary [[zenml-openai-fde-interview-summary]] gives the durations and the eval-first rule this essay leaves out.
