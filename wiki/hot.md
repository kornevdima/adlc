---
type: meta
title: "Hot Cache"
updated: 2026-12-19T00:00:00
tags:
  - meta
  - hot-cache
status: evergreen
related:
  - "[[index]]"
  - "[[log]]"
  - "[[Plugin architecture overview]]"
  - "[[Loop state read from roll-ups instead of the planning records]]"
  - "[[Single plugin defects from a vault's occurrence table]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# Recent context

Navigation: [[index]] | [[log]]

## Last updated

**2026-12-19 (session: one vault's upstream ledger, 1.3.1)**. The operator pointed at a co-located vault's ledger (`vault-f`): three entries and twelve single occurrences, all reviewed and fixed in the working tree. The manifests read 1.3.1 and `upstream-shipped.md` has three new rows. 92 Python tests pass across eleven files. No evals were run, on the operator's word. Nothing is committed or pushed. Detail in the log entry of this date.

What changed, by page:

- [[Glossary reads story families as id clashes]] (vault-f/UP-001, also closes the hand-delivered report of the same number): one id grammar in `glossary.py`.
- [[BA workers copy commercial terms from a statement of work]] (vault-f/UP-002): the worker rule and `commercial_check.py`.
- [[Loop state read from roll-ups instead of the planning records]] (vault-f/UP-003): the story and epic pages are the loop's only input; `records_check.py`.
- [[Single plugin defects from a vault's occurrence table]]: `relink.py`, `build_index_json.py`, `tells_check.py`, `detect.py`, `update.py` with `guards.py`, the BA worker hand-backs, the BA pass route, tests that never exit.

## Key recent facts

- **The hot-cache template is sentence case now** (`Recent context`, `Last updated`, `Key recent facts`, `Recent changes`, `Active threads`): the old headings failed the plugin's own writing check. The session hooks name the new headings.
- **A fix can ship from an entry that was never `sent`.** The upstream check in `/adlc` and `wrap-up` matches every entry not yet shipped or declined.
- **A vault can reuse a report number** after it removes its ledger; one shipped row may close both reports (`adlc-upstream.md`, On the plugin side).
- **graphify's own scan already honours the root `.gitignore`**; `detect.py` adds nested and global ignore files through `git check-ignore`.
- **Eval graders** (from 1.3.0): `input_match` anchors on `"file_path"`; a trace judge sees about 20,000 characters; the two `network` cases cannot pass in the runner's sandbox.
- `migrate_1_3.py` has no mode check: run it on the product vault only.

## Active threads

- **1.3.1 release steps left:** the operator reads the diff; one commit, no co-author trailer; push; the vaults update, add the two allow lines from `permissions.md` and close their entries. The open points are on the four pages above, each under Open.
- **Evals owed for 1.3.1:** none run. The case to write first is on [[Loop state read from roll-ups instead of the planning records]] (Open); the backlog is [[Plugin eval suites for claude plugin eval]].
- **1.3.0 follow-ups:** migrate the co-located vaults with `migrate_1_3.py` (dry run first), then the steps of `migration-1.3.md`.
- **EGM in 1.4.0** (ruling 2026-11-08): plan agreed in outline, the key name and the phase 1 scope open; a spike first. No question page exists for it yet, which the new rule on planned work says it should have.
- **Dash sweep** across `wiki/`, `skills/` and `agents/`, one dedicated commit.
- **Carried over:** the open tasks [[Integrate the wiki toolset into the ADLC workers]], [[Operator profile - learn engagement style from corrections]], [[Configurable subagent models per host]]; from other vaults' ledgers, the items not addressed (vault-a public-repo records, its UP-002 and UP-011).
