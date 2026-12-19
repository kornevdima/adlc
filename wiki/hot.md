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
  - "[[Wiki work through skills, Semble search and rules as files]]"
  - "[[Loop state read from roll-ups instead of the planning records]]"
  - "[[Single plugin defects from a vault's occurrence table]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# Recent context

Navigation: [[index]] | [[log]]

## Last updated

**2026-12-19, after the release: 3.0.0 is on `main`; a clean-up, the governance fix and the gaps in version 3 are built on branch `fix/govern-3.0.1` and stay version 3.0.0,** because the plugin was not installed anywhere yet. The plan and what each package changed is [[Housekeeping plan after the version 3 release]], every package marked done. The clean-up deleted the 13 references nothing loaded and added a check that keeps the folder clean. The gaps: a failed verification and a design review that asks for changes return to the builder; discovery has the operator's gate on architecture and refuses a backlog with a blocking question; the last story done closes and archives its epic; `adlc index glossary` prints the project's terms and ids. Nothing of this has run in a session and none of it has an eval case: that is the next thing to do, with the three `govern` cases. Old rules do not move back unless they pass the test on the plan page. Commits in this repository carry the personal address.

**2026-12-19, first build session of version 3: all ten work packages are built. What is left is the operator's: read the diff, commit and push, then run the plugin on a real story.** WP0 to WP8 are nine commits on `v3`, not pushed; WP9 is uncommitted. WP9: ten eval cases, all at 1.00 in one run each; the architecture pages, `README.md` and `AGENTS.md` rewritten for version 3; the manifests at 3.0.0; `references/moving-to-v3.md`. The evals found that `adlc` was not on a session's shell path; the session-start hook now puts it there. In one case a session took a delivery run to the contract gate. No worker has been dispatched in a run yet. WP8 is the reader contract, `references/reader-contract.md`, with the reader's own work as nine stories on [[Reader work for ADLC v3]]. WP7 is discovery: `adlc sources` with the manifest and the inventory of an older vault, and a discovery workflow whose check gates hold that no capability page is written before the list is approved and that an older vault's requirement ids are kept. 186 tests. WP6 replaced the whole prompt layer: twelve operator skills and sixteen technical ones, `references/` and `templates/` at the plugin root, the check scripts in `adlc/checks/`; the 1.3 skills and workers are gone from this branch. 175 tests. What is left undone in the prompt layer is listed in [[ADLC v3 spec - plugin structure, skills, workers and hooks]]. WP5 is the workers: eight definitions in `agents/` beside the 17 of 1.3, and their shared rules as the preloaded skill `worker-rules`, 165 tests in all. WP4 is the hooks: `adlc hook <event>` behind five entries in `hooks/hooks.json`, and `adlc handback check`, 157 tests in all. A live probe showed that a worker's report is refused at the hand-back tool call, not at the stop; the detail is in [[ADLC v3 spec - plugin structure, skills, workers and hooks]]. WP3 is the run engine: four workflow files, `adlc run`, a project's edits to a workflow, `adlc footprint`, 124 tests in all; what it settled is in [[ADLC v3 spec - workflows]]. WP2 is the wiki layout: `adlc index`, `adlc delta` and `adlc lint`, seven page templates and the fixture vault `evals/_fixtures/v3-library/`, 89 tests in all; what it settled is in [[ADLC v3 spec - wiki layout, capability pages and deltas]]. WP0 is 1.3.3: the four defects from [[Upstream ledgers reviewed on 2026-12-19]] (one rule on editing app code in four worker files, the footprint script's false positives and a `diff` command, two writing-checker rules, four rows in `upstream-shipped.md`). WP1 is the `adlc` command: the package `adlc/` at the plugin root, `bin/adlc`, six schemas in `schemas/`, and the subcommands `init`, `profile`, `ready`, `facts` and `work`, with 53 tests. What was built differently from the draft is in [[ADLC v3 spec - the adlc folder, schemas and command]]. 

**2026-12-19, end of the design session: start at [[ADLC v3 implementation plan]].** Version 3 of the plugin is designed and planned, not built. The architecture is [[Proposed architecture for project scaffolding and rule enforcement]] (eleven rulings by the operator); four `ADLC v3 spec` pages hold the detail; [[Upstream ledgers reviewed on 2026-12-19]] holds the reports it answers. The next session does WP0 (four defects, as 1.3.3) and WP1 (the `adlc` command, the schemas, the `.adlc` folder). Everything from this session is uncommitted on `release/1.3.2`; the operator commits.

**2026-12-19 (later the same day, no release)**. Two co-located vaults' upstream ledgers were reviewed against 1.3.2 and nothing open in them had reached the plugin. The operator asked for the architecture before any fix: [[Proposed architecture for project scaffolding and rule enforcement]] (open, nothing built). Research then checked it against published practice: [[Research FDE governance and wiki structure]]. `.raw/` is gitignored and untracked in this repo; the pattern spec moved to `skills/wiki/references/`. All of it is uncommitted on `release/1.3.2`.

**2026-12-19 (one session, two releases)**. First 1.3.1: a co-located vault's upstream ledger (`vault-f`), three entries and twelve single occurrences, all fixed; committed on branch `release/1.3.1`, not pushed. Then 1.3.2, on branch `release/1.3.2`, uncommitted: wiki work goes through skills, Semble searches the wiki, project rules are files ([[Wiki work through skills, Semble search and rules as files]]). 99 Python tests pass across eleven files. No evals were run, on the operator's word. Detail in the two log entries of this date.

What 1.3.2 changed: `wiki-query` has a `locate` mode and is the one entry point for search; every worker that touches the wiki has the Skill tool and one shared section; the session-start and subagent-start hooks print `toolset.py hint`; `AGENTS.md` carries one plugin-owned section between `adlc:begin wiki` and `adlc:end wiki`; `/project-profile` reviews what exists, writes rules to `.agents/rules/` and configures the tools (`tools` and `rule` modes).

What 1.3.1 changed is on four pages: [[Glossary reads story families as id clashes]], [[BA workers copy commercial terms from a statement of work]], [[Loop state read from roll-ups instead of the planning records]], [[Single plugin defects from a vault's occurrence table]].

## Key recent facts

- **The hot-cache template is sentence case now** (`Recent context`, `Last updated`, `Key recent facts`, `Recent changes`, `Active threads`): the old headings failed the plugin's own writing check. The session hooks name the new headings.
- **A fix can ship from an entry that was never `sent`.** The upstream check in `/adlc` and `wrap-up` matches every entry not yet shipped or declined.
- **Eval graders** (from 1.3.0): `input_match` anchors on `"file_path"`; a trace judge sees about 20,000 characters; the two `network` cases cannot pass in the runner's sandbox.
- `migrate_1_3.py` has no mode check: run it on the product vault only.

## Active threads

- **Version 3 build:** [[ADLC v3 implementation plan]], ten work packages, all built; the first run on a real story is next. D12 was used as proposed. D9 (one method worker) and D14 (the names) were used as proposed. D2, D3, D4 and D6 were also used as proposed. Fourteen decisions carry a proposed default; D1, D5 and D7 were used as proposed. The operator may rule on any of the others before the build reaches it.
- **1.3.3 release steps:** the operator reads the diff and commits; the two vaults whose reports it closes update and close their entries; the vault listed as `vault-g` re-keys its ledger.
- **Release steps left:** the operator reads the 1.3.2 diff; one commit, no co-author trailer; push both branches or merge to main; the vaults update, run `/project-profile tools` at the vault root and per service, add the allow lines `toolset.py allow` lists, and close their upstream entries.
- **1.3.2 field test:** the first delivery run after the update shows whether a worker calls `wiki-query` and whether a skill load prompts; the open points are on [[Wiki work through skills, Semble search and rules as files]] (Open).
- **Evals owed for 1.3.1 and 1.3.2:** none run. The case to write first is on [[Loop state read from roll-ups instead of the planning records]] (Open); the backlog is [[Plugin eval suites for claude plugin eval]].
- **1.3.0 follow-ups:** migrate the co-located vaults with `migrate_1_3.py` (dry run first), then the steps of `migration-1.3.md`.
- **EGM in 1.4.0** (ruling 2026-11-08): plan agreed in outline, the key name and the phase 1 scope open; a spike first. No question page exists for it yet, which the new rule on planned work says it should have.
- **Carried over:** the open tasks [[Integrate the wiki toolset into the ADLC workers]], [[Operator profile - learn engagement style from corrections]], [[Configurable subagent models per host]]; from other vaults' ledgers, the items not addressed (vault-a public-repo records, its UP-002 and UP-011).
