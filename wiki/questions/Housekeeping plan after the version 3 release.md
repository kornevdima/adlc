---
type: synthesis
title: "Housekeeping plan after the version 3 release"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - plan
  - housekeeping
status: open
related:
  - "[[References that still describe the version 1 layout]]"
  - "[[Govern skill gaps against the skill it replaced]]"
  - "[[ADLC v3 implementation plan]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
  - "[[ADLC v3 spec - workflows]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[ADLC v3 spec - wiki layout, capability pages and deltas]]"
  - "[[Shared references]]"
  - "[[Scripts]]"
---

# Housekeeping plan after the version 3 release

**What this page is.** The plan for removing what version 1 left behind in the plugin, and for closing the gaps in version 3 that reading those leftovers exposed. Version 3 dropped most of version 1 on purpose. This plan does not bring a dropped thing back: an old rule returns only when it passes the test below, and the operator ruled on the two things that do return (the glossary, and the hooks for two other hosts). It is written so a session with no memory of this one can start from it. Nothing in it is built except the first package.

**The answer in short.** The old text goes. Of 187 rules in the 13 references that nothing loads, 77 are already stated in version 3 and 60 rest on something removed. Of the 50 left, four pass the test and move; the rest were dropped on purpose and stay dropped. The work is in three sizes: small text fixes that ship with 3.0.1, a clean-up release that deletes the old files, and a design release for the gaps in version 3 itself.

**The test for an old rule.** Version 3 was cleaned on purpose: its architecture page says a rule is a check when a check can hold it, that every fix had added a sentence, and that prose is kept for judgment, in fewer words and in one place. An old rule is carried over only when all three hold:

1. Version 3 keeps the thing the rule is about. A rule about a removed folder, skill, worker or block fails here.
2. The architecture and the specifications do not list it as dropped. The specification's table of what the worker definitions leave out is the reference.
3. It can be held by a check or a scaffold file, or it finishes something version 3 already decided and left half built. A sentence of advice that nothing checks and nothing consumes fails here.

Statuses: `[ ]` not started, `[→]` in progress, `[✓]` done, `[!]` blocked.

