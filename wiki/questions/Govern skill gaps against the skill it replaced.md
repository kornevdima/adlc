---
type: question
title: "Govern skill gaps against the skill it replaced"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - governance
  - proposal
status: resolved
related:
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
  - "[[ADLC v3 spec - wiki layout, capability pages and deltas]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[Skills and routing]]"
  - "[[Shared references]]"
  - "[[Evals]]"
---

# Govern skill gaps against the skill it replaced

**The answer.** In 3.0.0 the `govern` skill answers one question about one tool and leaves a decision record. It does that part well. It lost everything the old product-management skill kept between sessions: an approval with an expiry, a list of approvals, the review a vendor event forces, and the report over all of it. The forms it points to were moved without a rewrite and contradict it. Nothing reads a ruling after it is accepted. This page lists what was checked, the fix that fits the version 3 shape, and five decisions. The operator took the five defaults on 2026-12-19 and the fix is built. It is part of 3.0.0: the plugin was not installed anywhere yet, so the version did not change.

## What was checked

Read on 2026-12-19, on `main` at 3.0.0: `skills/govern/SKILL.md`, `references/governance.md`, `templates/pages/decision.md`, the decision part of `adlc/index.py`, `adlc/ready.py`, the four workflow files, `schemas/profile.schema.json`, `evals/README.md`, and the removed skill as it stood before the commit that replaced it. The commands the skill names (`adlc profile show risk`, `adlc profile show access`, `adlc index next DEC`) were run on a scratch copy of the lending-library fixture and work.

## Findings

The table lists each finding and the evidence for it.

| # | Finding | Evidence |
|---|---|---|
| 1 | The reference contradicts the skill | `references/governance.md` is still titled "Product Management Layer". It sends the reader to "SKILL.md, Registry and Persistence", a section that no longer exists. It writes to a `governance/` folder with its own decision log and its own ids, and hands off to "shift-left Gate 1". The skill says the outcome is one record under `wiki/decisions/` with an id from the index |
| 2 | A ruling has no expiry, no tool and no use case | The decision template's frontmatter is `id`, `status`, `decided_by`, `decided_on`, `evidence`, `superseded_by`. The index keeps a decision's page, title and status only. So the plugin cannot list approvals, say which are due, or find the rulings that depend on one vendor |
| 3 | A vendor event has no procedure | The old skill put every approval that depended on an acquired or closed vendor under review and wrote a migration checklist. The checklist form is still in the reference; no step in the skill calls it |
| 4 | A tool in use that was never ruled on is not caught | The old skill opened an intake after the fact. The new one has no such step |
| 5 | Nothing reads an accepted ruling | The skill says "nothing is built on a tool until there is one". No workflow step, the readiness check or the session-start hook looks at a decision record. The sentence is held by nothing |
| 6 | The skill's last rule names a place that does not fit | It says a ruling that limits an agent "is also set in the profile's access field". That field holds, per environment, what may be read and written, the identity and the commands kept for the operator. It has no place for "this tool is not approved for this purpose" |
| 7 | No eval case | The old skill had eight. The evals guide lists `govern` as not covered |
| 8 | The asset register and the unused-subscription check are reduced to one table row | "What do we already have" is in the skill's table, with no register to read and no form the skill fills |

Outside this page: `references/routes.md` still describes version 1 skills and workers, and no version 3 file points to it. The log entry for work package 9 already records that the references' prose describes version 1. That is a wider clean-up than governance.

## Proposal

The old registry does not come back. A ruling stays a decision record, and the standing state the old skill kept in seven files becomes four frontmatter fields the index already knows how to read.

1. **A governance ruling is a decision record with four more fields.** `scope: governance`, `tool`, `use_case` and `expires`. The template gains them as optional fields; `adlc index build` copies them into the decision's entry; the index schema allows them. One tool approved for two purposes is two records, as the old rule required.
2. **One register answers the status questions.** `adlc index register approvals` prints the governance records: tool, use case, status, expiry, with a mark on each one that is past its date or within 60 days of it. That replaces the approval registry, the status report and the "near expiry" list. `--tool <name>` narrows it to one vendor, which is the list a vendor event needs.
3. **The session-start hook names what is due.** It already prints facts due for a re-check. It gains one line when an approval is past its date. That is the named mechanism the old skill asked for in place of "expires by itself".
4. **The skill gains three short steps.** A vendor event: list the vendor's rulings from the register and draft, for each, a record that supersedes it, with the migration checklist in its Consequences. A tool found in use with no ruling: an intake first, marked as after the fact. A status question: the register, never memory.
5. **The reference is rewritten to the five forms the skill fills.** Intake, vendor review, buy or build, compliance scope, migration checklist. Each says which section of the decision record it goes into. The old ids, the registry paths, the modes, the decision log and the hand-off packet are removed.
6. **The rule about the profile is corrected.** A ruling that limits an agent goes into the record's Rules section. When it binds the team it becomes a rule in the vault's `AGENTS.md`, as the plan's decision on standing rulings already says. Only a command kept for the operator goes into the profile.
7. **Three eval cases, taken from the old eight.** Two purposes on one tool give two records and two compliance scopes. A vendor that closes puts its rulings under review with a checklist. A status question is answered from the register. Each runs on the lending-library fixture with two governance records added.

Size: one template, about 30 lines in `adlc/index.py` and the hook with tests, the index schema, the skill within its budget, the reference, three eval cases. It went into 3.0.0 before the first install.

## Decisions for the operator

Each row has a proposed default. The build uses the default unless ruled otherwise.

| # | Decision | Default |
|---|---|---|
| G1 | Does readiness refuse an epic while a tool the project uses has no accepted ruling | No. The profile has no list of tools, and adding one makes a new required field for every project. The sentence in the skill is reworded to what is true: the hook reports what is due, a person decides |
| G2 | Does the asset register and the unused-subscription check stay in the plugin | No. It is about what a company pays for, not about what a project builds. The row leaves the skill's table |
| G3 | Does `discover` read accepted governance rulings | Yes, as input only: the compliance scope of a ruling is named in the PRD step's description, so its obligations reach the requirements. No new workflow step |
| G4 | The warning window before an expiry | 60 days, the old skill's figure, set in the profile beside the facts re-check period |
| G5 | Does a rewrite of `references/routes.md` and the other version 1 prose join this change | No. A separate change, after an inventory of which references a version 3 file still loads |

## Not verified

- The three eval cases were written and their scaffolds tested; none was run against a model.

- `govern` has not been run in a session on version 3. The findings come from reading the files and running three commands.
- Whether the skill stays within its size budget after the three steps is not measured.
- The old skill's eval results were not compared; its result files were deleted from the working copy on 2026-12-19 as leftovers.
