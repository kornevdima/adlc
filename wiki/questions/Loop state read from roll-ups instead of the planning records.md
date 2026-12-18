---
type: synthesis
title: "Loop state read from roll-ups instead of the planning records"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - delivery-loop
  - mission-control
  - upstream
status: resolved
upstream: [vault-f/UP-003]
related:
  - "[[Workers and the dispatch pipeline]]"
  - "[[Operating model for adlc 1.3.0]]"
  - "[[Dispatcher rules for writing ruling questions]]"
  - "[[Scripts]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# Loop state read from roll-ups instead of the planning records

**Opened from** a co-located vault's ledger, read directly on 2026-12-19 (status there: proposed; the operator asked for the fix in the plugin session). Kind: plugin bug. The operator reports it as a repeat.

**Outcome:** the delivery loop decides from the story and epic pages. The run ledger, mission control, the hot cache and the log point at those pages and no longer restate them, and a script lists any roll-up that has drifted.

## What happened

The dispatcher told the operator that two stories were waiting for rulings. Both rulings were already written on the story pages. The words came from a status line and a wrap-up note in the run ledger, written a session earlier. The operator also reported that planned work was named in the hot cache, the log or a ledger without a story or feature page, and was lost several times.

The cause was in the skill text. It made the ledger the place every status report is read from, and mission control the board the dispatcher updates and reads. Both carried free text about a story's state. That text is a second copy of the planning records and goes stale when a ruling is written on the page. Nothing required a page for work raised in a session, so the backlog and the generated board never saw it.

## Resolution (2026-12-19, shipped in 1.3.1)

- **The planning records are the loop's only input** for what to build and what is decided: the story pages, the epic page with its Gates table, the release and sprint records. `/adlc` Before Starting 2 and 3, Step 0, Step 2.1, the report and the constraints say so. When a ledger marker and a story's `status` disagree, the page wins.
- **The ledger keeps four things:** the order, one marker per story, the Carry-forward and Notes that point at records. It never states what a story waits for. Open points live on the story page under `## Open` (`frontmatter.md`, the story record), and a line is deleted when its ruling is written.
- **Mission control is written by the dispatcher and never read by it to decide.** Its "Blocked on" and "Human gates open" cells link the page that holds the open point (`mission-control.md`).
- **Planned work gets a page before any roll-up names it:** a draft story, a feature page, an open question or a decision (`/adlc` Step 2, `wrap-up` step 6). An unconfirmed finding is a question page or a draft defect story, no longer a ledger note.
- **`skills/wiki/scripts/records_check.py`** lists three kinds of drift: a ledger marker that disagrees with the story's `status`, a ledger line that says what a story waits for, and a work-item id named in a ledger, mission control, `hot.md` or a recent log entry that has no page. It runs at every story close, in `wrap-up` and in `wiki-lint` 6c. 7 tests.
- Run read-only on the reporting vault: 2 ledgers, 2 lines that state what a story waits for, no marker drift, no id without a page.

## Open

- The script sees ids. Work described in a roll-up without an id is invisible to it; the rule to file the page as the work is raised covers that case, and only a reader can check it.
- No eval case covers the new rule yet. Evals were not run for this release, on the operator's word; the case to write is a ledger note that contradicts a story page.