- [✓] H0 The governance fix
- [✓] H1 The three references a skill still loads
- [✓] H2 The adaptation notes of the two method folders
- [✓] H3 The helper scripts and their documents (the two that install from the network were not run)
- [✓] H4 The unloaded references: deleted, after the three things that passed the test
- [✓] H5 Leftovers in the repository (the local branches are the operator's to delete)
- [✓] H6 The gaps in version 3 itself (built; no session has run them)
- [✓] H7 The release check and the as-built pages

**Built on 2026-12-19,** on branch `fix/govern-3.0.1`: the clean-up in one commit, the gaps of H6 after it. The operator ruled that the version stays 3.0.0: the plugin was not installed anywhere yet, so the clean-up goes into the first release and nothing is bumped. What differs from the plan as written below is listed under "What the build changed".

## How the review was done

Three readers each took a group of files on 2026-12-19 and compared them, rule by rule, with the version 3 skills, workers, workflows, command, schemas and templates. Each verdict of "covered" names a file and a line the reader opened. Four of their claims were checked again by hand and hold: the delivery workflow has no gate on the verifier's verdict or on the design review's; no skill or workflow names the `deployer` worker; nothing reads the profile's `toolset` field; `worker-rules` still names the hot cache. The rest of their findings are taken as reported.

The table lists the four verdicts and their counts across the 13 unloaded files.

| Verdict | Meaning | Count |
|---|---|---|
| Covered | Version 3 states the same rule | 77 |
| Obsolete | Rests on something removed, or contradicts version 3 | 60 |
| Partly | Version 3 states part of it | 33 |
| Gap | Still applies, stated nowhere | 17 |

## Start here

**Read, in this order.**

1. This page.
2. [[References that still describe the version 1 layout]]: the inventory, the five groups and who loads each file.
3. The four `ADLC v3 spec` pages, for the design the fixes must fit.
4. [[Shared references]], [[Scripts]], [[Skills and routing]], [[Hooks and host adapters]]: the as-built pages that change with each package.

**The state of the repository.** Branch `fix/govern-3.0.1`, cut from `main` at 3.0.0, holds the governance fix, the clean-up and the wiki pages of this session, all uncommitted. The version in the manifests is 3.0.0. The operator commits; commits carry the repository's own git identity and no co-author trailer.

**Rules for the work.**

- No compatibility layer. A file that describes a removed design is deleted, not marked. The git history keeps it.
- Nothing version 3 dropped is restored without the test above or the operator's ruling. When in doubt, it stays dropped and is listed in the package report.
- What does move goes in as a check or a scaffold file first, and as a line of prose only for judgment, in the one skill or worker that needs it, within that file's size budget (`python3 adlc/checks/budgets.py`).
- Scripts use the standard library and have tests beside them.
- Every page a person reads follows `references/writing-style.md`; run `adlc/checks/tells_check.py` on what you write.
- Examples stay in the lending-library domain, with the placeholder ids the specification pages use.
- Stop at a package boundary and mark the list above.

## The packages

### H0 The governance fix, 3.0.1

Built: [[Govern skill gaps against the skill it replaced]] says what changed. **Left:** the operator reads the diff and commits; the three `govern` eval cases are run once.

### H1 The three references a skill still loads

**Goal.** No reference that reaches a session sends it to something removed.

**Build.**

1. `references/adlc-upstream.md` (loaded by `close`). Keep the ledger form, the three-way test, the rules and the redaction list. Replace the examples that name the old tester, `/adlc` Step 2 and `hot.md`. Remove the pointers to `routes.md` and `operator-profile.md`. Move the export path from `.raw/exports/upstream/` to `.adlc/local/exports/upstream/`. Add capability page names, run ids and decision ids to the redaction list. The section on sending a report is manual steps: run the redaction check on the entry, send the file. `close` gains two lines for it and for comparing the vault's entries with `upstream-shipped.md` (ruling K1).
2. `adlc/checks/upstream_redact_check.py`: the export path in its usage text; service names read from the profile's `services`, not from a `services/` listing; the ledger rule knows a run id. Tests for each.
3. `references/mcp-setup.md` (loaded by `reader-obsidian`). The opening names the profile's `toolset.reader`. The examples use paths a version 3 vault has. The last section loses "Mode ADLC", the tracker rows and the tracker mapping, and keeps the browser tool with the two workers that use it.
4. `references/writing-style.md` (loaded by `writing-method`, named in this repository's `AGENTS.md`). The first paragraph names `write`, the method worker and the `deliver` and `close` reports. The section "Pages that stay current" is rewritten to version 3: history is on the story and in the archive, a link is the id alone, the history check is `adlc lint --only history`. The glossary paragraph describes the version 3 glossary of H6 (ruling K2), and until that is built says only that a link is the id alone. The examples lose their sprint codes.

**Done when.** A search of the three files for the removed names finds none; the redaction check's tests pass; `adlc lint` is clean on the three.

### H2 The adaptation notes of the two method folders

**Goal.** The notes that say how a method document was adapted describe version 3, so the override in the loading skill is backed by the file it points to.

**Build.**

1. `references/ba/_index.md`: the table of thirteen methods gives what each feeds in version 3, taken from the task table in `skills/ba-method/SKILL.md`. No folder, no id scheme, no export path.
2. `references/ba/ba-prd.md`: the PRD is the first step, written from source pages and accepted tool rulings; its sections and frontmatter are the skill's; the feature list, the requirement register, the changelog row and `wrap-up` go.
3. `references/shift-left/_index.md`: three kinds of page, not four; the file names, the id form and the folder are the skill's; gate 3 writes nothing; the pointers to `technical-planning.md`, `routes.md` and the old worker file go.
4. The other 38 method documents are left behind the override (ruling K3).

**Done when.** The three files contradict no line of the two skills; the reviewers' tables of contradictions are empty on a second pass.

### H3 The helper scripts and their documents

**Goal.** Every script `README.md` offers works on a version 3 vault and says only true things.

**Build.**

1. `bin/setup-graphify.sh`: three messages name the `code-graph` skill.
2. `bin/setup-ub-mode.sh` and `references/engineering-ub-mode.md`: the selector is the service's gate entries in the profile. The script's last message tells the operator to set the three commands as gates and run `adlc profile verify-gates`. The document names `builder`, `reviewer` and the `reverify` step. Two open points are stated in the document, not hidden: the cheap gates run only lint, typecheck and unit, and a profile gate is one fixed command while the mutation tool wants the changed folder.
3. `bin/add-service-worktree.sh` and `references/service-worktrees.md`: the seeding of `service-wikis/` goes, since nothing reads it. The document says what version 3 does: a service's review and verification records are written inside the worktree, on the service branch (ruling K4). The old rule against it is dropped.
4. `bin/setup-team.sh` and `references/team-sync.md` are cut down (ruling K5): the secret scan before a commit and a short `CONTRIBUTING.md` with three true rules stay; the generation of `CODEOWNERS`, whose source block no longer exists, goes.
5. `README.md`: the two sentences that claim more than the code does are corrected (the engineering mode's commands are set by hand; no code loads a skill from `toolset`).

**Done when.** Each script is run once on a vault made by `adlc init` in a scratch folder and its output names nothing removed.

### H4 The unloaded references: delete, after the four things that pass the test

**Goal.** `references/` holds only files something loads, and nothing version 3 dropped on purpose comes back with the clean-up.

**What the review proposed and what the test leaves.** The readers named about twenty rules as "still applies, stated nowhere". Each was put to the test. The table lists them with the outcome.

| Old rule | From | Outcome |
|---|---|---|
| A `.gitattributes` with line endings and a union merge for `wiki/meta/log.md` | `git-setup.md` | **Moves**, as a scaffold file `adlc init` writes, with a test. Version 3 keeps the log and expects two operators; a file holds this, no prose |
| Ignore lines for local settings and system files | `git-setup.md` | **Moves**, into `templates/gitignore`. The reader's own ignore lines do not: the reader does not shape the scaffold |
| Where the operator's corrections are kept, what a line holds, and that one seen twice is proposed as a rule | `operator-profile.md` | **Moves**, as ruling K6. It finishes a version 3 decision: the profile moved under `.adlc/local/`, `close` already notes corrections, and no file holds them |
| What counts as a blocker, a major and a minor; at most three minor findings; no finding for what a linter enforces | `review-policy.md` | **Moves**, as ruling K7: one short block in `agents/reviewer.md`, which then stops naming a policy page nothing defines. Files a review skips (generated, lockfiles, vendored) go into `adlc footprint diff` as a check, not into the prompt |
| The reviewer's packet carries the service's `AGENTS.md`, its review policy and a code navigation line | `technical-planning.md` | Stays dropped. The architecture says a packet carries the task and not the manual, and the per-tool navigation rules were dropped from the definitions by name |
| Do not move a worker to a stronger model to fix quality | `technical-planning.md` | Stays dropped. Advice nothing checks; the model per worker is the operator's setting in the profile |
| When the code graph is refreshed after a story | `technical-planning.md` | Stays dropped. A per-tool rule; staleness is already a check in `lint-vault` |
| With no web tools a research run gives no lead from memory | `routes.md` | Stays dropped. `answer-question` already refuses an unread source and a guess |
| A correction never lowers rigour | `operator-profile.md` | Stays dropped. The operator accepts every proposed rule, so nothing hardens without them |
| A committed page never quotes the operator | `operator-profile.md` | Covered by ruling K6: the words as typed stay in the one file under `.adlc/local/` |
| A tutorial carries the date its steps were last run; an API schema beside the code is linked, not rewritten | `concerns/writing.md` | Stays dropped. The concern folders were removed on purpose and a guide is free format |
| A page never copies a token value from the design system | `concerns/design.md` | Stays dropped. The brief already names tokens by name |
| Who marks a spike story done, and whether a run starts for it | `routes.md` | Not an old rule to restore: the specification already lists "a spike has no workflow" as not built. It is gap A14 in H6 |

**Build.**

1. The four things that move.
2. Delete, in one commit: `routes.md`, `technical-planning.md`, `ba-suite-pipeline.md`, `review-policy.md`, `operator-profile.md`, `research-program.md`, `git-flow.md`, `git-setup.md` and the five files under `concerns/`.
3. Two stale phrases: `skills/worker-rules/SKILL.md` names the hot cache; `adlc/checks/commercial_check.py` describes a field no template has.

**Done when.** Every file under `references/` is named by a skill, a worker, a script, `README.md` or `AGENTS.md`; no relative link in the folder is dead; the budget script passes; the package report lists every rule that stayed dropped.

### H5 Leftovers in the repository

**Build.**

1. `evals/_fixtures/adlc-vault/`: a version 1 vault no case or test copies. Delete.
2. The Cursor and Copilot manifests and hook files are updated, not removed (ruling K8). Their session-start hook stops printing a hot cache and calls `adlc hook session-start`, which prints the open run, the readiness and what is due; their stop hook calls `adlc hook stop`. The manifests' descriptions state version 3. The specification's position holds: those hosts get the checks through the command, without the menu split.
3. The four specification pages: lines that still list as open what has since been decided or built (the operator profile's place, the records' place in a service) are brought up to date or moved to H6.
4. Local branches `release/1.3.1`, `release/1.3.2` and `v3`, all contained in `main`: the operator deletes them.
5. `adlc/checks/relink.py` stays: the specification keeps it on purpose for page renames.

### H6 The gaps in version 3 itself

These are not version 1 rules to restore. Each is a place where version 3 says something happens and nothing makes it happen, or where its own specification lists a point as open. The fix for each is in the version 3 form: a step, a gate or a command, not a paragraph.

The table lists each gap, the evidence and what is to be built. The operator took the defaults on 2026-12-19, with two rulings of their own (A5 and A12).

| # | Gap | Evidence | To build |
|---|---|---|---|
| A1 | A failed verification does not go back to the builder | A failed step stops the run and `resume` repeats that step, so the verifier runs again on the same code. The delivery workflow has no gate on the verifier's verdict | A gate that reads the verifier's recorded verdict and returns to `build`, with the review gate's three-round limit. A defect that is not this story's is a bug story the dispatcher files, as the specification already says |
| A2 | A design review that asks for changes does not go back to the builder | No gate after `design-review` | A gate on its recorded verdict, back to `build` |
| A3 | The four architecture gates are never put to a person | The discovery workflow has no gate after its architecture step, and the epic page that holds the verdicts is written later | One operator gate after the architecture step; the verdicts are recorded in the run and written to the epic page when the backlog step creates it |
| A4 | Open questions are collected and never worked through before the backlog | No step in `discover` | A step before the backlog gate that puts each open question to the operator; the gate's check refuses while one blocks a story |
| A5 | Nothing closes an epic | The delivery workflow's last step marks the story done. No command sets an epic done or moves it to `changes/archive/`, which the layout says a closed epic does | **Ruled:** an epic is closed when all its stories are closed, and the command does it, so no epic stays in progress with no work left. When a story is marked done and it was the epic's last open one, `adlc` sets the epic done and moves its folder to the archive, in the product wiki and in each service's code wiki. A new story for an archived epic is refused with the reason. Verifying an epic as a whole is not part of this |
| A6 | The `deployer` worker is never dispatched | Named by no skill and no workflow | A line in `deliver`: dispatched only on the operator's word after the commit, with what the authorisation holds |
| A7 | How a story is committed is half stated | `deliver` says one commit per service; a service's records sit in its repository; nobody is named for the vault's own pages or for cutting the branch. The layout specification lists the point as open | The service's records ride in the service's commit; the dispatcher commits the vault's pages in a second commit with the story id; the branch is named by the story id and cut at the `open` step |
| A8 | A defect found outside a run has no route | Only `contract` files a bug story | One line in `templates/AGENTS.md`: it becomes a bug story with an id from `adlc index next`, then `deliver` |
| A9 | The profile's `toolset` is written and never read | The specification says so itself | The session-start hook names the skills to load for the tools the profile names |
| A10 | The operator's corrections have no home | `close` notes them "for the operator profile"; no file holds it | Ruling K6, built in H4 |
| A11 | Nothing sends an upstream report or checks the shipped list | `close` only records | Ruling K1, built in H1 |
| A12 | There is no glossary: no one place to read a project's terms and definitions | The script and the page were removed; the index resolves ids only. Terms exist only as loose lines on the domain pages | **Ruled:** the glossary comes back, in the version 3 form. See below |
| A13 | A stored fact never reaches a worker | The hook prints a count of facts due; no packet carries a fact | The dispatcher adds the facts whose subject matches the service to a worker's packet |
| A14 | A spike has no workflow | Listed as not built in the plugin specification | A short `spike` path: who starts it, the method worker with `spike-method`, who marks it done |

**The glossary (A12).** The operator ruled that the function returns: it gave a project its taxonomy, and a reader needs one place to read the project's definitions. In version 1 it was one page, `wiki/glossary.md`: project terms written by hand at the top, then an entry for every id generated from the registers (requirements, stories, stakeholders, open questions and the rest), and a command that linked the first mention of each id to its entry. The version 3 form keeps what it gave a reader and follows the rulings that a register is generated from sections and that metadata comes from `.adlc/` data:

- **The taxonomy.** What kinds of thing the project has and how they nest: the id families (`FR`, `NFR`, `SR`, `BR`, `US`, `EPIC`, `DEC`) with one line on what each is, and the tree of domains, their capabilities and each capability's requirements by id and title.
- **A definition for every id.** One line per id: its title, its kind, its status and where it lives. The index already holds this; the glossary prints it in one place.
- **Project terms, written once where they belong.** A domain page has a `## Terms` section, one term per line with its definition, in a fixed form the BA method writes. `adlc index build` reads them into a `terms` register. A term defined on two pages with different text is a problem the build reports.
- **One command.** `adlc index glossary` prints the three parts; `adlc index glossary <term or id>` prints one definition and where it lives. `ask` and `assist` use it before reading pages.
- **The reader shows it** from the same index file; the reader contract gains the register.
- **A second language** is a `Terms in translation` table on the same domain page, read into the same register, which gives `write` the place its translation rule points to.
- **Not brought back:** the command that rewrote links in pages. A link is the id alone and resolves through the index, so there is nothing to rewrite.

No committed glossary page (ruling K11). Version 3 commits nothing that is generated, which is why the boards and the index pages went. `adlc index glossary --out <file>` writes one under `.adlc/local/` on request, and the reader renders it live.

Open for the build: whether `adlc lint` flags a capitalised term a capability page uses and no domain page defines. Proposed: a `review` finding, never a failure.

**Build.** One proposal page per group before any code (delivery: A1, A2, A6, A7, A14; discovery: A3, A4; knowledge: A5, A12, A13; the rest are single lines), then the workflow files, the command and tests. A workflow change raises that workflow's version.

### H7 The release check and the as-built pages

**Build.**

1. A check in `adlc/checks/`, run in the release steps, that fails on a dead relative link under `references/` and on a reference nothing names, with a short allow list.
2. [[Shared references]], [[Scripts]], [[Skills and routing]] and [[Release and upstream flow]] brought to the state after each package, with a changelog row.
3. `README.md` and the manifests at the version of each release.

## Order and releases

One version. The operator ruled on 2026-12-19 that the clean-up ships as 3.0.0 with no bump, because the plugin was not installed anywhere yet. Every package is built. The operator asked for H6 to be built straight after the clean-up, so its design is in the table under H6 and in the four specification pages, with no separate proposal pages. The two workflows keep version 1.0.0 for the same reason the plugin keeps 3.0.0.

## What the build changed

- **Three things moved, not four.** The ignore lines for local settings were not added. `templates/gitignore` is read by nothing: `adlc init` writes its one ignore line itself. Adding lines to an unused template would have changed nothing, and the host already keeps its local settings file out of git.
- **No files are left out of a review.** The plan put generated files, lockfiles and vendored code out of `adlc footprint diff`. A lockfile is where a new dependency shows, so hiding it from the reviewer is not clearly right. It stays dropped until the operator asks for it.
- **The corrections file** is `.adlc/local/reflection/corrections.md`. The scaffold already made that folder and let a session write to it; nothing wrote there until now.
- **The other hosts' hooks** go through a new option, `adlc hook <event> --host cursor|copilot`, so the shape each host reads is in one tested place. How each host names its plugin folder was not confirmed: the hook file tries a variable, then the shell path, then prints an empty object.
- **`references_check.py`** treats a folder named with a trailing slash as loading the files directly in it, and a reference named by a loaded reference as loaded. That is how the 39 method files under `ba/` count as loaded.
- **Not run:** `setup-ub-mode.sh` and `setup-graphify.sh`, which install from the network. Their messages and documents were changed; the scripts' logic was not.

## What the build of H6 changed

The table lists each gap and how it was closed. "Check" means a gate, a command or a hook holds it; "text" means a line in a skill, which nothing enforces.

| # | Closed by | Held by |
|---|---|---|
| A1 | `verify-gate` in the delivery workflow: a `fail` returns to `build`, three rounds. `deliver` says a defect that is not the story's becomes a bug story | Check, and text for the bug story |
| A2 | `design-gate`: `changes-requested` returns to `build`, three rounds | Check |
| A3 | `architecture-gate` in discovery, the operator's. A rejection runs the architecture step again for every service. The verdict stays in the run's record: an epic page does not exist yet, and the ruling is about a service, so nothing is copied to an epic | Check |
| A4 | `questions-answered` in discovery: `adlc lint --only questions` fails while a story has a line that starts with `Blocking:` under `## Open`. The BA method writes that form | Check |
| A5 | `adlc index status <story> done` closes the epic with its last story and moves it to the archive in every wiki; it refuses over an existing archive folder | Check |
| A6 | A paragraph in `deliver`: the `deployer` is dispatched only on the operator's word, with the authorisation in the packet | Text |
| A7 | `deliver`: a branch named by the story id in each service, the service's records in the service's commit, the vault committed last with the same id | Text |
| A8 | Rule 11 of the vault's `AGENTS.md` template | Text |
| A9 | The session-start hook prints which skills to load and which tools to use first, from the profile's `toolset` | Check that it is said; loading is still the session's act |
| A12 | `## Terms` on a domain page, read into the index; `adlc index glossary` with a lookup by term or id and `--out` | Check for a term defined twice or a malformed line |
| A13 | A packet line in `deliver`: the facts stored about the service | Text |
| A14 | `deliver`: a spike gets no run, goes to the method worker, and is marked done by the dispatcher after the operator read the findings | Text |

Also found and fixed on the way: a gate that returned to a fan-out step left the fan-out's lanes marked complete, so nothing ran again. The engine now reopens them.

Left out: a lint finding for a capitalised word a capability page uses and no domain page defines. It would need a list of ordinary capitalised words to be useful, and nobody has asked for it.

## Rulings

The operator ruled on 2026-12-19 (decided_by: the operator; evidence: the session). K2, K8, K10 and K12 are their own; the rest are the proposed defaults, accepted.

| # | Decision | Ruling |
|---|---|---|
| K1 | How a vault sends an upstream report | By hand: `close` gains a line to run the redaction check on an entry before it leaves and a line to compare the vault's entries with `upstream-shipped.md`. No new command |
| K2 | The glossary | **Brought back.** It gave a project its taxonomy and one place to read its definitions. Built in the version 3 form described under H6 |
| K3 | The 38 method documents behind the override | Left as they are |
| K4 | A service in a worktree: where its records go | On the service branch, inside the worktree, as version 3 writes them |
| K5 | `setup-team.sh` and `team-sync.md` | Kept and cut down: the secret scan, the pull-first rule, one run per epic. No `CODEOWNERS` |
| K6 | The operator's corrections | A file under `.adlc/local/`, one line per correction with the date, the event and a session pointer. A correction seen twice is proposed as an `AGENTS.md` line at `close` |
| K7 | A per-service review policy | No policy page. The defaults move into the reviewer; a service's stricter bar for named paths is a line in that service's `AGENTS.md` |
| K8 | The Cursor and Copilot manifests and hooks | **Updated, not removed.** The operator's view: the change did not affect them much |
| K9 | Do the three group C files ship with 3.0.1 | Yes |
| K10 | The gaps in version 3 | The defaults, with one ruling: **an epic is closed when all its stories are closed, and `adlc` does it**, so no epic stays in progress with nothing left to do |
| K11 | Is the glossary also a committed page | No. `adlc index glossary --out <file>` writes one under `.adlc/local/` on request, and the reader shows it live |
| K12 | The version | **3.0.0, no bump.** The plugin was not installed yet, so the clean-up is part of the first release |

**A correction to this plan, same day.** The first draft spoke of bringing what version 1 left behind "into line" and listed about twenty old rules to move into skills. The operator objected: the clean-up was intentional, and anything dropped must be shown to be valid before it returns. The test at the top and the table under H4 are the answer; four rules move, the rest stay dropped.

## Not verified

- The reviewers' verdicts were spot-checked in four places, not all. A "covered" verdict rests on one reader having opened the line.
- The 38 method documents, the advisor document and the BA orientation document were not read.
- None of the helper scripts was run. Whether the mutation tool can be a profile gate at all is open.
- Whether a session follows a method skill's override, or a path from the method document, has not been seen in a run.
- No worker has been dispatched in a version 3 run. The new gates, the closing of an epic and the glossary are held by unit tests that walk the workflows with the test standing in for the skills and workers; no session has run them, and they have no eval case.
- The test was applied by this session from the architecture page and the specification's table of what was left out. A rule marked "stays dropped" was not put to the operator one by one.
- The glossary's form is a proposal from the ruling, checked against the header of the version 1 script. Its handling of stakeholder and open-question registers has no counterpart yet: version 3 has no such registers.
