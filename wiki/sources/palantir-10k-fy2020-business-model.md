---
type: source
title: "Palantir Form 10-K for fiscal year 2020: the Acquire, Expand, Scale account model"
source_type: company-filing
author: "Palantir Technologies Inc."
date_published: 2021
url: "https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm"
confidence: high
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, palantir, forward-deployed, stages, gates]
key_claims:
  - "Palantir's account model has three phases: Acquire, Expand and Scale."
  - "Acquire: less than $100,000 in revenue from the customer in the calendar year. Work is short-term pilot deployments at no or low cost to the customer, run at a loss."
  - "Expand: more than $100,000 in revenue and a negative contribution margin for the year."
  - "Scale: more than $100,000 in revenue and a positive contribution margin for the year."
  - "Customers are sorted into cohorts on December 31 each year and can move back and forth between phases."
  - "Contribution margin is revenue less cost of revenue and sales and marketing expenses, excluding stock-based compensation, divided by revenue."
---

# Palantir Form 10-K for fiscal year 2020: the account model

This is Palantir's annual report for the year ended December 31, 2020, filed with the US Securities and Exchange Commission in early 2021 (the cover page gives share counts as of February 19, 2021; the exact filing date was not read). It is the primary published source for how Palantir stages a customer account. The filing is over 3 years old, so the figures are stale and the phase definitions are potentially stale. A search excerpt shows the fiscal 2021 filing repeats the three phases; the fiscal 2024 and 2025 filings were not read.

The page was read in windows through a fetch tool that relays short quoted fragments, so the wording below is close to the filing but not a full verbatim copy.

## The three phases

The table gives each phase, what Palantir does in it, and the test that places a customer there.

| Phase | What happens | Test, applied at year end |
|---|---|---|
| Acquire | Short-term pilot deployments at no or low cost to the customer. Palantir bears the cost and operates the account at a loss. | Less than $100,000 in revenue from the customer that year |
| Expand | Palantir invests to understand the customer's problems and show value. The account still runs at a loss as measured by contribution margin. | More than $100,000 in revenue and a negative contribution margin that year |
| Scale | The customer becomes more self-sufficient and builds on the platforms, with operations and maintenance support from Palantir. | More than $100,000 in revenue and a positive contribution margin that year |

Confidence: high for the definitions (company filing, read directly).

## How the classification works

- Palantir sorts all customers into cohorts on December 31 each year. Customers can move back and forth between phases.
- The tests are financial and retrospective. They describe where an account ended the year. They are not approval steps that a named role signs before work continues.
- Outside the cohort tables, the filing says Palantir evaluates revenue growth and margin potential on a continuous basis and allocates personnel, including forward-deployed engineers, to the highest revenue growth opportunities. It also says resources can stay on a customer even when that lowers contribution margin in the short term.
- The Sales and Marketing section ties the functions to the phases: customer acquisition in Acquire, account growth in Expand.

## Figures for the 2019 cohorts

| Phase at end of 2019 | 2019 revenue | 2019 contribution | Same customers in 2020 |
|---|---|---|---|
| Acquire | $0.6 million | Loss of $65.4 million | $77.1 million revenue, $13.2 million contribution profit |
| Expand | $176.3 million | Margin of minus 43% | $360.4 million revenue, 47% margin |
| Scale | $565.7 million | Margin of 55% | $613.4 million revenue, 70% margin |

Total 2019 revenue was $742.6 million.

## What the filing does not say

> [!gap] The filing names no bootcamp stage, no "pilot to production" gate, no exit criteria beyond the revenue and margin tests, and no role that signs a phase change. It mentions forward-deployed engineers only as a resource that is allocated and as people who help customers find new use cases. Delta and Echo do not appear in the windows read.

Used in [[Palantir Forward-Deployed Engagement Stages]].
