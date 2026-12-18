---
type: synthesis
title: "BA workers copy commercial terms from a statement of work"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - workers
  - ba
  - privacy
  - upstream
status: resolved
upstream: [vault-f/UP-002]
related:
  - "[[Workers and the dispatch pipeline]]"
  - "[[Scripts]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# BA workers copy commercial terms from a statement of work

**Opened from** a co-located vault's ledger, read directly on 2026-12-19 (status there: proposed; the operator asked for the fix in the plugin session). Kind: improvement, seen twice in one session with a third instance in an older page.

**Outcome:** a BA worker leaves effort, staffing and rate figures out of the pages it writes from a statement of work, says what it left out, and the dispatcher checks the pages with a script before it reports.

## What happened

The worker rule said: no person names, headcount or contract values. A statement of work also carries effort in person-days, team shapes and hiring dependencies, and the workers read those as scope. One worker wrote an effort estimate into a delivery plan and reported it as left out. Another kept a line on hiring in a scope page. A third instance sat in a source summary from an earlier ingest. All three were found by a pattern scan the dispatcher wrote for that session, not by the workers.

## Resolution (2026-12-19, shipped in 1.3.1)

- **The class is named** in `agents/ba-suite-subagent.md` (Do NOT): effort, team size and shape, hiring and availability, rates, prices, budgets and payment milestones. A delivery plan keeps its phases, order and dependencies and loses the figures. The report has a `Left out` line.
- **`skills/wiki/scripts/commercial_check.py`** lists the patterns in the pages it is given. Delivery-team figures are `fix` findings (exit 1). Money amounts and budget words are `review` findings, because a product may show prices of its own. `--allow` waives a product term, and `--pattern` adds terms in a vault's own language. 6 tests.
- **Who runs it:** the dispatcher, on the pages a BA worker created or updated, after every worker report (the `wiki` skill, Mode ADLC BA pass), and `wrap-up` step 6c. A page with a `fix` finding goes back, whatever the worker's own report says.
- Tried on three folders of the reporting vault: 5 `fix` and 4 `review` findings, so the check is quiet enough to run on every page.

## Open

- The patterns are English. A vault that writes in another language passes its own with `--pattern`; a shared list per language is not built.
- The check cannot see a person's name or a client's name. That part of the rule still rests on the worker and on the reader.
