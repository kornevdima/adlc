---
type: question
title: "References that still describe the version 1 layout"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - references
  - proposal
status: resolved
related:
  - "[[Housekeeping plan after the version 3 release]]"
  - "[[Govern skill gaps against the skill it replaced]]"
  - "[[Shared references]]"
  - "[[Skills and routing]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
  - "[[ADLC v3 implementation plan]]"
---

# References that still describe the version 1 layout

**The answer.** Yes, widely. Of the 68 files under `references/`, 7 are current, 41 are method documents that a skill loads with a sentence saying the layout in them no longer applies, 4 are loaded by a skill with no such sentence and send the reader to things that are gone, 3 are loaded only by a helper script and name removed skills, and 13 are loaded by nothing in version 3. Eighteen of the 39 relative links between references are dead. This page is the inventory. The plan that follows from it, with a rule-by-rule review of what version 3 already covers, is [[Housekeeping plan after the version 3 release]]; its decisions K1 to K10 replace R1 to R5 below. **Done on 2026-12-19, before the first install of 3.0.0.** The 13 files of group E are deleted, groups C and D and the three adaptation notes of group B are rewritten, no relative link is dead, and `adlc/checks/references_check.py` fails the release when a reference is loaded by nothing. The counts below describe the folder as it was.

## How it was checked

On `main` at 3.0.0, on 2026-12-19. Every mention of a `references/` path was collected from the skills, the workers, the workflows, the templates, the hooks, the `adlc` package, `bin/`, `README.md` and `AGENTS.md`; that gives who loads each file. Each reference was then searched for the version 1 names: the old wiki folders (`requirements/`, `user-stories/`, `features/`, `sprints/`, `governance/`), the old skills and workers, the removed scripts, the `Toolset:` block, `hot.md` and `Mode ADLC`. Every relative link was resolved. The counts come from that search; the lines quoted below were read.

## The five groups

The table lists each group, its files and what is wrong.

| Group | Files | State |
|---|---|---|
| A. Current | `ai-tells.md`, `reader-contract.md`, `rest-api.md`, `permissions.md`, `moving-to-v3.md`, `upstream-shipped.md`, `llm-wiki-pattern-spec.md` | Nothing to do. The last three name old things on purpose: a migration note, a history of shipped fixes, and an outside specification kept as received |
| B. Method documents behind an override | `ba/` (39 files), `shift-left/` (2 files) | The loading skill says "written for another layout, this skill applies instead". The documents still name `wiki/requirements/`, `wiki/features/`, `user-stories/`, a page per requirement, the old workers and `wrap-up`. Most of it sits in four files: `ba/_index.md`, `ba/ba-prd.md`, `shift-left/_index.md` and the advisor |
| C. Loaded by a skill, no override | `governance.md`, `adlc-upstream.md`, `mcp-setup.md`, `writing-style.md` | Each sends its reader to something removed. Detail below |
| D. Loaded by a helper script only | `engineering-ub-mode.md`, `service-worktrees.md`, `team-sync.md` | `README.md` offers the three scripts. The documents rest on the `Toolset:` block, `/project-profile`, the old builder and reviewer, `hot.md`, `wrap-up`, and the old folder ownership table |
| E. Loaded by nothing | `routes.md`, `technical-planning.md`, `ba-suite-pipeline.md`, `operator-profile.md`, `review-policy.md`, `research-program.md`, `git-flow.md`, `git-setup.md`, `concerns/` (5 files) | Version 1 prose with no reader. Whether each still holds something version 3 lacks is the open point |

### Group C in detail

These four reach a session today, so they are the ones that can mislead.

- **`governance.md`**, loaded by `govern`: the old registry, ids and decision log. Covered by [[Govern skill gaps against the skill it replaced]].
- **`adlc-upstream.md`**, loaded by `close`: tells the reader to send a report with `/adlc upstream` and at `/adlc distill`, names `wrap-up`, gives `agents/feature-tester.md` and "`/adlc` Step 2" as an example target, and `hot.md` and `relink.py` as examples. None of these exists. The ledger form itself is still right.
- **`mcp-setup.md`**, loaded by `reader-obsidian`: opens with the `Toolset:` block and links `toolset.md`, which is gone. Its last section is about "Mode ADLC" and the old export worker.
- **`writing-style.md`**, loaded by `writing-method` and named in this repository's `AGENTS.md`: says every identifier has a glossary entry built by `skills/wiki/scripts/glossary.py`, and points to the `technical-writer` skill for translation rules. The script and the skill are removed, and the `adlc` command has no glossary subcommand.

### Group D in detail

- The three scripts' own header comments point to `skills/wiki/references/`, the folder the references left.
- `service-worktrees.md` gives a command that runs `skills/wiki/scripts/toolset.py`. The file is gone, so the command fails.
- `add-service-worktree.sh` ends by telling the operator to run `/project-profile`; `setup-team.sh` writes a line into a vault that names `/adlc` and `mission-control.md`. Neither exists.
- `team-sync.md` assigns people to `requirements/`, `epics/`, `user-stories/` and `sprints/`.

### Dead links

Eighteen relative links point to a file that is not there: `modes.md`, `mission-control.md`, `records.md`, `toolset.md` and three paths into `skills/wiki/references/`. Seventeen are in groups C, D and E; one is a placeholder inside the outside specification.

## Proposal

1. **Group C is fixed first, as part of 3.0.1.** `governance.md` is already planned. `adlc-upstream.md`, `mcp-setup.md` and `writing-style.md` get the dead pointers replaced by what version 3 has, or cut where it has nothing.
2. **Group D: the scripts and their documents are brought to version 3 or removed, each on its own.** The worktree script and the engineering mode are offered in `README.md`, so they stay and are corrected. `team-sync.md` is rewritten around the version 3 folders, or cut down to the parts that still apply (pull first, one dispatcher per epic, the secret scan).
3. **Group E is read once for what version 3 lacks, then deleted.** A rule that still applies moves into the skill or worker that needs it; everything else goes. The git history keeps the old text.
4. **Group B: the two index files and `ba-prd.md` are rewritten; the rest keeps the override.** The index files are the adaptation notes, so they should describe version 3. Rewriting all 41 method documents is not worth it while the override holds.
5. **A check keeps it from coming back.** `adlc/checks/budgets.py`, or a small script beside it, fails the release when a reference holds a dead relative link or is loaded by nothing and is not on a short allow list.

## Decisions for the operator

Each row has a proposed default.

| # | Decision | Default |
|---|---|---|
| R1 | Do the three group C files join the governance change in 3.0.1 | Yes |
| R2 | Group E: delete after one read, or keep as background | Delete. An unloaded file that describes a removed design is read by a person or a search and taken as current |
| R3 | `team-sync.md` and `setup-team.sh`: rewrite or remove | Rewrite, short. A second person joining a vault is still a real case |
| R4 | The method documents of group B beyond the three named files | Leave behind the override |
| R5 | The release check for dead links and unloaded references | Yes, in the change that clears group E, so it passes on the day it lands |

## Not verified

- The search was by name. A reference can describe the old layout in words the patterns do not catch; groups B and E were not read line by line.
- Whether the three helper scripts still run end to end on a version 3 vault was not tried.
- Whether a session follows the override in the two method skills, or a path from a method document, has not been observed in a run.
