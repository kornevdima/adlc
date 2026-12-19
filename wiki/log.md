---
type: meta
title: "Operation Log"
updated: 2026-12-19
tags:
  - meta
  - log
status: evergreen
related:
  - "[[index]]"
  - "[[hot]]"
  - "[[overview]]"
  - "[[sources/_index]]"
---

# Operation Log

Navigation: [[index]] | [[hot]] | [[overview]]

Append-only. New entries go at the TOP. Never edit past entries.

Entry format: `## [YYYY-MM-DD] operation | Title`

## [2026-12-19] eval | The thirteen cases, and the skill usage report
- **Trigger:** the operator asked for the skill usage report on the built skills, then for the `govern` description to be shortened and the evals run.
- **Usage report** (`claude --plugin-dir . -p "/skill-doctor"`): all 28 skills load; each listing costs 50 to 120 tokens a turn, about 2,250 in all, the 16 technical skills included. It measures cost and use, not quality. `claude plugin validate` passes; its warnings are a missing icon and system files that are not committed.
- **Evals:** 13 cases, one run each, 3.23 US dollars. Twelve scored 1.00. `govern/two-purposes-one-tool` scored 0.60: the session named the rule that forbids the use and asked the operator which ruling to draft, and two graders demanded a written record. The graders were corrected and the case scored 1.00 on a second run.
- **Changed:** the `govern` description is back to the length of the others.
- **Not done:** one run per case is noisy; the gates, the closing of an epic and the glossary built today still have no eval case.

## [2026-12-19] build | The gaps in version 3, before its first install
- **Trigger:** the operator had the clean-up committed and asked for the gaps to be built next.
- **Delivery workflow:** a gate on the verifier's verdict and one on the design review's, each back to the build for at most three rounds. `deliver` states the story's branch, what goes in which commit, when the deploy worker is dispatched, what a spike's path is, and that a packet carries the facts stored about the service.
- **Discovery workflow:** the operator's gate after the architecture step, and a check that no story carries a blocking question before the backlog is accepted (`adlc lint --only questions`).
- **The command:** marking the last open story of an epic done closes the epic and moves it to the archive in every wiki. `adlc index glossary` prints the id families, the domains with their capabilities and terms, and every id; terms are read from a `## Terms` section on each domain page. The session-start hook names the skills for the tools the profile names.
- **Fixed on the way:** a gate that returned to a fan-out step did not reopen its lanes.
- **Checked:** the package tests, with new ones for each gate, the epic closing, the terms, the glossary, the question check and the hook line; the budget and references checks.
- **Not done:** no session has run any of it and it has no eval case; six of the twelve are a line of text in a skill, not a check, and the plan page says which; the workflows keep version 1.0.0 as the plugin keeps 3.0.0.

## [2026-12-19] build | The clean-up before the first install of 3.0.0
- **Trigger:** the operator accepted the last decision and asked for the clean-up before the release, at the same version: the plugin was not installed anywhere yet.
- **Version:** back to 3.0.0 in the three manifests and the package. The governance fix logged below as 3.0.1 is part of 3.0.0.
- **References:** 13 files that nothing loaded are deleted. `adlc-upstream.md`, `writing-style.md`, `mcp-setup.md`, the two method index files and the PRD method are rewritten for version 3. The folder holds 55 files, each named by something that loads it.
- **Scripts:** the worktree script no longer seeds a wiki folder nothing reads; the team script writes a short `CONTRIBUTING.md` and the secret scan, and no `CODEOWNERS`; the engineering mode's document says how its tools become gates in the profile; three messages of the graph installer name the current skill. `README.md` no longer claims what no code does.
- **Moved, after the test:** `adlc init` writes two git attribute lines; `close` keeps the operator's corrections in one local file and offers a repeated one as a rule; the reviewer states its severities and a cap of three minor findings, and no longer expects a policy page.
- **Also:** `close` checks the upstream ledger against the shipped list; the redaction check reads service names from the profile; the Cursor and Copilot hook files call `adlc hook` with a new `--host` option; `adlc/checks/references_check.py` fails on a reference nothing loads or a dead link, with tests.
- **Checked:** 202 package tests; the budget script, 39 files; the references check, 55 files; the worktree and team scripts run on a vault made by `adlc init` in a scratch folder.
- **Not done:** the fourteen gaps in version 3 itself (package H6 of [[Housekeeping plan after the version 3 release]]); the two scripts that install from the network were not run; the other hosts' hooks were not run on their hosts; the three `govern` eval cases were not run; nothing is committed.

## [2026-12-19] ruling | The housekeeping plan, and what stays dropped
- **Trigger:** the operator read the plan and ruled on three points, accepted the other defaults, and objected to its framing: version 3 was cleaned on purpose, so anything dropped must be shown valid before it returns.
- **Ruled:** the glossary comes back (it gave a project its taxonomy and one place to read its definitions); the Cursor and Copilot hooks are updated, not removed; an epic is closed when all its stories are closed, by the command.
- **Changed on the page:** a three-part test for an old rule (version 3 keeps its subject; it is not on a list of things dropped; a check or a scaffold file can hold it, or it finishes a version 3 decision). Of about twenty rules the review wanted moved, four pass. The gaps are restated as gaps in version 3 itself, with the glossary and the closing of an epic designed in the version 3 form, and a spike's missing workflow added as the fourteenth.
- **Open:** whether the glossary is also written as a page (K11).

## [2026-12-19] plan | Housekeeping after the version 3 release
- **Trigger:** the operator asked for a plan to fix the old references, aligned with the version 3 architecture, with a review of what is already covered.
- **Reviewed:** three readers compared 22 references, four helper scripts and three adaptation notes with the version 3 surface, rule by rule. In the 13 files nothing loads: 187 rules, 77 covered, 60 obsolete, 33 covered in part, 17 stated nowhere.
- **Filed:** [[Housekeeping plan after the version 3 release]]: eight packages across three releases (3.0.1 text fixes, 3.0.2 clean-up, 3.1.0 design gaps), about twenty short rules to move before 13 files are deleted, thirteen design gaps with a default each, ten decisions.
- **Checked by hand:** four of the readers' claims (no gate on the verifier's or the design review's verdict, the deployer named by nothing, the toolset field read by nothing, a stale phrase in the worker rules).
- **Not done:** nothing in `references/`, `bin/` or the workflows was changed; the readers' other verdicts are taken as reported.

## [2026-12-19] build | 3.0.1, the govern skill and its register
- **Trigger:** the operator took the five defaults on [[Govern skill gaps against the skill it replaced]].
- **Built, on branch `fix/govern-3.0.1`:** a governance ruling is a decision record with `scope: governance`, `tool`, `use_case` and `expires`; `adlc index register approvals` lists them with `soon` and `expired` marks, `--tool` for one vendor; the warning window is the profile's `governance.warn_days`, 60 when absent; the session-start hook names a ruling past its date; `govern` has steps for a vendor event, for a tool in use with no ruling and for a status question; `references/governance.md` is rewritten as five forms that each fill a section of the record; the PRD step of discovery reads accepted rulings; three eval cases and the fixture layer `v3-governance`; the version is 3.0.1 in the three manifests and the package.
- **Left out, by the defaults:** readiness does not refuse an epic over a tool with no ruling; the asset register and the unused-subscription check are gone from the skill.
- **Checked:** 200 package tests, four of them new for the register and one extended for the hook line; the budget script; the writing check and the redaction check on the files written; the register, lint and the hook run by hand on a scaffolded eval workspace.
- **Not done:** the three eval cases were not run against a model; `govern` was not run in a session; nothing is committed.

## [2026-12-19] review | The references against the version 3 layout
- **Trigger:** the operator asked whether the references point to old wiki structures, after accepting the defaults on the governance page.
- **Filed:** [[References that still describe the version 1 layout]]: 68 files in five groups (7 current, 41 behind a skill's override, 4 loaded with no override, 3 loaded by a helper script, 13 loaded by nothing), 18 dead links of 39, five decisions with a default each.
- **Checked:** every mention of a reference path in the live plugin files; a search of each reference for the old folders, skills, workers and scripts; every relative link resolved.
- **Not done:** nothing changed in `references/` or `bin/`; groups B and E were not read line by line.

## [2026-12-19] review | The govern skill against the skill it replaced
- **Trigger:** the operator asked how the old product-management work is done in version 3, then for the gaps to be checked.
- **Filed:** [[Govern skill gaps against the skill it replaced]]: eight findings, a proposal that keeps a ruling as a decision record with four more frontmatter fields and one register, five decisions with a default each.
- **Checked:** the skill, its reference, the decision template, the index, the readiness check, the four workflows and the profile schema were read; the three commands the skill names were run on a scratch copy of the fixture.
- **Not done:** nothing built; `govern` was not run in a session; the page is uncommitted.

## [2026-12-19] release | 3.0.0 on main
- **Trigger:** the operator, "i think we can make a release now".
- **Done:** `main` moved to the head of `v3` (the 1.3.1 to 1.3.3 commits and the ten version 3 commits) and pushed. The install line in `README.md` names the repository address; the marketplace description states version 3 (twelve skills, eight workers) where it still said 20 skills and 16 subagents.
- **Checked:** 196 tests for the package; the budget script, 39 files and no finding, after seven leftover folders of removed skills (bytecode caches and old eval results, none tracked) were deleted from the working copy; every commit carries this repository's own identity and no co-author trailer.
- **Not done:** the evals were not run again, the ten cases stand on one run each from the build session; no tag and no GitHub release were made; `govern` has gaps against the skill it replaced (no expiry, no standing list of approvals, `references/governance.md` still in the old form) and no eval case.

## [2026-12-19] build | version 3, work package 9
- **Before it:** WP8 committed on `v3` as the ninth commit, on the operator's word.
- **Built:** ten eval cases for the operator skills on the version 3 fixture, with the suites and fixtures of the removed skills taken out; the nine pages under `wiki/architecture/` rewritten to the plugin as built, with their index and a changelog row; `README.md` and the plugin's `AGENTS.md` for version 3; the manifests and the package at 3.0.0; six rows in `references/upstream-shipped.md`, each saying whether a check or only text holds it; `references/moving-to-v3.md`; moved paths corrected inside 24 reference files.
- **Evals run, on the operator's word:** five runs, about 10 US dollars in all. The first showed a defect: `adlc` was not on the shell path in a session, so every skill's first call failed and the session searched for the binary. The session-start hook now adds the plugin's `bin/` to the path and prints the full path. After that fix and corrections to the graders, all ten cases scored 1.00 in one run each.
- **Seen in a trace:** a session took a delivery run to the operator's contract gate through `adlc run next`, `exec` and `record`, with no order of steps in any prompt.
- **Checked:** 196 tests for the package; the budget script; the writing check on every changed page.
- **Not done:** WP9 is uncommitted; the operator has not read the diff; no worker was dispatched in a run; the references' prose and the graph scripts still describe version 1.
- **Next:** the operator's review and the first run on a real story.

## [2026-12-19] build | version 3, work package 8
- **Before it:** WP7 committed on `v3` as the eighth commit, on the operator's word.
- **Built:** `references/reader-contract.md` in the plugin (the files a reader may read, the paths, what each view reads and the command that prints the same, how the files are versioned, what is not promised); a story's records in each service's code wiki in the index (`service_records`); `adlc index change <epic>`; `adlc ready --epic <id> --last`.
- **Filed:** [[Reader work for ADLC v3]], nine stories for the reader's own backlog.
- **Checked:** 192 tests for the package. The new ones answer each of the reader's questions from the command and compare the answer with the file the contract names, and hold that every schema and command the contract names exists.
- **Not done:** WP8 is uncommitted; nothing was changed in the reader's repository, as the plan says; the reader's code was not read.
- **Next session:** WP9, and before the release the plugin's first run in a live session.

## [2026-12-19] build | version 3, work package 7
- **Before it:** WP6 committed on `v3` as the seventh commit, on the operator's word.
- **Built:** `adlc sources status|record|rebuild|vault|drop` with the manifest under `.adlc/local/` and its schema; `adlc index capabilities` with three checks; the discovery workflow with an `old_vault` input and eight check gates (sources recorded, no capability page before the approval, the pages match the approved list, the older vault's requirement ids are kept, the backlog fits, the index is clean, links resolve, no commercial terms); the `discover` skill follows it.
- **Checked:** 186 tests for the package. A test walks discovery to its end on a new vault with a 1.3-layout fixture as the older vault: the list is approved, the three requirements keep their ids, the index has no problem. Other tests show each gate stopping the run: a page written early, a page not on the list, a lost id until a person drops it, a source left unrecorded.
- **Not done:** WP7 is uncommitted; the first real vault, which the plan leaves to the operator; no live session.
- **Next session:** WP8, the reader contract, then WP9.

## [2026-12-19] build | version 3, work package 6
- **Before it:** WP5 committed on `v3` as the sixth commit, on the operator's word.
- **Built:** twelve operator skills (`init`, `discover`, `deliver`, `assist`, `ask`, `write`, `research`, `close`, `export`, `govern`, `check`, `help`) and sixteen technical skills, five of them forked; `references/` at the plugin root (the method documents moved out of the old wiki skill); `templates/AGENTS.md` for a vault; `adlc/checks/` with the check scripts and `budgets.py`; `references/permissions.md` rewritten. The 20 skills and 17 worker files of 1.3 are removed, with six scripts that version 3 replaces. `hooks/hooks.json` holds only the five `adlc` hooks.
- **Also built, from gaps found on the way:** a fourth kind of requirement change, `IMPLEMENTED`, for a story that builds a requirement as written; the profile's `design` and `toolset` fields; `exports/`, `spikes/` and `reflection/` under `.adlc/local/` open to writes.
- **How:** ten technical skills were distilled from the 1.3 files by four subagents working at once, each with a written brief; the operator skills, four technical skills and the rest by the main session.
- **Checked:** 175 tests for the package; the budget script, 39 files and no finding; the writing check clean on every prompt. Tests hold that nothing a prompt names is missing or was removed.
- **Not done:** WP6 is uncommitted; no session has loaded a skill; 26 files under `references/` still describe 1.3; the graph scripts still write 1.3 files; the eval suites, `README.md` and the plugin's `AGENTS.md` are for 1.3. The list is in [[ADLC v3 spec - plugin structure, skills, workers and hooks]].
- **Next session:** WP7, discovery, ingest and bringing an old vault over.

## [2026-12-19] build | version 3, work package 5
- **Before it:** WP4 committed on `v3` as the fifth commit, on the operator's word.
- **Built:** eight worker definitions in `agents/` (`builder`, `tester`, `reviewer`, `verifier`, `deployer`, `census`, `design-reviewer`, `method-worker`), each under 4 KB against a budget of 6 KB; the shared rules as the skill `worker-rules`, hidden from the menu and preloaded by each definition.
- **Checked:** 165 tests for the package. The new ones hold each definition to its budget, to an opening that says why it is separate, to report lines that match the hand-back check, to naming only `adlc` commands that exist, and to not repeating a shared rule.
- **Changed in the specification:** [[ADLC v3 spec - plugin structure, skills, workers and hooks]] (the shared rules are a preloaded skill, not a reference file; a table of what the new definitions leave out and where it went).
- **Not done:** WP5 is uncommitted; no definition has been dispatched; the 17 definitions of 1.3 are still in `agents/` beside the new ones, for the 1.3 skills that dispatch them.
- **Next session:** WP6, the skills and the prompts.

## [2026-12-19] build | version 3, work package 4
- **Before it:** WP3 committed on `v3` as the fourth commit, on the operator's word.
- **Host facts, confirmed with a throwaway hook in this session:** a tool hook's event names the subagent that makes the call (`agent_id`, `agent_type`), and not in the main session; a subagent's report goes through the `SubagentHandback` tool, and refusing that call sends the reason back and the subagent hands back a corrected report; the `SubagentStop` event carried no report and refusing it did not keep the subagent working. The documentation had described the stop as the control point.
- **Built:** `adlc/hooks.py` behind `adlc hook <event>` and five entries in `hooks/hooks.json`; `adlc/handback.py` behind `adlc handback check`; `access.<environment>.operator_commands` in the profile schema; the stop file.
- **Checked:** 157 tests for the package, among them every payload case of the old env guard run against the new hook.
- **Changed in the specifications:** [[ADLC v3 spec - plugin structure, skills, workers and hooks]] (the hooks as built, the report lines per worker, what was confirmed and what was not).
- **Not done:** WP4 is uncommitted; no plugin worker has been refused by the shipped hook in a live session; no eval. The probe left an empty `.claude/settings.local.json` in this repository, which git ignores.
- **Next session:** WP5, the workers.

## [2026-12-19] build | version 3, work package 3
- **Before it:** the two unpushed commits re-authored with the address this repository's history uses, on the operator's word; WP2 committed as the third.
- **Built:** four workflow files in `workflows/`; `adlc/expr.py` (conditions and templates); `adlc/run.py` with `adlc run start|next|record|exec|gate|status|resume|abort|list|workflow`; a project's edits in `.adlc/workflows/<id>.json` with their own schema; `adlc footprint` (the profile's folder and globs in front of `build_snapshot.py`); `adlc index status`; `adlc lint --only commercial`; `adlc profile verify-gates` takes several gates and `--skip-missing`.
- **Checked:** 124 tests for the package. On copies of the fixture: a delivery run walked to the end with the real script steps and check gates; a service with no end-to-end layer skips `test` with the condition recorded; a rejected review returns to `build` and the run stops after three rounds; a run left at a gate resumes at that gate; `adlc run status` works with the profile broken and the wiki moved away; every `adlc` command a shipped workflow names parses.
- **Changed in the specifications:** [[ADLC v3 spec - workflows]] (gates decided by a command or by a recorded value; `operator_if`; lanes in a fan-out; `produces` paths; readiness computed at the start; the format of a project's edits).
- **Not done:** WP3 is uncommitted; no live session has driven a run; the mutation at re-verify has no check.
- **Next session:** WP4, the hooks. It starts with a throwaway hook for the two unconfirmed host facts.

## [2026-12-19] build | version 3, work package 2
- **Before it:** WP0 and WP1 committed on `v3` as two commits, on the operator's word; not pushed.
- **Built:** `adlc/pages.py` (frontmatter, requirement sections, deltas, the base hash); `adlc index build|resolve|register|board|next`; `adlc delta check|merge`; `adlc lint` (writing, history, links by id); seven page templates in `templates/pages/`; the fixture vault `evals/_fixtures/v3-library/`; `adlc ready` writes its line into the epic page's Gates section.
- **Checked:** 89 tests for the package. On a copy of the fixture: a story that adds, modifies and removes a requirement merges and the page shows only the current text; a second story written against the old text stops with the reason and writes nothing; the board follows the stories' statuses; `adlc lint` is clean.
- **Changed in the specifications:** [[ADLC v3 spec - wiki layout, capability pages and deltas]] (an added requirement carries its title in the delta heading; what the base hash covers; `since` is the last epic to write the text; `merged` on the story; a proposed requirement resolves to its story; the lint's three checks and what each leaves out).
- **Not done:** WP2 is uncommitted; no eval; the redaction check is not in `adlc lint`; the test register is empty.
- **Next session:** WP3, workflows as data and the run engine.

## [2026-12-19] build | version 3, work packages 0 and 1
- **Trigger:** the operator asked to check the wiki on branch `v3` and start version 3.
- **WP0, as 1.3.3:** one rule on editing app code in `feature-reviewer`, `feature-verifier`, `devops` and `scope-analyst` (vault-a/UP-028); `build_snapshot.py` with test-support folders, notes for identical rewrites of files that are not app source, `--builder-paths`, `--source-globs` and a `diff` command, and its first test file (vault-a/UP-029); `tells_check.py` skips a wikilink's target and a top heading equal to the frontmatter title (vault-g/UP-001, vault-g/UP-002); four rows in `upstream-shipped.md`; the four manifests at 1.3.3.
- **WP1:** the `adlc` package at the plugin root with `bin/adlc`; `schemas/` with six schemas and a validator in the package; `adlc init`, `profile show|set|validate|verify-gates`, `ready`, `facts add|list|check|confirm|expire`, `work path|clean|size|copy`; `templates/gitignore`. Defaults used: D1, D5, D7.
- **Checked:** 53 tests for the package, 13 for the footprint script, 17 for the writing checker; the other nine script test files still exit 0. `adlc init`, `profile validate` and `ready` run by hand in one empty folder.
- **Changed in the specification:** [[ADLC v3 spec - the adlc folder, schemas and command]] states `set_by` as one map, the rules for a gate's `verified` date, the gaps that block and the ones that do not, and each subcommand as built.
- **Not done:** nothing committed; no eval; the readiness line is printed and not yet written on an epic page (WP2); `adlc footprint` still lives in `build_snapshot.py`.
- **Next session:** WP2, the wiki layout.

## [2026-12-19] plan | version 3 implementation plan and specifications
- **Trigger:** the operator accepted the architecture and asked for a full implementation plan with every page the next session needs, since the wiki held less than the design session knew.
- **Filed:** [[ADLC v3 implementation plan]] (ten work packages, fourteen decisions with a proposed default, the state of the repository); four specification pages (the plugin's folder with its schemas and command; the wiki layout with capability pages and deltas; workflows; the plugin's structure with skills, workers and hooks); [[Upstream ledgers reviewed on 2026-12-19]] (the review's detail, until now only in the local raw folder).
- **Next session:** read the plan's "Start here"; WP0 (four defects on the current version) and WP1 (the command, the schemas, the folder).
- **Not done:** nothing built; nothing committed. This session's changes are uncommitted on `release/1.3.2`.

## [2026-12-19] ruling | what of the plugin's folder is committed
- **Ruled by the operator:** only the `.adlc/` settings that affect the plugin for the team are committed; an operator's own work is not. Recorded as ruling 11.
- **Changed:** part 3 of [[Proposed architecture for project scaffolding and rule enforcement]]: the profile and the project's workflow edits are committed; runs, readiness verdicts, facts, the index, the manifest, exports, spike logs, reflection files and the workspace sit under `local/`, ignored. Decisions the team needs (a gate's verdict, a readiness verdict) are written on the epic's page.
- **Left open by it:** where the operator profile lives, and the ingest manifest for a second operator.

## [2026-12-19] research | the host's documentation and a workflow format, read on GitHub
- **Trigger:** the operator: when a website cannot be read, look for the material on GitHub.
- **Read:** a mirror of the Claude Code documentation on GitHub (the hooks, skills and subagents pages the helper agent could not fetch in full); the spec toolkit's workflow authoring page, schema, execution model, state locations and gate steps.
- **Found:** a hook on a subagent's stop can refuse the stop with a reason, and a hook can enforce criteria when a task is marked complete; a skill can run in a forked subagent context; a skill marked not user-invocable is the documented form for background knowledge. The workflow format has typed inputs, step types with control flow, gates with a rejection rule, checkpointed resumable runs and a folder per run.
- **Changed:** [[claude-code-plugin-components-and-skill-visibility]] and [[spec-kit-workflows-overview]] extended; the architecture page's parts 3, 4, 5 and 6 updated.

## [2026-12-19] ruling | a plugin-owned folder, workflows as data, workers and skills reorganised
- **Ruled by the operator:** the plugin owns a `.adlc/` folder with JSON for the profile, the workflows and the rest, and `.raw/` holds inputs only; a few workflows with branches; the BA pass drafts the capability list and the operator approves it; workers and skills are reorganised, with technical skills kept out of the operator's menu; pages stay Markdown for content and metadata comes from `.adlc/` data, rendered by the reader. Recorded as rulings 6 to 10.
- **Checked for it:** how the spec tool merges two changes on one requirement (a merge conflict resolved in favour of what is built); the 17 workers sorted by the reason each exists (seven roles with a constraint or an independent review, six method personas, six context or batch workers; about nine definitions after); the plugin's 20 skills; what two vaults' raw folders hold beside inputs (exports, spike logs, reflection files, the manifest); the host's documented fields for skill visibility, preloaded skills, hooks and plugin paths.
- **Filed:** [[spec-kit-workflows-overview]], [[claude-code-plugin-components-and-skill-visibility]]; [[openspec-concepts]] gained the merge rule; the architecture page now has nine parts.
- **Not done:** nothing built; no schema written; no plan.

## [2026-12-19] ruling | version 3 is designed clean
- **Ruled by the operator:** this work is version 3 of the plugin. Existing vaults and the reader do not constrain it; they are brought over by re-running ingestion. The architecture is agreed first and planned after.
- **Changed:** [[Proposed architecture for project scaffolding and rule enforcement]] rewritten as the target architecture: five rulings, eight principles, seven parts (qualification, the knowledge model, the pipeline, enforcement, prompts, the workspace, what is asked of a reader), ten open architecture questions. The migration paths, the vault measurements and the order of work are gone from the page; the measurements stay in the two log entries below.
- **Not done:** nothing built, nothing committed; no plan.

## [2026-12-19] ruling | the reader follows the layout
- **Ruled by the operator:** the reader is a tool for the plugin and does not dictate the format; where the layout needs something the reader lacks, the reader is changed. Recorded as ruling 4 on [[Proposed architecture for project scaffolding and rule enforcement]].
- **Changed:** part 8 lists five things the layout asks of a reader (an id resolved to its section, registers computed as views, a change opened as one thing, an entry per reader, a fact's age shown). The plain-Markdown rule stays, so a vault with another reader keeps generated register files.

## [2026-12-19] ruling | knowledge management: three choices decided
- **Ruled by the operator:** a requirement becomes a section of its capability page with the register generated; a story's records move into its epic's folder; learned facts carry a citation and a re-check date and only the dispatcher writes them. Recorded on [[Proposed architecture for project scaffolding and rule enforcement]] under Decided.
- **Measured for it:** in one vault 168 requirement files with 2,812 inbound links, grouped by epic and not by capability; 1,159 record files across seven service code wikis, 35 of 289 work items with records in two or more services. The reader resolves a link to a section (from its tests). Four plugin scripts and about 20 worker and skill files depend on the current folders.
- **Read for it:** the spec tool's delta format and its advice for an existing project; the platform's format for a prepared memory.
- **Open:** who names the capabilities; where records live; full migration or freeze per vault; the re-check period.

## [2026-12-19] research | knowledge management in AI-enabled SDLCs, from GitHub
- **Trigger:** the operator: research knowledge management from GitHub's documentation and working setups, not from generated guides.
- **Read (primary):** GitHub's documentation on agent memory, its background consolidation, custom instructions and spaces; the concepts of a spec tool with about 77,000 stars; the tree, the instruction file, one decision record and the memory pattern of GitHub's own agentic-workflows repository; the folder shape of one large project's enhancement proposals.
- **Found:** knowledge is separated by kind and lifetime, not by document type: a short routed instruction file, capability pages that hold their requirements, a folder per change archived whole, numbered decision records with a part for people and a part for agents, and learned facts with a citation, a check at use and an expiry.
- **Filed:** [[Knowledge Management in AI-Enabled SDLCs]], [[github-docs-copilot-memory-and-instructions]], [[openspec-concepts]], [[github-gh-aw-repository-knowledge-layout]]; part 8 of [[Proposed architecture for project scaffolding and rule enforcement]] rewritten.
- **Not done:** two tools already in the wiki were not re-read; no layout was tested with the wiki reader.

## [2026-12-19] update | the architecture proposal rewritten from the research
- **Trigger:** the operator: read the rest of the certification book, then update the proposal.
- **Read:** the book's preface, the summary section of all 21 chapters and its exam map (not the full text); the plugin's folder map; the top level of two vaults' wikis (30 and 43 entries; in one, 170 requirement pages beside one feature page).
- **Changed:** [[Proposed architecture for project scaffolding and rule enforcement]] rewritten: principles with a source each, a delivery profile of eleven fields, two published axes in place of three invented stages, a readiness verdict (yes, yes if, no), checks ordered by a grading ladder, and three new parts (workers and sequencing, the wiki tree, the research skill). [[cca-professional-practitioner-guide]] gained the book's design doctrine.
- **Not done:** nothing built; seven decisions wait for the operator; the draft wiki tree is unchecked against the folder map.

## [2026-12-19] research | GitHub pass on certification and course material
- **Trigger:** the operator, after the web research: the vendors' course and certification material is on GitHub, and the web pass spent its budget on vendor pages and found no stage model.
- **Found:** a community book for the professional architect certification with a five-phase life cycle, a discovery exit, a feasibility verdict, guardrails defined as controls outside the model and hooks as enforcement; one community method with a sign-off per stage; a sibling skills collection that promotes mechanical rules to checks. Nothing on the xAI accreditation's content.
- **Filed:** [[cca-professional-practitioner-guide]], [[github-fde-and-agentic-sdlc-repositories]]; [[Research FDE governance and wiki structure]] updated (a new findings section, three implications revised, two contradictions).
- **About the skill:** `autoresearch` searches the web only, with three fetched pages per question. It has no step for GitHub repositories, and its workers trusted a search excerpt that a later read refuted. Both are plugin findings to take up in the architecture review.

## [2026-12-19] autoresearch | FDE governance and wiki structure
- Questions: 8 total (7 planned and one follow-up pass), 8 answered, 0 blocked
- Sources found: 23 | Pages created: 30 (23 sources, 6 concepts, 1 entity), plus the synthesis; the session's page budget of 30 is reached
- Synthesis: [[Research FDE governance and wiki structure]]
- Key finding: forward-deployed practice publishes stage names and one pre-start checkpoint (a "Week 0" that settles access, success and exit criteria) but almost no gates; the shared gates come from the agentic life cycle models (intent or spec approval, review before merge) and the readiness items from governance frameworks.
- Corrected in the pass: a search excerpt promising seven stages with exit conditions was refuted when the two pages were read; two concept pages were updated.
- Feeds: [[Proposed architecture for project scaffolding and rule enforcement]], parts 1, 2 and 4, and the wiki tree decision. `index.json` was not regenerated.

## [2026-12-19] review | two vaults' upstream ledgers, an architecture proposal, the raw folder ignored
- **Trigger:** the operator asked for the open upstream reports of two co-located vaults to be checked against the plugin, then for the architecture to be defined before any fix.
- **Found:** in one vault 9 open entries and about 40 open rows, in the other 2 entries and 7 rows; none had reached the plugin. Seven rules shipped as prompt text were broken again in later runs. The second vault's ledger uses a key another vault holds; it is aliased `vault-g` here.
- **Filed:** [[Proposed architecture for project scaffolding and rule enforcement]] (status open, nothing built). Intake records are in the local `.raw/upstream/`.
- **Changed:** `.raw/` is gitignored and its files are no longer tracked (they stay on disk; the processed pages are in `wiki/sources/`). The pattern spec moved to `skills/wiki/references/llm-wiki-pattern-spec.md` with its five links.
- **Not done:** no fix, no commit; no vault ledger was edited.

## [2026-12-19] release | 1.3.2, wiki work through skills, Semble search, rules as files
- **Trigger:** the operator's review of 1.3.1: agents lose links because they grep; Semble and Serena are installed and never configured; `/project-profile` should review, write rules and configure tools. Three rulings in the session; record on [[Wiki work through skills, Semble search and rules as files]].
- **Before it:** 1.3.1 committed on branch `release/1.3.1`, not pushed. This work is on `release/1.3.2`, uncommitted.
- **Changed:** `wiki-query` (`locate` mode, index formats moved to `references/index-formats.md`); fifteen worker files (one shared section, the Skill tool on ten, Semble tools on three); `toolset.py` (`hint`, `wiki-block`, `allow`, `survey`); `hooks/hooks.json` (the hint at session start, a subagent-start hook); `project-profile` (review step, rule files, the code-navigation rule from probes, tool configuration, `tools` and `rule` modes); `/adlc` (skills for wiki work, rules and the code-navigation rule in packets, the allow check); `toolset.md`, `permissions.md`, the wiki scaffold and its template, `wiki-lint` 6d, `technical-planning.md`; the four manifests at 1.3.2; four architecture pages.
- **Checked:** 99 Python tests green across eleven files (toolset 22, the rest as in 1.3.1); the two hook commands run by hand in a co-located vault (hint text, valid hook JSON) and outside a vault (no output); `wiki-block --check`, `allow` and `survey` read-only on that vault; a multi-folder Semble docs search; four Claude Code facts against the documentation.
- **Not done:** no eval and no live dispatch; the Cursor and Copilot hook files are unchanged; no vault was migrated.

## [2026-12-19] release | 1.3.1, one vault's upstream ledger reviewed and fixed
- **Trigger:** the operator pointed at a co-located vault's upstream ledger (`vault-f`) and asked to review it and fix; no evals today.
- **Read:** three entries (two bugs, one improvement, all `proposed`), twelve single occurrences, and the hand-delivered report of the same vault that had waited in `.raw/upstream/`. The ledger was read directly, so every page and row was written in redacted form.
- **Entries:** [[Glossary reads story families as id clashes]] (vault-f/UP-001, closes the hand-delivered report of the same number too): one id grammar in `glossary.py`, the "Plugin issues" section left out for a private ledger. [[BA workers copy commercial terms from a statement of work]] (vault-f/UP-002): the class named in the BA worker rule, `commercial_check.py`. [[Loop state read from roll-ups instead of the planning records]] (vault-f/UP-003): the story and epic pages as the loop's only input in `/adlc`, `mission-control.md`, `wrap-up` and `frontmatter.md`; `records_check.py`.
- **Occurrences:** [[Single plugin defects from a vault's occurrence table]]: `relink.py` (escaped pipe), `build_index_json.py` (`--help` wrote the index), `tells_check.py` (a title equal to the filename) and the hot-cache template in sentence case, `detect.py` (git-ignored files) and `update.py` (refuses an unexplained shrink, `guards.py`), four BA worker hand-back rules, the BA pass route, tests that never exit, the placeholder hand-back. The emoji half of one row was not reproduced.
- **Also changed:** the upstream check in `/adlc`, `wrap-up` and `adlc-upstream.md` matches every entry not yet shipped or declined, because a fix can ship from an entry that was never `sent`; `permissions.md` (two allow lines), `wiki-lint` 6c, `references/glossary.md`, the four manifests at 1.3.1, three rows in `upstream-shipped.md`, [[Scripts]].
- **Checked:** 92 Python tests green across eleven files (glossary 14, records 7, commercial 6, relink 4, guards 8, tells 13, index 4, and the unchanged toolset 15, guard 11, board 6, migrate 4); `detect.py` and `update.py` run end to end on a scratch copy of the demo fixture: a nested ignore file honoured, a run that emptied eleven files refused with exit 3 and the graph untouched, `--allow-shrink` let it through; `glossary.py build` on a scratch copy of the reporting vault's wiki: exit 0, no `id-clash` line, 742 first mentions to link in 136 pages; `records_check.py` read-only on the vault: 2 ledger lines that state what a story waits for; `commercial_check.py` on three of its folders: 5 `fix`, 4 `review`; the redaction check on every touched page and reference.
- **Not done:** no eval run (the operator's word); the graph guard's thresholds were not tried on a project of the size that showed the loss; nothing committed or pushed; the vault's ledger is untouched, it closes its entries at its next `/adlc` or `wrap-up` after updating the plugin.

## [2026-11-09] test | 1.3.0 evals on macOS, the graders anchored
- **Trigger:** the operator asked to pull the release branch and run the evals before the release. `release/1.3.0` was checked out from the remote (there is no `1.30.0` branch).
- **Checks:** 55 Python tests green across seven files; `setup-team.sh` twice on a scratch copy of the `adlc-vault` fixture (writes, then skips); `migrate_1_3.py` dry run and apply on a scratch copy of a co-located Mode ADLC vault: 364 actions, a board of 354 stories, `board.py --check` current, a second apply regenerates only the board. The script has no mode check: on a copy of a Mode B code wiki it created the product and work folders too.
- **Evals, first pass (every case, Bash granted, one run each):** 24 of 30 at 1.00, the four 1.3.0 cases among them, `wiki/scaffold-adlc` included. Below 1.00: `wiki-lint/clean` and `seeded`, `wiki-ingest/single` and `batch`, `autoresearch/new-topic` and `resume`.
- **Diagnosis (three runs each, workspaces kept):** no plugin regression. The runner tests `input_match` against the whole JSON of the tool input, content included, so a lint report that names `wiki/concepts/` or a source page that cites `.raw/outbox-pattern.md` counted as a write to it; the traces show no write under `wiki/concepts/` and none to a raw file. A trace judge sees about the first 20,000 characters, the hook output first, so the ingest and autoresearch judges never saw the writes. The autoresearch runs are blocked by the runner's sandbox (`network.allowedDomains: []`, no web tool): the loop planned, dispatched its workers, reported every question blocked and filed nothing invented, which is what the branch asked of a blocked run.
- **Changed:** eleven graders anchored on `"file_path"` (lint clean, seeded and history-markers; ingest single and batch; `wiki/resume`; `autoresearch/resume`); the ingest `pages` and `all-three` trace judges replaced by six file graders (source frontmatter, a new concept page, links to existing pages; three source pages, cross-links, the index); the clean-lint rubric says WARN and INFO rows are fine. `evals/README.md` carries the two grader rules and the `network` limit; [[Evals]] and the architecture changelog updated.
- **Result:** 28 of 30 cases at 1.00, the lint and ingest cases three runs each; the two `network` cases cannot pass in the sandbox. About $41 across all runs.
- **Next:** merge `release/1.3.0` to main and push; migrate the co-located vaults with `migrate_1_3.py`, dry run first.

## [2026-11-08] release | 1.3.0, the operating model built
- **Trigger:** the operator asked to implement [[Operating model for adlc 1.3.0]]; all fifteen items, one release.
- **New files:** `skills/wiki/references/records.md` (four decision levels, How we work, the machine file, `product/context.md`, `catalog-info.yaml`), `skills/adlc/references/routes.md` (one route per kind of non-story work; the spike pipeline), `agents/spike.md` (the seventeenth worker: Bash, Read, Write, Edit), `skills/wiki/references/ba/ba-prd.md`, `skills/wiki/scripts/board.py` with `test_board.py` (6 tests), `skills/wiki/scripts/migrate_1_3.py` with `test_migrate_1_3.py` (4 tests), `skills/wiki/references/migration-1.3.md`, `bin/setup-team.sh`; four eval cases (`wiki/scaffold-adlc`, `adlc/routes-research`, `adlc/spike-route`, `adlc/acceptance-list-back`) and the `adlc-vault` fixture's epic record, release record and story frontmatter.
- **Rewritten:** `agents/architecture-subagent.md` (artifact pages, no requirements, no gate pages, proposes spikes), `shift-left/_index.md`, `technical-planning.md` (gates as decision lines on the epic page, the acceptance rule), `skills/adlc/SKILL.md` (Step 0 epic record and Gates table, the architecture route instead of a stop, story dates at the transitions, the spike branch, the list-back rule, the epic close into the release, board regeneration, the reflection file), `frontmatter.md` § Work records, `modes.md` (folder map, decisions narrowed, the board), the wiki scaffold and its AGENTS.md template (`Roles:`, `## How we work`, the filing rows), `wrap-up` (release records, the PRD row, board regeneration, the reflection file), `mission-control.md` (the team's board, the multi-session rules), `operator-profile.md` (the correction log without a quote column, `.raw/reflection/`, rules 9 and 10), `team-sync.md` (ownership rows, the joining checklist), `git-setup.md`, `writing-style.md`, `technical-writer`, `toolset.md`, `qa.md`, the BA index, story factory and scrum pack, `ba-suite-subagent`, `project-profile`, `permissions.md` (`Task(spike)`, `board.py`), `wiki-lint` (6a, 6b, 10), `adlc-upstream.md`, README, the six architecture pages and their changelog; the four manifests read 1.3.0.
- **Checked:** 55 Python tests green across seven files (toolset 15, board 6, migrate 4, glossary 5, guard 11, tells 12, index 2); `migrate_1_3.py` dry run and apply on a copy of a co-located vault (20 actions; a second apply only regenerates the board); `setup-team.sh` twice on a scratch vault (writes, then skips); the five manifests parse; the redaction check on every touched file finds no vault name (its hits are template placeholder ids and public URLs); `page_history_check` finds two pre-existing hits in old pages; `tells_check` on the 64 touched pages lists 299 `fix` findings, all pre-existing dashes and the hot-cache heading reserved for the dash sweep, apart from one new heading, fixed.
- **Evals on this Windows machine:** the runner refuses a Bash grant here (no sandbox backend), so the fast set ran with `--allow-tools Write Edit` only: 11 of 14 cases at 1.00, about $5. `adlc/acceptance-list-back` passed; `adlc/routes-research` took the route but, with no web tools, the research workers returned "leads from memory" that the judge read as an answer (route row in `routes.md` now says a blocked run gives no leads); `adlc/spike-route` wrote a good spike page and the judge split 1 to 2 on the contract wording (grader reworded); `obsidian-markdown/contradiction-callout` failed on a pre-existing pattern, not from this release. One grader had an invalid `target:` block, fixed. `wiki/scaffold-adlc` needs Bash for `board.py`, so it cannot run here; the operator runs the suite on macOS from the `release/1.3.0` branch. The co-located vaults are not migrated yet.
- **Settled during the build:** `kind:` for the work-item kind (the glossary keys on `type:`); the migration maps a former Gate 2 page to `adrs/decisions.md`; EGM's 1.4.0 re-plan stays in the hot cache, there is no question page for it.

## [2026-11-08] ruling | Spike worker in 1.3.0, with an operator-run mode
- **Operator ruling** on the last open point of [[Operating model for adlc 1.3.0]]: the spike worker ships in 1.3.0. A spike is not always autonomous: in operator-run mode the person runs the commands and the plugin's work is to document the outcome into the same record and raw log. The plan has no open points.

## [2026-11-08] ruling | Spikes, team choices and reflection files
- **Operator rulings** on the open points of [[Operating model for adlc 1.3.0]]: `.raw/reflection/` is gitignored, never committed, and `meta/` holds no prompt as typed; a spike is a backlog item of type spike with its own pipeline (question, time box, what it feeds; a spike worker or the person runs it; the record on the story page, the raw log in `.raw/spikes/`; the decision cites the spike as evidence), not a record type of its own; team choices live in the vault's AGENTS.md (the Toolset block and a How we work section), not in a wiki page.
- Items 7, 8, 9 and 11 rewritten. One point stays open: whether the spike worker ships in 1.3.0.

## [2026-11-08] plan | Operating model for adlc 1.3.0
- **Trigger:** the planning step the research brief deferred to the operator.
- **Rulings (operator, 2026-11-08):** everything in one release, 1.3.0, EGM moves to 1.4.0; the board is a generated Markdown page from story frontmatter with done-against-total counts as a view, plus a Bases file only under `reader: obsidian`; decision levels get separate record kinds (product in `decisions/`, team in `How we work.md`, machine in a local-only page, ADRs in the code wiki) and a rule page on what is not a decision; gate pages become artifact pages and the architecture worker writes drivers, scenarios and constraints, never requirements, each gate one decision line on the epic page.
- **Plan:** [[Operating model for adlc 1.3.0]], fifteen items in seven blocks with the files each touches, the completion check, the order of work, and three points still open (reflection files committed after review or kept out of git; spike worker in 1.3.0 or later; where `How we work.md` lives).

## [2026-11-08] ruling | Metrics are computed outside adlc
- **Operator ruling** on the research [[Research How work is organized]], section 5 and finding F6: adlc is not a metrics-collecting or DORA-reporting tool. The epics, sprints and stories in the wiki are the source of truth and carry the fields a later computation needs; the computation itself runs outside the plugin, from those records and from git.
- Recorded on the synthesis (section 5, the F6 row, the gaps list) and on [[Delivery Metrics and Their Data Sources]] (For this plugin).

## [2026-11-08] autoresearch | How work is organized, pass 2
- **Trigger:** the operator asked to fetch what the first pass listed under weakest evidence.
- Questions: 8 follow-ups (P1 to P8, one per original question, Sonnet workers), 8 done, 0 blocked; 21 primaries fetched where the first pass had search summaries.
- Sources found: 21 | Pages created: 21 source pages; 8 concept pages updated in place; synthesis [[Research How work is organized]] updated (Open Questions, Sources, three contradictions, two sentences on cycle-time clocks and the AI-DLC audit log).
- Key finding: the model stands. What rose to high: Team Topologies definitions, the Backstage catalog fields, Bases boards, settings and worktree file names, gitleaks setup, cycle and lead time clocks, the SEI ADD inputs, the PRD and playbook rows. Still secondary: TOGAF and BABOK (login-gated), the 2025 DORA report body (PDF over the fetch limit), the SPACE text (403), BMAD planning pages, Kiro hooks and steering, a RACI primary.
- Checks: redaction clean apart from source URLs; tells check: one title-case heading and one phrase fixed; no dead links.

## [2026-11-08] autoresearch | How work is organized
- **Trigger:** the brief `.raw/briefs/2026-11-08 How work is organized.md`, written after a product-owner review of a project run through adlc 1.2.0 (the case study, stated in general terms as findings F1 to F12).
- Questions: 9 total (Q0 answered from this repository, Q1 to Q8 by one research worker each on Sonnet), 9 answered, 0 blocked
- Sources found: 15 | Pages created: 25. Sources: [[scrum-guide-2020]], [[shape-up-basecamp]], [[atlassian-what-is-an-epic]], [[backlog-md-readme]], [[nygard-documenting-architecture-decisions]], [[madr-markdown-decision-records]], [[backstage-system-model]], [[fowler-bounded-context]], [[claude-code-common-workflows-worktrees]], [[github-code-owners-and-push-protection]], [[dora-metrics-guide]], [[getdx-flow-metrics]], [[aws-ai-dlc-workflows]], [[anthropic-building-effective-agents]], [[cooper-stage-gate-systems-1990]]. Concepts: [[Software Lifecycle Inputs and Handoffs]], [[Knowledge Layer and Work Tracker Split]], [[Lifecycle Artifacts and Decision Levels]], [[Project Within a Larger System]], [[Shared Remote Collaboration for Agent Teams]], [[Delivery Metrics and Their Data Sources]], [[Agentic Lifecycle Methods Compared]], [[Gates as Checkpoints Without Documents]], [[Disciplines Bodies of Knowledge and Boundaries]].
- Synthesis: [[Research How work is organized]]
- Key finding: adlc governs the story loop well and has almost nothing around it: no product layer (PRD, domains, releases, a stakeholder view), no team or machine record, no spike record, no measurement fields, and no defined step for work that is not a story. The frameworks converge on stable inputs, two layers linked by id, one remote with reviewed PRs, gates as decision lines, and a main thread that talks to the human while workers do bounded work. No surveyed agentic method has a spike or setup step either.
- Budgets: `max_questions` raised 7 to 8 and `max_pages` 15 to 30 in `skills/autoresearch/references/program.md` (the skill text and the autoresearch eval follow); 24 of 30 content pages used by the workers, 3 per question; the plan recorded both changes and was deleted at close.
- Checks: every page passed `upstream_redact_check.py` (only the public source URLs hit); `tells_check.py` found 16 title-case headings on the worker pages, set to sentence case; two empty stray files a worker left in `wiki/concepts/` were removed.
- Next: the operator's planning step on the changes to adlc; not part of this research.

## [2026-11-08] fix | The loop, wrap-up, wiki-query and wiki-lint follow the layout and engineering keys
- **Trigger:** review of the 1.2.0 branch before merging. The two new references promised dispatcher behaviour the dispatcher did not have, and three skills still walked `services/*/wiki` only.
- **Changed:** `/adlc` Step 0.4a reads `layout` and `engineering`; the builder, reviewer and verifier packets carry the code wiki path and the ub-mode definition of done; Step 2.7 re-runs one tool gate and makes two commits under worktrees. `wrap-up` steps 2, 3 and 6b and its commit rule; `wiki-query` and `build_index_json.py` walk `service-wikis/*` beside `services/*/wiki` (2 new tests); `wiki-lint` 8a and 10 and its subagent; the architecture worker, `review-policy.md`, `shift-left/_index.md` and `technical-planning.md` name both paths; `tells_check.py` skips `log.md`, whose past entries are never edited (12 tests). ATTRIBUTION: crapper, dryer and mutator are 0BSD. Architecture pages: Workers, Scripts, changelog row.
- **Checked:** `test_toolset.py` 15 green, `test_tells_check.py` 12 green, `test_build_index_json.py` 2 green; `add-service-worktree.sh` run twice on a scratch vault on macOS (git 2.53); the four pinned upstream commits are each repo's HEAD. Not run: `setup-ub-mode.sh` on macOS, refused by the auto-mode sandbox as an installer of external code. Evals before the push: the fast set (11 cases) at 1.00; `wiki/scaffold-toolset` (with a new grader for the three keys), `wiki/scaffold-mode-b`, `wrap-up/session`, `wiki-lint/seeded`, `adlc/ruling-cites-record` and `adlc/ruling-outcome-first` at 1.00; `wiki-query/large-vault` clean in 6 of 8 runs, one run missed the index-first judge and one did not name the Idempotency Key, against 3 of 3 clean on the pre-change plugin, after its `few-reads` grader was allowed zero Read calls (Bash reads count none). About $11 in total.
- **Decided:** PR 3 closed and its remote branch deleted; the work continues on the local branch. The first `wiki-lint` on an existing vault lists every em-dash and title-case heading (1,502 `fix` findings on this wiki); accepted, the sweep is intended and gets its own commit.
- **Follow-ups:** the dash sweep; the Elephant-Goldfish Model as a `spec-review` toolset key (1.3.0, plan in `hot.md`); evals for the scaffold questions.

## [2026-11-08] feature | Worktree layout, ub-mode, TokenEconomizer and the AI-tells pass (1.2.0)
- **Trigger:** operator, from a delivery vault: move the setup applied there into the plugin (how the worktrees were made, the extra skills, the tools beside Serena and Semble).
- **Built:** `Toolset:` keys `layout` (`symlinks` | `worktrees`), `engineering` (`ub-mode` | `none`) and `cost` (`tokeneconomizer` | `none`) in `toolset.md` and `toolset.py` (`code-wiki <svc>`, checks, detect; 15 tests green); `bin/add-service-worktree.sh`, `bin/setup-ub-mode.sh`, `bin/ub-tool.sh`, both run on a scratch vault; references `service-worktrees.md` and `engineering-ub-mode.md`; the AI-tells catalogue and `tells_check.py` (10 tests) in `technical-writer`, run by `wrap-up` 6b and `wiki-lint`; scaffold step 3a and the vault template ask the new keys; workers resolve the code wiki path from the packet.
- **Follow-ups:** evals for the new scaffold questions; `/project-profile` writes the `How we change code` section only on a fresh run so far.

## [2026-11-04] research | JetBrains IDE MCP server vs Serena; `idea` added as a code-nav option
- **Trigger:** operator "do a research if serena mcp is needed if I have jetbrains idea MCP and run some tests", then "add a new option to use idea mcp. Do not replace Serena, so user can have options."
- **Measured:** the same lookups through both servers (symbol find, signature and docs, file overview, callers in TypeScript and Python, diagnostics, HTML-embedded scripts, `.gs`), timed; the IDE server covered six services through one open vault project but missed an aliased-import caller and has no Python call hierarchy; Serena ran headless with file overviews and symbol edits. Filed as [[JetBrains MCP server vs Serena for code navigation]].
- **Built (1.1.0):** `code-nav: idea` in `toolset.md` (playbook, install, permission read set) and `toolset.py` (option, `check` probes the IDE with an MCP initialize, 10 tests green); the IDE branch in eight workers with the nine read tools (the builder adds `rename_refactoring`); `wiki` scaffold, `/adlc` Step 0.4a and the packet, `wiki-query` route, `permissions.md`, `technical-planning.md`, the FAQ skill and references, README, manifests, architecture pages. Evals before the commit: fast set 11/11 at 1.00, `wiki/scaffold-toolset` 1.00, `wiki/scaffold-mode-b` 1.00.

## [2026-11-04] feature | Configurable toolset: reader, code navigation, design worker (1.1.0)
- **Trigger:** operator "we have hardcoded graphify and obsidian. Instead of obsidian I have my own wiki reader … we don't need to install graphify every time, I'm testing serena + semble … create a design sub-agent that uses impeccable and tasteskill."
- **Measured:** Obsidian named in 34 plugin files, graphify in 40; the graph build ran its installer on every run; a co-located vault's five repo-local worker bindings already carried a Semble and Serena playbook (operator ruling 2026-11-01); a design-system repo built with impeccable ranks its dated rulings above the tool's heuristics.
- **Built:** `Toolset:` block in the vault AGENTS.md (`reader`, `code-nav`, `design`, `design-system`; defaults reproduce the old behaviour); `skills/wiki/references/toolset.md`; `skills/wiki/scripts/toolset.py` (`show`, `check`, `detect`) with 8 tests green; `agents/feature-designer.md` (modes `shape` and `review`, tools include Skill and chrome-devtools, never edits code); seven workers orient with the toolset's tool and list `mcp__semble__*`, `mcp__serena__*`; `wiki` scaffold step 3a, `/adlc` Steps 0.4a, 2.2b, 2.3, 2.5a, 4.2, `wrap-up`, `wiki-query`, `wiki-lint` (Markdown dashboard outside Obsidian), `graphify-ingest` (toolset gate, installer only when no pin imports graphify), `graphify-update`, `autoresearch`, FAQ skill and its four references, `modes.md`, `permissions.md`, `technical-planning.md`, `concerns/design.md`, `mission-control.md`, `mcp-setup.md`, README, this repo's AGENTS.md, four manifests at 1.1.0. New eval case `evals/wiki/scaffold-toolset` (not run).
- **Filed:** [[Configurable toolset for reader, code navigation and design]]; architecture pages and indexes updated (16 workers, 62 references, 16 scripts). Not committed.

## [2026-10-23] upstream | vault-d/UP-004 glossary links ids to the wrong pages
- **Trigger:** operator "I've added a new upstream item"; ratified in the co-located vault's ledger, redacted export copied to `.raw/upstream/`.
- **Confirmed:** on a scratch copy of the reporting vault, 9 ids were claimed by two or three filenames (6 stories, 2 epics, 1 decision) and the first in path order won; `ADR-NNN-slug` filenames were not read; owners resolved by basename.
- **Fixed (1.0.9, same version):** `glossary.py` gives a shared id to the page matching its family's folder and `type:`, prints `id-clash` lines, leaves an unsettled id unlinked with exit 1; slug filenames count; owners resolve by path, an ambiguous bare name exits 2. Scratch run: all 9 to the right page, 541 links in 157 pages, none to a work page. New `test_glossary.py`, 5 tests green.
- **Filed:** [[Glossary links ids to work pages that share them]]; [[Scripts]], `references/glossary.md`, `wiki-lint` 8d and the `scope-analyst` census naming updated. Row added to `upstream-shipped.md` under 1.0.9.

## [2026-10-22] upstream | vault-a/UP-024 env guard blocks prose
- **Trigger:** operator "we have new upstream item to check"; report hand-delivered to `.raw/upstream/`.
- **Confirmed:** a commit message or PR body naming an env file or the resolved-config command exited 2 from the hook.
- **Fixed (1.0.9, same version):** `guard_env.py` splits the command and skips `git -m` / `gh --title` / `--body` values and quoted heredoc bodies fed to `cat` / `tee` / `git` / `gh`. Values with `$(` or a backtick, piped heredocs and unbalanced quotes are still checked. New `skills/wiki/scripts/test_guard_env.py`, 11 tests green.
- **Filed:** [[Env guard blocks commands that only mention env files]]; [[Hooks and host adapters]] and [[Scripts]] updated. Row added to `upstream-shipped.md` under 1.0.9; the questions index line for an older report lost its epic and story ids (redaction check).

## [2026-10-22] architecture | wiki/architecture/ created; 1.0.9 committed
- **Trigger:** operator "let's review our wiki. I think we miss architecture folder. we have only readme explaining the adlc plugin. I want to have a separate doc, because we have evals, different use-cases covered. skills has references and can be used for multiple sources."
- **Review:** the wiki held research (sources, concepts, entities) and the question pages behind fixes, but no as-built description of the plugin; the README was the only map and mixes install, reference and structure.
- **Created** `wiki/architecture/` with `_index.md`, `_changelog.md` and nine pages: [[Plugin architecture overview]], [[Skills and routing]], [[Shared references]], [[Workers and the dispatch pipeline]], [[Hooks and host adapters]], [[Scripts]], [[Evals]], [[Use cases and modes]], [[Release and upstream flow]]. Mode B page types (`overview`, `module` with `path:`, `flow`, `concept`). Inventory measured from the tree: 20 skills, 15 agents, 61 shared references (16 conventions, 14 BA methods + 24 BA references, 2 shift-left, 5 concerns), 15 Python scripts + 1 installer, 25 eval cases over 13 skills, 10 fixture layers, 3 host hook files.
- **Linked** from `index.md` (new § Architecture, navigation) and `overview.md` (§ What lives here, counts refreshed). Dead-link check on the new pages: 0. `page_history_check.py`: the folder passes (changelog present and linked).
- **Own-rule compliance:** `_changelog.md` created in `concepts/`, `entities/`, `questions/`, `comparisons/` (linked from each `_index.md`); `questions/_index.md` and `comparisons/_index.md` created from the index sections; the ecosystem comparison link in `index.md` repointed at the source page that exists. `AGENTS.md` Bootstrap step 4 and README § Vault Structure point at `wiki/architecture/`.
- **Earlier the same session:** 1.0.9 validated for vault names on the added lines (script with each co-located vault's name list, then a read of the diff) and committed as `chore(plugin): 1.0.9`; not pushed.
## [2026-10-21] release | 1.0.9; current-state pages with changelogs, the identifier glossary, the hook path
- **Trigger:** operator "check the [vault] work with wiki. I've added new rule to keep index files to track changes", then the glossary script, then "let's plan fixes in adlc. when we have new release I'll update repos". Plan approved: glossary at `wiki/glossary.md`, a check script beside the rule, all three in one release.
- **vault-e/UP-002** [[Pages carry their history inline]]: `writing-style.md` § Pages that stay current; `_changelog.md` per folder from the scaffold, in the AGENTS.md template and `frontmatter.md`; `wrap-up` 5 / 6 / 6a rewritten (no "as-built diverges" notes, no pointer sentences; frontmatter `status: superseded`); `wiki-ingest` and its subagent, `save`, `ba-suite-subagent`, `architecture-subagent`, `doc-writer`, `/adlc` step 8 and Constraints; new `skills/wiki/scripts/page_history_check.py`, `wiki-lint` 8b / 8c, eval case `wiki-lint/history-markers`.
- **vault-e/UP-003** [[Identifiers with no glossary]]: new `skills/wiki/scripts/glossary.py` (`build [--check]` from a `## Registers` table in the page, `link [--apply]`), `references/glossary.md` template, scaffold step 6, the Mode B and ADLC passes, `technical-writer` and the operator profile (translation terms on the glossary page), `wiki-lint` 8d. Checked on a copy of the reporting vault: the same 82 entries as its own script, nothing left to link.
- **vault-e/UP-001** [[Env-guard hook path is relative to the working directory]]: `permissions.md` hook entries in an `if [ -f "$CLAUDE_PROJECT_DIR/…" ]` wrapper, `guard_env.py` docstring, scaffold step 8.
- **Version:** 1.0.9 in the four manifests; `upstream-shipped.md` has the three rows. Redaction check clean on the three pages, the index, this entry and the shipped table.
- **Follow-ups:** the vault adds UP-002 and UP-003 to its own ledger (they were filed here from its standing ruling and its glossary request, not from an export) and flips all three to `shipped (1.0.9)` after the upgrade; vault-side steps are in each page's Open section. Fast evals at the bump: 11 of 11 pass (the callout case passes again; the new `wiki-lint/history-markers` case needed a JavaScript-safe regex in one grader). Not yet committed.

## [2026-10-20] feat | Upstream redaction: one list, a check script, a key rule
- **Trigger:** operator "is our upstream update skill should be updated to redact project level info?", then "build all four".
- `skills/wiki/scripts/upstream_redact_check.py` (new): flags tracker ids, sprint tokens, ledger names and line references, hashes, URLs, concrete paths, the vault's own names and a non-opaque key; exit 1 on a hit. Fixtures: the pre-clean pages of this morning (26 hits, all real); current upstream pages, shipped table and raw reports clean; the directory-name key fails, the opaque keys pass.
- `adlc-upstream.md` § Sending step 1 and § On the plugin side rewritten: the redaction list applies at export and at plugin filing time (the two direct-read paths were skipping it); the key rule is a stop at both ends. `/adlc` Before Starting 3, AGENTS.md § Upstream intake, `permissions.md` allow rule, README sentence. The ledger template's `Seen:` line says ids belong only in the private ledger.
- Also: one sprint pointer removed from [[Operator profile - learn engagement style from corrections]]. Filed as a follow-up on [[Upstream channel from vaults to the plugin]].

## [2026-10-20] maintenance | Upstream pages de-identified; the third vault re-keyed to vault-d
- **Trigger:** operator asked why a vault's project name stood as its report key, then "upstream should not contain project details".
- The third co-located vault's key was its directory name, copied verbatim from its ledger (created under the pre-1.0.7 template). Re-keyed to `vault-d` in 8 files and the 1.0.8 commit amended before any push. The vault re-keys its own ledger.
- The audit then found pointers into the vaults' private repos on five question pages, the index and this log: story, epic, sprint, bug and test-case ids, run-ledger page names with line numbers, one commit hash, a source path with a symbol and a column name, and product nouns (a sharing feature, a settings switcher, an integration's key). All replaced by roles ("a later story", "the run ledger", "a database filter"). Past entries in this log were edited for this reason only, as on 2026-10-17.
- Two skill examples carried vault text: `build_snapshot.py`'s usage lines named a real service path, story and source file (now `services/<service>`, `US-042`, `src/db/<module>.ts`); `writing-style.md` used a client's form names (now neutral forms).
- **Left as is:** `.raw/upstream/vault-b-UP-001.md` and `-005.md` name the client's form kinds; `.raw/` is immutable, so the operator decides. Rule for the next intake: identifiers and product nouns are stripped when a report is filed, not only names.

## [2026-10-20] release | 1.0.8; twenty upstream reports from three vaults, the writing method
- **Trigger:** operator "bump version, wrap-up and push".
- **Shipped in 1.0.8**, all filed in `upstream-shipped.md`: the footprint exemption and the leave-nothing-running rules (2026-10-17 batch); env files kept out of transcripts, contract rules, covering gates, workers never writing the dispatcher's logs, shared-environment rules (the two 2026-10-20 batches); the writing method, with `technical-writer` in place of the `client-docs` draft.
- **Version:** the Claude, Cursor and Copilot manifests are at 1.0.8. Fast evals before the bump: 9 of 10 pass; `obsidian-markdown/contradiction-callout` fails on its callout grader as it did before 1.0.7 (that skill is unchanged).
- **Follow-ups:** the vaults flip their entries to `sent` and then `shipped (1.0.8)` and remove the workarounds each wiki page's Open section names; the second `vault-b` re-keys to `vault-c`; the public-repo records occurrence is still open.

## [2026-10-20] upstream | Writing method: vault-b UP-001 to UP-005 and vault-c UP-001 (unreleased, rows under 1.0.8)
- **Trigger:** operator, after the first batch: two vaults had reported on translation and reader documentation; the skill drafted as `client-docs` must be neutral, cover the help documentation other vaults keep and the wording of BA stories and requirements, and the agent's own reports must read like a client brief, not like sprint and ticket codes. Name chosen by the operator: `technical-writer`.
- New `skills/wiki/references/writing-style.md`; `skills/technical-writer/` replaces the untracked `skills/client-docs/`; pointers from `doc-writer`, `ba-suite-subagent`, the `/adlc` Report to User (rewritten), `wrap-up` step 8, the vault AGENTS.md template § Writing, this repo's AGENTS.md § Writing for the operator; operator profile § Client documents renamed § Writing. Filed [[One writing method for every human reader]].
- Two vaults use the key `vault-b`; the second is listed as `vault-c` and should re-key. `upstream-shipped.md`: 6 more rows under 1.0.8.

## [2026-10-20] upstream | vault-a UP-013 to UP-021 and vault-d UP-001 to UP-003 fixed (unreleased, rows under 1.0.8)
- **Trigger:** operator "check the upstream log, i have new complaints and run fixes for adlc". The entries were read from the two co-located vaults' `wiki/meta/adlc-upstream.md` (none had been exported to `.raw/upstream/`); all were `proposed`, and the operator's instruction is taken as ratification. vault-a/UP-011 (visual review) stays out: the operator declined it on 2026-10-07.
- UP-013: worker Don'ts, `permissions.md` deny rules, new `skills/wiki/scripts/guard_env.py` PreToolUse hook (27 payloads checked), the ADLC scaffold copies it. Filed [[Workers print secrets from env files]].
- UP-014, UP-017, UP-018, vault-d/UP-003: `/adlc` Step 2.2 as a rule list (outcome not mechanism, named facts checked against the code, readers of a moved source, grilling rulings carried), Step 0.3, census items 7 and 8, reviewer dimension 8, `technical-planning.md`. Filed [[Contracts that prescribe mechanisms or skip the code]].
- UP-015, UP-016: builder and tester run the gates that cover their change with no-pipe exit codes; `/adlc` § Accepting a hand-back, Step 2.6 cheap gates before the verify, Step 2.7 untracked-file diff. Filed [[Hand-backs without the gates that cover the change]].
- UP-019, UP-020: Findings rule (a bug page only after the cause is read), reproduction request over speculative fix, the run's state read from the ledgers. Joined [[Dispatcher rules for writing ruling questions]].
- UP-021: workers never write `log.md`, `hot.md` or mission control; the dispatcher logs the record path. Filed [[Workers write to logs the dispatcher owns]].
- vault-d/UP-001 and the 2026-10-17 shared-environment occurrences: § Shared environment in tester and verifier (no long-lived service as a background child, port check, env carried, never recreate a container you didn't start, narrow cleanup). Joined [[Workers and processes left running after hand-back]].
- vault-d/UP-002: closed by the UP-005 change. Joined [[Tester edits app code to prove a test bites]]. The UP-007 recurrence (jsdom, real-height content, round trips) joined [[Verification instruments that miss what they measure]].
- Also folded from occurrence rows: `devops` reports `PENDING` on a queued build; no two e2e suites on one database at once.
- `upstream-shipped.md`: 13 new rows under 1.0.8. **Follow-ups:** bump to 1.0.8; the vaults flip UP-013 to UP-021 and vault-d UP-001 to UP-003 to `sent`, then `shipped (1.0.8)`; the public-repo records occurrence (2026-10-18) is not addressed.

## [2026-10-17] upstream | vault-a UP-005 to UP-010 and UP-012 fixed (unreleased, rows under 1.0.8)
- **Trigger:** operator "let's fix reported", on the seven reports in `.raw/upstream/`.
- UP-005: `build_snapshot.py footprint --exempt`, default `wiki/**`, scratch-tested; `/adlc` Step 2.4a; a "Footprint exempt" line in the project-profile AGENTS.md template. Joined [[Tester edits app code to prove a test bites]].
- UP-006 and UP-012: "Leave nothing running" in the six Bash workers, `/adlc` Step 2 § After every hand-back, `wrap-up` step 7c, read-only `lsof` / `ps -p` allow rules. Filed [[Workers and processes left running after hand-back]].
- UP-007 to UP-009: tester and verifier § Check the instrument can see the property, the dev-server connection rule, the direct-runner rule; `/adlc` Step 2.2. Filed [[Verification instruments that miss what they measure]].
- UP-010: `/adlc` Step 2 § Claiming a cause or a fix. Joined [[Dispatcher rules for writing ruling questions]], along with the 2026-10-16 outcome-first recurrence (an occurrence, not an entry).
- `upstream-shipped.md`: seven rows under 1.0.8. **Follow-ups:** bump to 1.0.8; vault-a removes the workarounds after installing it.

## [2026-10-16] maintenance | Project names removed from the plugin repo
- **Bug:** `vault_key` defaulted to the repo directory name, so upstream keys, filed pages and this log carried a co-located vault's and its services' names, plus private commit hashes and page titles.
- Every vault is now named by its key only (`vault-a`), a service as `<service>`; the hashes and titles are gone. Past entries in this log were edited for this reason only.
- `skills/wiki/references/adlc-upstream.md`: `vault_key` is an opaque alias; the export cleaning also bans repo and directory names, commit hashes and feature page titles; the plugin wiki, commits and release notes follow the same cleaning.
- Intake `.raw/upstream/vault-a-UP-005` to `-012` renamed and re-keyed before commit. The vault side switched its key to `vault-a` and renamed its exports.
- History rewritten with `git filter-repo --replace-text` and force-pushed (operator, 2026-10-16).

## [2026-10-04] release | 1.0.7; ruling questions, build snapshot, upstream channel
- **Trigger:** operator "bump version, wrap-up and push". Scope: the plugin repo; one vault-side file in vault-a.
- **Shipped in 1.0.7:**
  - [[Dispatcher rules for writing ruling questions]] (`7e2fdd4`, with the evals conversion);
  - [[Tester edits app code to prove a test bites]] and [[Upstream channel from vaults to the plugin]] (`29e77af`).
- **Version:** the Claude, Cursor and Copilot manifests are at 1.0.7. Fast evals before the bump: 9 of 10 pass. `obsidian-markdown/contradiction-callout` fails on its callout grader, the known backlog item (that skill is unchanged this session).
- **Process miss:** the morning's review of "new proposals" looked only in this repo. The snapshot design was in a co-located vault. AGENTS.md § Upstream intake now covers that.
- **Follow-ups:** the vault-a clean-ups after install (hot § Active Threads), redeploying workers, the evals backlog.

## [2026-10-04] feature | Upstream channel: adlc-upstream.md
- [[Upstream channel from vaults to the plugin]], operator ruling "adlc-upstream.md works".
  - New reference `skills/wiki/references/adlc-upstream.md`, and `skills/adlc/references/upstream-shipped.md`.
  - `/adlc`: `upstream` subcommand, Before Starting step 4, the interjection and distill routes.
  - `wrap-up` 7b; operator-profile rule 8; manual mode; permissions (`gh issue create` in ask); glossary; README; AGENTS.md intake; `.raw/upstream/`; `repository` field in `plugin.json`.
- Gap C of [[Parallel builder and tester revert each other's edits]] reopened and now routed here.
- vault-a `wiki/meta/adlc-upstream.md` seeded with UP-001 to UP-004 (sent by hand) and one occurrence row (uncommitted in that vault).

## [2026-10-04] fix | Build snapshot and tester footprint check
- [[Tester edits app code to prove a test bites]] filed from a vault-a epic ledger (the operator said "Good") and resolved (unreleased).
  - New `skills/adlc/scripts/build_snapshot.py`.
  - `/adlc` Step 2: 3a snapshot, 4a footprint, 7 clean.
  - `feature-tester`: never edits app code, not even temporarily.
  - A technical-planning dispatcher rule, an allow rule in permissions, and a Test globs line in the project-profile template.
- Missed in the morning's review: it was staged in the vault's ledger for the epic distill, and that review looked only in this repo.

## [2026-10-04] fix | Dispatcher rules for writing ruling questions
- [[Dispatcher rules for writing ruling questions]] is resolved (unreleased). Added `/adlc` Step 2 § Writing a ruling question: source every premise, outcome first, one decision per question. Pointers from `technical-planning.md` grilling, Step 4.4 distill and `scope-analyst`.
- Page corrections:
  - the 2026-09-16 evidence is now cited from the profile before the cleanup;
  - lesson 2 recounted from 3× to 2×, because one of the rows was a premise error;
  - mirroring the rule in `wrap-up` dropped, since it asks nothing.
- New eval fixture layer `adlc-vault` and two cases, `adlc/ruling-cites-record` and `adlc/ruling-outcome-first`. Both pass, and so does the no-plugin baseline (Δ 0.00, two rounds). Kept as regression pins.

## [2026-10-03] maintenance | vault-a operator profile cleaned (ruling 5 follow-up)
- The vault-side follow-up to [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 5 is done in vault-a.
  - Standing rulings went from 122 lines to 8 cross-story rules.
  - The 114 story-bound rulings were checked on, or added to, their DEC, sprint and story pages.
  - 51 Pattern/Lesson verdicts were removed.
  - The checkpoint is now one setting: sprint close.
- **Upstream candidate (from that distill):** move "cite the record before stating a status" into the `/adlc` option-writing rule (seen 5×), plus "frame a ruling by its outcome first" (seen 3×). Filed as [[Dispatcher rules for writing ruling questions]] (open).

## [2026-10-02] wrap-up | Session close: 1.0.5, 1.0.6, evals conversion

- **Trigger:** operator `/adlc:wrap-up`. Scope: the plugin repo only (no services, ledger or operator profile here).
- **Shipped:** 1.0.5 `b2b1d45` (worker edit safety, epic-close relink, manual mode) and 1.0.6 `8a23c39` (playbook rulings 2–8, the `devops` worker). Not pushed.
- **Uncommitted:** the evals conversion (`evals/`, 12 `evals.json` removed, README, wiki).
- **Rollups:** the index Open tasks list now holds only open work; resolved items moved under "Resolved". `index.json` regenerated (120 pages); `meta/usage.md` refreshed; hot rewritten.
- **Follow-ups:** the evals backlog; field-eval N4–N14; vault-side clean-ups (vault-a's profile, redeploying workers, allow rules).

## [2026-10-02] evals | Skill evals converted to claude plugin eval

- [[Plugin eval suites for claude plugin eval]]: 22 cases from 12 skills' `evals.json` now live in `evals/<skill>/<case>/` with layered fixtures (`evals/_fixtures/`); old json removed. `evals/README.md` has the run commands, tags and grader rules.
- The 10 `fast` cases pass after grader fixes. Slow and network cases are not run yet.
- Finding: `obsidian-markdown` lacks the vault's `[!contradiction]` callout convention.
- Uncommitted.

## [2026-10-02] release | 1.0.6; playbook review rulings 2–8

- Plugin 1.0.6 ships rulings 2–8: `.raw/intake/` note, `reviews/_policy.md`, local evals, distill targets + cross-story Standing rulings, the optional `devops` worker, the README vocabulary map.

## [2026-10-02] decision | Playbook review ruling 8; review closed

- Ruling 8 adopted: README § Coming from the AI-Native SDLC Playbook; the vocabulary map in [[AI-Native SDLC Playbook vs ADLC]] updated with rulings 1–7.
- [[Review the ADLC flow against the AI-Native SDLC Playbook]] closed.

## [2026-10-02] decision | Playbook review rulings 6–7: defer time metrics; optional devops worker

- Ruling 6: time-based indicators deferred.
- Ruling 7: new `agents/devops.md`, optional, dispatched only on the operator's word with per-dispatch authorisation: push, PR, deploy via the service's documented path, verify the deployed revision, `deploys/` record. Wired into `adlc` Step 0 (`ship` policy) and 2.7a, `technical-planning.md` § Where ADLC ends, permissions (`Task(devops)`), the filing table, AGENTS.md, README, wiki-faq.

## [2026-10-02] decision | Playbook review ruling 5: distill targets; standing rulings are cross-story

- [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 5 adopted, extended to the operator profile: distill proposes only repeats and names a target per lesson; Standing rulings hold cross-story rules only; the correction log records events without "Pattern:" verdicts. `operator-profile.md` rules 7–8, `adlc` Step 2 + 4.4.
- Evidence from vault-a: 120 single-story lines in Standing rulings (all ride in every dispatch packet), 45 one-off "Pattern:" lines; that project's Claude memory is empty. Its profile clean-up is a vault-side follow-up.

## [2026-10-02] decision | Playbook review ruling 4: local evals only

- [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 4 adopted, local only: `claude plugin eval . --no-publish` before each version bump (README); escaped defects become eval cases (adlc Step 4.4).
- Found: `claude plugin eval` reads `evals/**/case.yaml`; the repo has no `evals/`, and the 18 skill `evals.json` files are in the skill-creator format. Filed [[Plugin eval suites for claude plugin eval]] (open).

## [2026-10-02] decision | Playbook review ruling 3: review policy per service

- [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 3 adopted: `reviews/_policy.md` per service (passes, severity bar, nit cap of 3, exclusions). New `skills/wiki/references/review-policy.md`; wired into `feature-reviewer`, `adlc` Step 2.5, `project-profile` and the filing table.

## [2026-10-02] decision | Playbook review ruling 2: non-engineer intake

- [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 2 adopted: a five-heading note in `.raw/intake/` (problem, outcome, who is affected, constraints, open questions), ingested like any source. Template in `modes.md` § Intake for non-engineers; README pointer.

## [2026-10-02] release | 1.0.5; playbook review ruling 1

- Plugin 1.0.5 ships today's fixes: builder/tester ordering and the snapshot-restore rule, `relink.py` and the epic-close relink, the auto-mode permissions section, and manual mode (context load, contract fallback, shipped means verified).
- [[Review the ADLC flow against the AI-Native SDLC Playbook]] ruling 1 (Stage 6 headless entry) adopted: seam designed in `technical-planning.md`, not built.

## [2026-10-02] fix | Manual mode: context-load route; no delivered on FAIL

- [[Skills Field Eval 2026-10]] N3: `skills/wiki/SKILL.md` gains a CONTEXT LOAD row and operation (the router's fallthrough). It loads hot + the task's pages, reports briefly, stays out of the way, offers `/adlc` once, and offers save / corrections / wrap-up at the end.
- N2: `feature-tester` and `feature-verifier` fall back to the story's acceptance criteria when no contract exists. `wrap-up` step 5: shipped means a verifier PASS or explicit operator acceptance; a FAIL is never shipped.
- Field test pending.

## [2026-10-02] fix | Relink at epic close; relink.py; auto mode in permissions

- Resolved [[Wiki maintenance edits blocked in ADLC vaults]]: new `skills/wiki/scripts/relink.py`; `adlc` Step 4.3 relinks before deleting the ledger; `wiki-lint` and `wrap-up` point at it; `permissions.md` allows the script, documents auto mode (project `autoMode` is ignored; narrow allow rules skip the classifier) and drops the no-op `Write(path)` rules.
- Field test pending: an auto-mode epic close.

## [2026-10-02] fix | Builder and tester take turns; no snapshot restores

- Resolved [[Parallel builder and tester revert each other's edits]]: `skills/adlc/SKILL.md` Step 2.4 (sequential on shared files, incl. fix rounds), 2.7 (restore rule for the spot-check), 4.4 (general lessons go upstream); a restore rule in the generic tester, verifier and reviewer.
- [[Configurable subagent models per host]] (K8) postponed: low priority, operator.
- Not version-bumped yet.

## [2026-10-02] question | Parallel builder and tester revert each other's edits

- Filed [[Parallel builder and tester revert each other's edits]] (open), from a vault-a story.
- **What happened:** builder and tester ran at once; the tester restored a source file from a pre-run copy and silently undid the builder's edit. The dispatcher caught it.
- **Proposed:**
  - sequential builder/tester dispatch when files overlap (also in fix rounds);
  - undo-own-edit + `git diff` restore in the generic tester, verifier, reviewer;
  - an upstream route for general lessons in the Step 4.4 distill.
- Nothing in the plugin is changed yet.

## [2026-10-02] question | Wiki maintenance edits blocked in ADLC vaults

- Filed [[Wiki maintenance edits blocked in ADLC vaults]] (open), from a vault-a epic close.
- **What happened:** the Step 4.3 ledger delete left 23 dead ledger links on 13 pages. A bulk `sed -i` relink was denied by the auto-mode classifier, so the relink was done by hand, page by page.
- **Proposed:**
  - relink at the epic close;
  - a `relink.py` script to allow-list instead of `sed`;
  - auto-mode guidance in `permissions.md`;
  - fix the template's no-op `Write(path)` rules.
- Nothing in the plugin is changed yet.

Parse recent entries: `grep "^## \[" wiki/log.md | head -10`

---

## [2026-10-02] fix | Plugin 1.0.4; Copilot marketplace and hooks; Cursor shows 13 of 14 agents
- `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json` are now at 1.0.4. A marketplace update does not reinstall a version it already has, so the prompt-hook removal (N1) never reached the Claude Code install.
- In Cursor, `scope-analyst` was missing after today's reinstall. The repo, the pushed copy and the Claude Code install all have 14 agents, and its frontmatter matches the agents that do load. Likely cause: Cursor reused an older cached copy under the same version. Check with `find ~/.cursor ~/Library/Application\ Support/Cursor -name scope-analyst.md` on the Cursor machine after installing 1.0.4.
- Copilot: added `.github/plugin/marketplace.json`. Copilot reads it before `.claude-plugin/marketplace.json`; Claude Code and Cursor ignore it. Its entry sets `version` 1.0.4 and points `hooks` at the new `hooks/copilot-hooks.json`. Copilot does load `hooks/hooks.json` by default, but it parses only JSON from a hook's output, so the plain-text Claude hooks did nothing there. The new file uses Copilot's events: `sessionStart` returns `additionalContext` with hot.md, and `agentStop` returns `decision: block` once when wiki pages changed, skipped while `stop_hook_active` is set. Removed the repo-level `.github/hooks/`: those scripts also printed plain text, so they were no-ops, and the plugin is not developed in Copilot. Updated [[Plugin Hooks]], the wiki-faq requirements page and the glossary. Copilot installs to `~/.copilot/installed-plugins/adlc-marketplace/adlc/` and loads `agents/`, so it also reads `model: sonnet`.

## [2026-10-02] check | SessionStart prompt-hook fix is not installed yet
- After `claude plugin marketplace update adlc-marketplace` and a restart, there were no startup warnings. The installed copy (`~/.claude/plugins/cache/adlc-marketplace/adlc/1.0.3`, from commit c811f3e) still has the prompt hook, though. The marketplace update did not reinstall the plugin because the version is still 1.0.3. So the missing warning does not prove the fix works, and N1 stays open until a version bump is installed.
- The marketplace source is a local directory, yet Claude Code installed a copy into the cache. The plugin does not load in place, which corrects a claim on [[Configurable subagent models per host]].

## [2026-10-02] fix | Remove the SessionStart prompt hook
- `hooks/hooks.json`: removed the `type: "prompt"` entry under `SessionStart`. Claude Code rejects prompt hooks on that event ("no conversation context is available") and showed an error at every startup (finding N1 in [[Skills Field Eval 2026-10]]). The command hook that prints `wiki/hot.md` stays and still runs.
- [[Plugin Hooks]] and the wiki-faq troubleshooting page no longer describe a prompt-type hook.

## [2026-10-02] eval | Skills field eval over three operator sessions
- Sources: three operator transcripts (one Claude Code, two Copilot CLI), reviewed by four parallel read-only reviewers. No project specifics are filed; the transcripts are not ingested into `.raw/`.
- Filed [[Skills Field Eval 2026-10]]. Confirms K1, K2, K3, K5, K6, K7, K8 (K8 strong: a model-unavailable dispatch led to an offer to build inline). 14 new findings; claims about the plugin source were checked in the repo (SessionStart prompt hook, compose-only verifier, tester/verifier missing CLAUDE.md, graphify hot.md overwrite, 0.6 vs 0.7 threshold, "pinned to Sonnet" prose).
- Updated [[Configurable subagent models per host]] with the field evidence. Nothing in the plugin changed yet.
- Operator clarification: working without `/adlc` (implementing a ready story by hand, using `/adlc:wiki` to load context) is a supported mode. N2 was reframed from a routing failure to that use case; the eval page now has a section on it.

## [2026-10-02] question | Configurable subagent models per host
- Trigger: in a Copilot org without Claude models, worker dispatch failed on the hardcoded `model: sonnet` and fell back to a general-purpose agent.
- Filed [[Configurable subagent models per host]] (open): host facts for Claude Code `userConfig`, Cursor `model` / `variables`, Copilot (unverified); a proposed `adlc:setup` + per-machine model file + dispatch-time `model` design; rejected rewriting installed agents as the primary mechanism (lost on update, and dirties the repo in dev mode).
- Nothing built yet.

## [2026-10-02] fix | Cursor marketplace manifest + plugin hooks
- `.cursor-plugin/marketplace.json`: `source` was `"adlc"` under `pluginRoot: "./"`, which resolves to a missing `./adlc/` folder. It is now `"./"` and `pluginRoot` is removed. Version bumped to 1.0.3 here and in `.cursor-plugin/plugin.json`, matching the Claude manifest.
- Plugin hooks moved to `hooks/cursor-hooks.json`, beside Claude's `hooks/hooks.json`, which uses a different format. They now emit the JSON Cursor reads: `sessionStart` → `additional_context` with `wiki/hot.md`; `stop` → `followup_message` on uncommitted `wiki/` changes, only when `loop_count == 0`, so the auto-submitted follow-up cannot loop. The old `.cursor/hooks.json` project hook is removed; plugin development happens in Claude Code.
- Verified: all manifests are valid JSON; hooks tested against this vault, outside a vault, and against a scratch repo with a dirty wiki page (loop 0 → message, loop 1 → `{}`). Not yet installed in Cursor itself.

## [2026-09-16] fix | Bundled BA method docs pointed at reference tables that were never bundled
- Report: 13 of 14 method docs in `skills/wiki/references/ba/` pointed at `references/*.md` files that did not exist; the shift-left `_index.md` pointed at `ATTRIBUTION.md` and `agents/architecture-subagent.md` by bare paths that do not resolve from its folder.
- Root cause (corrected): not a deliberate flattening. The upstream ba-suite source ships 23 reference files (3,928 lines: taxonomies, severity rubrics, INVEST tests, MoSCoW triggers, RTM template, Draw.io XML library). Bundling copied each `SKILL.md` as one method doc and left the tables behind, so every worker that "applied" a method was inferring the rubric. The shift-left upstream is a single `SKILL.md`, so nothing was missing there; only the two path notes were ambiguous.
- Fix (plugin 1.0.3, uncommitted): copied the 23 files verbatim into `skills/wiki/references/ba/references/`; rewrote every pointer (method docs + one cross-ref inside `business-case-anatomy.md`) to the plugin-root path `skills/wiki/references/ba/references/<name>.md`, the form the workers already resolve; `_index.md` documents the folder and says a method applied without its tables reports `INFERRED`; orientation's "each skill has a references/ subdirectory" line rewritten; `ATTRIBUTION.md` paths qualified "at the plugin root" in both `_index.md` files; `ATTRIBUTION.md` mentions the tables.
- Verified: all 23 distinct pointers resolve to a file on disk. (The report counted 24 because two table rows were duplicated.)
- Follow-up: nothing guards against this drift. Candidate: a lint check that every backticked `skills/...` path in `skills/wiki/references/` resolves.

## [2026-09-03] autoresearch | Sharing the Wiki with People
- Questions: 5 total, 5 answered, 0 blocked | Searches: 25 | Fetches: 15 | Pages created: 14 (budget 15)
- Sources found: 8 — [[okf-spec-and-reference-repo]], [[google-cloud-okf-announcement]], [[obsidian-static-publishers-comparison]], [[obsidian-vault-site-generators]], [[git-backed-wiki-platforms-comparison]], [[kovetskiy-mark-readme]], [[github-docs-markdown-wikis-pages]], [[claude-code-large-codebases-docs]]. Concepts: [[Open Knowledge Format]], [[Vault Publishing Topologies]], [[Obsidian Vault Portability]], [[One-Way Publish vs Round-Trip Wiki Sync]], [[Cross-Repo Wiki Access]]. Entity: [[Quartz]] (two subagents wrote it; merged).
- Synthesis: [[Research Sharing the Wiki with People]]; [[Wiki Sharing Patterns]] gained a pointer + pricing refinement.
- Key finding: the OKF "preview" is a one-file proof-of-concept graph viewer, not a wiki; for Confluence-like navigation with git canonical and agent commits live, pilot Quartz v5 (repo-triggered build), keep a CI-mirrored GitHub Wiki as the free-private fallback, publish one-way to Confluence only where readers already live there. Plugin follow-up: `okf_export.py` targets a frozen OKF path — retarget to v0.2.

## [2026-09-03] impl | scope-analyst wired + worker toolset clauses + operator profile + lint checks (plugin 1.0.1)
- **`scope-analyst`** (new worker, census / reconcile, operator-authored 2026-08-25) wired into `/adlc` (Step 1a census only when scope is unknown; Step 8a reconcile after close), `technical-planning.md` (pipeline step 0 + reconcile loop), `permissions.md`, `modes.md`, wiki-faq workflow + glossary, README, root AGENTS.md subagent table (now lists all 14).
- **Worker clauses** from [[Integrate the wiki toolset into the ADLC workers]]: "use the shipped instrument" (builder, tester, verifier), "filing in the vault" (tester, reviewer, verifier, doc-writer), reviewer dimension 7 *instrument reinvention*. Dispatcher rules added: name the instrument not the property; effort tracks irreversibility / blast radius (unit = the claim); done-condition per dispatch; workers file in the vault's dialect. Vault `AGENTS.md` template gained a **Filing conventions** table (the manifest) incl. `census/`.
- **Root cause of "`references/ba/` does not exist"**: bare relative path resolved against the vault root; docs verified present in the installed plugin cache. `ba-suite-subagent`, `ba-export-subagent`, `architecture-subagent` now resolve the plugin root and must report `INFERRED` loudly.
- **Operator profile** ([[Operator profile - learn engagement style from corrections]]) — smallest useful version: `skills/wiki/references/operator-profile.md` (template, correction classes, rules, effort-per-claim), seeded at ADLC scaffold / `/adlc` Step 0, ledger `engagement:` knob, interjections logged, `/adlc distill` proposes, `wrap-up` 7a appends.
- **`wiki-lint`** 12a story ↔ feature back-links (both directions), 12b stale denominators, 12c ambiguous basenames.
- Open-task check: plugin reinstall under the new name is **done** (`adlc@adlc-marketplace` 1.0.1 installed from the directory marketplace); GitHub repo + local dir are still `claude-mem`; agent redeploy to service repos still pending.

## [2026-09-03] ingest | Anthropic AI-Native SDLC Playbook (Claxton, 2026-08-21)
- `.raw/claude-ai-native-sdlc-playbook.md` (curl + HTML→Markdown, `sd-s1…s6` anchors kept) → [[claude-ai-native-sdlc-playbook]] (source) + [[AI-Native SDLC Playbook vs ADLC]] (comparison: stage map, vocabulary map, gaps) + [[Review the ADLC flow against the AI-Native SDLC Playbook]] (open task, Stage 6 first). Operator ruling recorded: typed wiki records stay; no `intent.md` / `spec.md` / `plan.md` common-name files; the playbook is the external vocabulary for ADLC.

## [2026-07-17] concept | Agentic Orchestration Levels (operator synthesis)
- New draft page [[Agentic Orchestration Levels]]: four-level adoption ladder (0 chat session → 3 orchestrator / Mode ADLC with grilling gate). Operator pinned the endpoints; levels 1–2 interpolated from the Day-1 spectrum — flagged with a `[!gap]`.

## [2026-07-17] rename | claude-mem → adlc (plugin 1.0.0)
- Project renamed and repositioned as the **ADLC harness**: knowledge substrate → role skills → delivery orchestration → project bindings. README rewritten; marketplace now `adlc-marketplace`; skill namespace `adlc:`. Historical wiki pages keep the old name (this entry is the record). [[Plugin Hooks]] renamed from "Claude-mem Hooks" (live-linked from skill docs). Commit `b45f996`.

## [2026-07-17] impl | git-flow branch topology reference
- New `skills/wiki/references/git-flow.md`: session wiki branches (`wiki/<epic-id>`), code-only service PRs (free in the multi-repo topology), Mode B worktree seam, review-by-reading-not-merging rule, singleton single-writer rule. Wired into `/adlc` Step 0 run policy and `wrap-up` commit rules; `git-setup.md` gains the `linguist-generated` block. Commit `625b15b`.

## [2026-07-17] impl | OKF bundle export + lint conformance
- `skills/wiki/scripts/okf_export.py` renders the vault as a Google Open Knowledge Format v0.1 bundle (frontmatter mapping, wikilinks → relative md links; test run: 91 pages, 806 links). `wiki-lint` check 6 now notes `type` as the OKF-required field. Sharing tiers: git intra-team ([[Wiki Sharing Patterns]]), OKF bundle inter-team. Commit `b82f425`.

## [2026-07-17] ingest | Google Day-1 vibe-coding whitepaper (Osmani/Saboo/Kartakis, 2026-05)
- `.raw/Day_1_v3.pdf` → [[vibe-coding-new-sdlc-day1]] (new source) + [[Harness Engineering]] (new concept). Updated: [[Andrej Karpathy]] (agentic-engineering coinage), [[Context Engineering for Coding Agents]] (six types, static/dynamic, financial lever), [[Context Rot]] (skills as the fix), [[Google ADK]] (Agents CLI). References the operator-authored [[Agentic Orchestration Levels]].

## [2026-07-08] eval + fix | Graphify suite G1–G5: three real defects in graphify-update found and fixed
- Runner: `skills/graphify-ingest/evals/run-evals.sh` (G1 ingest → G2 query → G3 path → G4 explain → G5 update) over the `demo-app` fixture, owner-run locally. First attempt failed on harness permissions (`claude -p` can't answer approval prompts) — fixed with `--add-dir` + `--dangerously-skip-permissions` on the throwaway workspace; G3/G4 graders hardened against prompt-echo false positives.
- **G1–G4 PASS** after harness fix. G5 FAIL was genuine: the eval agent refused to commit a degraded graph and diagnosed `update.py`:
  - **DEFECT: cross-boundary edge destruction** — pruning changed-file nodes removes edges into unchanged files, which isolated re-extraction can't rebuild (101→85 edges; 22 edges around the most-connected node lost). *Fixed*: boundary edges snapshotted before prune and restored post-merge when both endpoints survive. Caveat noted: a deleted call in a changed file can be resurrected until the next full rebuild.
  - **DEFECT: `docs_changed` never pruned** — doc-derived nodes were purely additive; removed concepts lingered forever. *Fixed*: docs_changed added to the prune set.
  - **DEFECT: vault-meta docs pollute the graph** — 16 AGENTS.md nodes broke Jaccard label inheritance for 6/8 clusters. *Fixed*: AGENTS.md/CLAUDE.md/wiki//.raw/ filtered from semantic chunks and prune set.
  - Also noted by the agent: `save_manifest()` at the end of a degraded run would have silently locked in the loss on the next run — mitigated by the edge-restoration fix; full-rebuild reconciliation stays in skill guidance.
- G5 rerun pending post-fix. The refusal behavior itself (verify before commit, restore baseline, report) is exactly the Generator-Evaluator posture we want — worth noting in [[graphify-integration]].
- **G5 PASS (rerun #2, after plugin refresh)**: fixed update.py confirmed live — "22 cross-boundary edges snapshotted and restored", AGENTS.md nodes filtered (13 dropped), graph 55 nodes / 107 edges, 3 labels inherited + 2 deliberately corrected for member drift. Grader amended: asserts the *inheritance mechanism* (≥1 verbatim carry-over, no placeholders, edge-restoration evidence) instead of ≥50% name immutability — the skill's own guidance tells Claude to rename drifted labels, so verbatim-majority was testing against design intent. Runner gained `--grade-only` for free regrades. **Graphify suite: G1–G5 all PASS.**
- **G5 rerun #1 (post-fix) still failed — two lessons.** (1) *Stale-plugin trap*: the skill executes scripts from the **installed plugin**, not the dev checkout, so the update.py fixes never ran; any script fix needs `claude plugin marketplace update claude-obsidian-marketplace` before re-evaling. (2) **DEFECT #4: file-node ID mismatch** — ingest slugs file nodes from project-anchored paths (`services_order_service_py`) while update passed bare relative paths (`order_service_py`), silently renaming file nodes mid-graph. *Fixed*: update.py anchors all paths to PROJECT before extract(). Runner now also `git checkout -- graphify-out` before each G5 attempt so failed updates can't poison the next run's baseline.

---

## [2026-07-08] eval | Wave-2: large-vault wiki-query/wiki-lint cases — all pass, still non-discriminating on Sonnet
- Fixture: generated 58-page vault + `index.json`; defects variant seeded a stale-claim contradiction (EU Card Processing vs PayFlow), near-duplicate retry pages, an index gap (Token Bucket), and a buried dead link (Adaptive Concurrency).
- wiki-query multi-hop: **5/5 both arms** (skill used the grep-locate large-vault path, 6 files read). wiki-lint subtle: **5/5 both arms** — both also caught an unseeded fixture-generator typo (`type: entitie`). Skill run used 16% fewer tokens via subagent delegation.
- Conclusion filed: query/lint correctness doesn't discriminate on Sonnet at this scale; measurable skill value is process (token efficiency, delegation, report structure). Discriminating evals need Haiku runners (pm-layer's approach) or 300+ page fixtures.
- Graphify eval suite deferred to local run (`graphifyy` not installable in sandbox); evals.json scaffolds ready.

---

## [2026-07-08] impl + eval | autoresearch v2.2: parallel dispatch + budget partitioning (iterations 2–3)
- Quick fixes: wiki-ingest frontmatter reference repointed to `../wiki/references/frontmatter.md`; program.md now states `_index.md`/meta files don't count against `max_pages`.
- **Iteration 2** (parallel dispatch, max 4 concurrent): wall time −34% (fresh) / −22% (resume) vs sequential — but both runs **blew the 15-page budget** (23 and 18 pages): parallel subagents can't see each other's page counts. Eval caught it (fresh 6/7).
- **Iteration 3** (budget partitioning: per-question cap = floor(remaining ÷ open questions), min 2, recomputed between batches; research-subagent now takes an explicit page cap and stops filing at it): **7/7 + 7/7**, 13/15 pages both runs, wall time still ~30% under sequential.
- Also fixed a latent write-race: research-subagent no longer updates `_index.md` files — all shared/index files are caller-owned.
- [[Plan-Driven Research Loop]] updated (parallel batches + write-contention rule). Viewer: `review-autoresearch-iteration3.html` in session outputs.

---

## [2026-07-08] eval | pm-layer E1–E8 all PASS (owner-run, local claude CLI)
- `run-evals.sh` executed on the owner's machine after wave-1: **8/8 PASS** (E1–E8). Wave-1 coverage now complete for all five targeted skills.
- Eval scaffolding for all 17 skills committed as `d88c0d2`.

---

## [2026-07-08] eval | Wave-1 skill-creator eval pass: autoresearch, wiki-ingest, wiki-query, wiki-lint
- Harness: 18 subagent runs (8 test cases × with-skill + baseline; autoresearch baseline = v1 from `d6203be`, rerun after a snapshot contamination was caught), programmatic grading, benchmark aggregation, static review viewers.
- Results (with-skill vs baseline pass rate): autoresearch **100% vs 92%** (v1 fails resume close-out — leaves the `_plan` file), wiki-ingest **100% vs 76%** (baseline misses `.manifest.json` delta tracking and log-prepend convention), wiki-query **100% vs 100%**, wiki-lint **100% vs 100%** (ties — evals non-discriminating at this vault size; harder wave-2 cases registered).
- v2 autoresearch main-thread tokens **~40% lower** than v1 (96.5k vs 155k — subagent isolation working as designed) at higher wall time (dispatch overhead; parallel-dispatch of independent questions filed as an improvement candidate).
- `evals/evals.json` scaffolded for **all 17 skills** (wave-1 four carry graded assertions; graphify set needs a fixture code project; pm-layer runner needs local `claude` login).
- Artifacts (session outputs, not committed): 4 static review viewers + benchmarks under `skill-evals/`.

---

## [2026-07-08] research + impl | OpenManus evaluated; autoresearch v2 (plan-driven loop) implemented
- Research question: can OpenManus make claude-mem an autonomous agent over APIs? Verdict: reject as runtime (Agent Skills not portable; project semi-dormant since 2025-04), adopt planning patterns. Headless runtime → Claude Agent SDK (future `feat/headless-agent`, FRs pending); interop → future vault MCP server (deferred).
- Sources: [[openmanus-repo]] (PlanningFlow, is_stuck, max_steps — read from source), [[agent-sdk-comparisons-2026]] (SDK vs ADK, medium confidence).
- Pages created: [[Research OpenManus for claude-mem]] (synthesis), [[Plan-Driven Research Loop]], [[OpenManus]], [[Claude Agent SDK]], [[Google ADK]], [[openmanus-repo]], [[agent-sdk-comparisons-2026]].
- Implemented: `skills/autoresearch/SKILL.md` v2 — persisted plan artifact (`wiki/questions/_plan Research [Topic].md`, statuses `[ ] [→] [✓] [!]`), question-driven loop, `research-subagent` dispatch per question, no-new-sources stuck rule, per-question budgets in `references/program.md`; new `agents/research-subagent.md`; AGENTS.md + README tables updated; plugin 0.8.0.
- Deviation: implemented per owner instruction without skill-creator eval pass — evals registered as an open question.

---

## [2026-07-08] fix | DEFECT-001 closed: /project-profile now augments an existing AGENTS.md
- `skills/project-profile/SKILL.md` Step 5 branches: no existing file → template as before; existing `AGENTS.md` → **augment path** (split into `##` sections, refresh the seven skill-owned sections, `Conventions`/`Code Generations` as a deduped union, preserve every foreign section verbatim in order).
- Step 1 reframed to "back up and augment" (default cancel); Step 7 backs up to `AGENTS.md.bak` (`.bak.N` if taken) before writing; Step 8 logs an augment variant; hard rule 6 added ("never drop a section you don't own"); modes table + known-limitations note updated.
- [[Project Profile Skill Suite]] → Known Defects: DEFECT-001 marked **Fixed** with the approach; the ⚠️ on the first-run flow flipped to ✅. Dedicated `--refresh` (section-level diff) still deferred; the data-loss regression is closed.

---

## [2026-07-08] defect | DEFECT-001: /project-profile first-run overwrites existing AGENTS.md
- Filed in [[Project Profile Skill Suite]] under "Known Defects" (this vault has no `defects/` folder).
- Discovered during a `/project-profile` first-run on a brownfield service repo whose existing `AGENTS.md` carried `wiki/` + ADLC topology sections; on "back up and proceed" the first-run replaced them with mechanical-only output.
- The design spec says "augment rather than replace" (first-run flow, step 1) and Step 1 even passes `existing_agents_md` to the scanner, but composition writes from a fixed template and never merges the existing content back in — so unrecognized sections are dropped.
- Severity: High (data loss). Workaround: manual merge from the `.bak` file. Fix direction: diff/merge into the existing file, preserving unknown sections until `--refresh` mode lands.

---

## [2026-07-04] review | ADLC field review captured: [[ADLC Field Review Findings]]
- Reviewed a production two-wiki ADLC setup end-to-end (genericized — no project names): flow-trace over both wiki logs + ~24 feature plans, duplication analysis (a/b/c classification), per-repo usage ledgers. Two parallel Explore workers (~240K subagent output); main context got only the condensed reports.
- Headline findings filed: the pipeline ships but **inverted** (code-first, BA registered after prod; unregistered local IDs the failure mode); the handoff seam leaks (zero requirement-ID references in plans, re-derivation of context the plan should carry — the `architecture-subagent` template enforces exactly what the manual substitute skipped); records must be pages not prose (verdicts were narrative-only; two "not implemented" pages contradicted shipped reality — the plan-rot trap live); duplication ~6–8% by volume / 25–30% hard in the shared layer (single-source formulas + decision rationale); efficiency operator-set (48–66% delegation on pipelined features vs 4% on a main-thread marathon; harness bounds variance, operator sets the mean).
- Same session (not wiki-filed, in project repos): harness alignment applied to three service repos — reviewer agents added where missing, verifiers now write record pages, coverage ledgers, tier-2/3 dispatcher rules, `.gitattributes` union merge, mission-control seeded in the ADLC vault, `index.json` + `usage.md` generated.

---

## [2026-07-04] impl | Token-usage rollup: meta/usage.md generated at wrap-up
- Operator asked to keep an eye on token consumption and what drives it. New `skills/wrap-up/scripts/usage_report.py` (zero-dep): parses the host's Claude Code transcripts (`~/.claude/projects/<slug>/`), dedupes streamed usage by `requestId`, filters `<synthetic>` placeholder entries, attributes subagent runs via their `.meta.json` sidecars, and writes `wiki/meta/usage.md` — cumulative session ledger (rows survive transcript GC) + top-consumer / per-model / per-subagent-type tables.
- Wired: `wrap-up` step 7 refreshes it alongside `index.json`; `mission-control.md` documents it as the third derived meta page (host-local: each teammate regenerates from their own transcripts; going stale on non-Claude-Code hosts is expected, not drift).
- Dogfooded on this vault: 10 sessions, ~1.3M output / ~5.2M cache-write / ~294M cache-read tokens; top consumer = the May bootstrap session (466K output), subagent fan-out peaked at 63% of output in the 2026-07-03 ingest session.

---

## [2026-07-04] wrap-up | Completed interrupted sync for the two post-commit increments
- Trigger: operator "check latest changes; last wrap-up might not have finished". Finding confirmed: the pm-layer-evals and RLM-follow-ups increments were built and logged but never synced — [[hot]] still listed both as "remaining planned".
- Reconciled: [[hot]] rewritten (uncommitted-state flagged), [[overview]] last-activity + shipped/planned lists updated, [[RLM-Optimized Wiki Querying]] flipped `developing` → `implemented` (index.json item marked built — the plan-rot rule), `wiki/index.json` regenerated post-edits.
- Left for the human: commit the two increments on `adlc`; optional E1 golden-case run on the default model.

---

## [2026-07-04] impl | pm-layer evals E1–E8 encoded (fixtures + runnable runner)
- The eval matrix from [[Product Management Layer Skill]] is now runnable: `skills/product-management-layer/evals/` — `cases/E1..E8.md` (Prompt + Must match / Must not match regexes per case), `fixtures/governance/` (coherent portfolio: 2 approved pairs, underused Arize sub, ungoverned zero-utilization FlowMetrics, empty trigger log; `{{PLUS_45D}}`-style dates substituted at run time so near-expiry never goes stale), `run-evals.sh` (throwaway workspace per case, one `claude -p` turn, grades transcript + registry diff), README.
- Mechanics verified with a stub model (pass path, fail path, must-not path, `--grade-only`, comment filtering). Real smoke runs: **E5 PASS** on haiku (no Gate 0 artifacts in an ADR request — the negative trigger holds). **E1 FAIL on haiku** — a genuine catch, not a runner bug: haiku fired the sunset trigger but skipped `under-review` and the never-transfer invariant. Golden-case verdict on the default model recorded separately below if run.
- Grading design note: negative assertions grade against transcript + registry **diff** (not raw registry) so fixture text can't false-trip them; E6's escalation regex tightened after the stub exposed "governance" matching diff file paths.

---

## [2026-07-04] impl | RLM follow-ups: index.json locator + sub-answer caching
- Closed the Phase 12 open items from [[RLM-Optimized Wiki Querying]]. New `skills/wiki-query/scripts/build_index_json.py` (zero-dep, flat-YAML-subset parser): generates `wiki/index.json` — a machine-readable locator mirror (path, type, status, tags, ADLC trace IDs per page; `--services` includes code wikis). Verified on this vault: 83 pages. Locator, not content: trust it to find, never to answer.
- `wiki-query` large-vault mode: Locate step now checks the `questions/` answer cache first, uses `jq` over `index.json` when present; new step 5 files each recursion sub-answer to `questions/` with a `scope:` frontmatter line (future queries grep-hit it and skip the recursion); new cache-staleness guardrail (cited page newer than cache → re-derive).
- Wired freshness: `wrap-up` step 7 regenerates `index.json` when present; `wiki-lint` check 8a (SKILL) + check 14 (subagent) flag a stale `generated` stamp and stale cached sub-answers.

---

## [2026-07-04] wrap-up | Session end sync + commit (tier 3 + graphify grounding)
- Trigger: operator "wrap up and commit". Scope: this vault only (plugin repo; no `services/` checkouts).
- Rollups reconciled: [[overview]] last-activity line covers both increments; planned list already trimmed to pm-layer evals + RLM→wiki-query. [[index]] unchanged (no new wiki pages — the session's output is harness files + `references/mission-control.md`). [[hot]] rewritten.
- Committed on `adlc` in one commit: metrics seam / mission-control (1 new reference + 7 wired files) + graphify grounding for workers (6 agent/reference files) + wiki bookkeeping.
- Follow-ups for the human: **redeploy `agents/*.md` snapshots to service repos** (now carrying graphify grounding; one repo lacks feature-reviewer); run `/graphify-ingest` once in service repos without a graph; seed `meta/mission-control.md` + `meta/ba-activity.md` in existing ADLC vaults; `.gitattributes` two-liner in existing project vaults; `plugin.json` 0.3.0→0.4.0. Queued: pm-layer evals E1–E8, RLM→wiki-query.

---

## [2026-07-04] impl | Workers ground in the graphify layer (pre-redeploy)
- Before redeploying agent snapshots to service repos: ADLC workers now leverage graphify data where a service carries it. New **Code graph grounding** section in `technical-planning.md`: graph for *finding* (connections, callers, blast radius — zero LLM cost), code for *asserting*; on disagreement the code wins and the worker reports staleness; freshness is the dispatcher's job (`/graphify-update` post-verify pre-commit, in the dispatch packet when present); `wrap-up` step 3 refreshes graphs of changed repos.
- Bash-capable workers got a self-contained CLI step (pinned-python `python -m graphify query --budget 1500`): `feature-builder` (orient step 2 — definition sites / callers / community before survey), `feature-reviewer` (step 3 blast-radius check — callers outside the diff, the missed-call-site bug class), `feature-tester` (step 2 — routes/components the scenarios exercise + neighboring specs to extend).
- Bash-less workers use the readable layer (`wiki/code/_COMMUNITY_*.md`, `GRAPH_REPORT.md`): `architecture-subagent` (new step 2 — module map / god nodes / seams before grep-grounding) and `doc-writer` (step 3 — locate routes fast, confirm in source).
- All agent steps are self-contained (no plugin-relative paths) so the snapshots work standalone in service repos. `feature-verifier` deliberately untouched (runtime verification; the graph adds nothing there).
- Uncommitted, same session as the tier 3 metrics seam below.

---

## [2026-07-04] impl | Harness tier 3: metrics seam / mission-control
- Built the last planned harness item: **`references/mission-control.md`** (new) specifies two derived pages in an ADLC vault's `meta/` — `mission-control.md` (operator's async board: in-flight table with stages, release readiness against the literal bar, defect-route table, milestone status, open human gates; dispatcher updates a row at every stage transition) and `ba-activity.md` (cost rollup from `produced_by` / `feature` / `effort_estimate` frontmatter, grep-first, refreshed at wrap-up; "Not counted" line is the seam's own health check). Both derived — records always win, same principle as the coverage ledger. Optional Obsidian Base for humans.
- Wired in: `technical-planning.md` new dispatcher rule (board row per stage transition); `wrap-up` step 6 reconciles both pages; `wiki-lint-subagent` check 13 (missing `produced_by`, board rows contradicting records, board staleness); `team-sync.md` merge rule (regenerate-don't-merge, like hot.md); `modes.md` + `ba-suite-pipeline.md` metrics-seam stubs upgraded from "(build later)" to pointers; `wiki/SKILL.md` scaffolds both pages for ADLC and refreshes the ledger in the initial-pass integrate step.
- Origin: mission-control operator UX from [[yt-alvoeiro-multi-agent-architecture]] ("budget/progress visibility" gap); the rollup target from the ADLC operating model ("deliverables produced vs BA/QA/PM time replaced").
- Not committed (operator gates commits). Still queued: pm-layer evals E1–E8, RLM→wiki-query; human follow-ups unchanged (agent redeploy to service repos, `.gitattributes` in project vaults, `plugin.json` bump).

---

## [2026-07-04] wrap-up | Session end sync + commit
- Trigger: operator "commit this and wrap up". Scope: this vault only (plugin repo; no `services/` checkouts).
- Rollups reconciled: [[overview]] last-activity line and "Planned / not yet built" updated (tier 2–3 backlog → only metrics seam / mission-control remains planned). [[hot]] rewritten for the tier 2 session; [[index]] unchanged (no new pages this session — all edits were harness files).
- Committed on `adlc` in one commit: 8 harness files (tier 2 + ingest video/language), `.gitattributes` (merge=union), `git-setup.md` scaffold addition, wiki bookkeeping (hot / log / overview).
- Follow-ups for the human: redeploy `agents/*.md` to service repos (stale snapshots; one lacks feature-reviewer); add the two-line `.gitattributes` to existing project vaults by hand; `plugin.json` 0.3.0→0.4.0 bump; queued work — metrics seam / mission-control, pm-layer evals E1–E8, RLM→wiki-query.

---

## [2026-07-04] impl | Harness tier 2 + wiki-ingest tier 3 (video + language)
- Implemented the tier 2 backlog from [[hot]]: **grilling gate** before Gate 1 approval + **milestone holistic verification** (cross-feature journeys, fresh-target re-verify, unscoped suite) + **verifier-FAILs→backlog** dispatcher rule (`conditional — fix pending`; ENV_MISMATCH / NEEDS_SIGN_IN = operational, not defects) in `references/technical-planning.md`.
- **Vertical-slice rule** in `references/ba/ba-user-story-factory.md`: Step 2.5 tracer-bullet check (horizontal layer-stories fail; Technical Enabler needs justification), DAG quality bar on the dependency map, new quality gate.
- **Assertion-coverage ledger**: `feature-tester` step 7 maintains `coverage/_index.md` (one row per contract scenario; derived — contract + spec win) + report field; documented in `references/concerns/qa.md`.
- `wiki-lint-subagent`: 2 new checks — FAIL records / bug pages without a backlog item (critical), coverage-ledger drift. `wrap-up` step 4 now reconciles the defect route (bugs page + backlog item per FAIL).
- Tier 3 partial: `wiki-ingest` gained a **Video / YouTube ingestion** path (yt-dlp subs-only capture, VTT cleaning, proper-noun caveat) and a **Canonical Language** rule (wiki pages in vault language; `.raw/` never translated; `source_language:` frontmatter).
- Closed wrap-up follow-up #2: `wiki/log.md merge=union` — `.gitattributes` created in this repo, and `references/git-setup.md` now scaffolds it into every new vault (scaffold step 8 reads that doc). Other existing project vaults still need the two-line file added by hand.
- Remaining backlog: metrics seam / mission-control (tier 3), pm-layer evals E1–E8, RLM→wiki-query, redeploy stale agent copies to service repos.

---

## [2026-07-03] wrap-up | Session end sync
- Trigger: operator "wrap up". Scope: this vault only (plugin repo; no `services/` checkouts). Tree was clean — all session work already in 3 commits on `adlc` (harness hardening `bc511a3`, team-sync `0278002`, 5-talk ingest `59449d5`).
- Rollup reconciliation (per the new wrap-up step 6): rewrote [[overview]] — it still described the April demo-seed vault ("26 pages, seed content") while the vault is the claude-mem design wiki at 80 pages; also removed two dead canvas links. Fixed [[index]] header metric (ambiguous "Sources ingested: 9" → "Source pages: 23"); bumped log frontmatter date.
- Follow-ups for the human: redeploy updated `agents/*.md` to service repos (stale `.claude/agents/` snapshots); add `log.md merge=union` `.gitattributes` to project vaults; tier 2–3 harness backlog in [[hot]]; pm-layer evals E1–E8 still not encoded.

---

## [2026-07-03] impl | Harness hardening (audit-driven + tier 1) + team-sync protocol
- Audited the ADLC harness against two production vaults' decision/verification trails (2 Explore agents). Failure clusters: tester env-precondition assumptions, verifier env-dependent PASSes + stubbed-integration "VERIFIED" + dev-artifact false reds, planner doc-first claims falsified against code, log.md bloat (~7k lines), false completion claims.
- Applied fixes across `agents/feature-{builder,tester,reviewer,verifier}.md`, `agents/{architecture,ba-suite}-subagent.md`, `agents/wiki-lint-subagent.md`, `skills/wrap-up/`, `references/{technical-planning,shift-left/_index}.md`: target fingerprint + ENV_MISMATCH, "Not exercised" stub list, restart-once protocol, records-as-pages, preconditions-are-code, honest tag flips, code-grounding `[UNVERIFIED — from docs]`, dispatcher re-verify + readiness bar.
- Tier 1 (from the 5-talk cross-check): Evidence (commands + exit codes) + "Left undone" fields on all 7 worker reports with a dispatcher blocking rule; `tools:` allowlists on all 7 workers; push-standards-to-reviewer; review loop capped at 3 rounds; plan-doc archival step in wrap-up. Model split encoded: Sonnet workers draft, dispatcher (session model) orchestrates + re-verifies.
- New: `references/team-sync.md` — multi-role / multi-wiki state sharing (git as state bus, role → concern ownership, pull-first / wrap-up-last, `log.md merge=union`, hot.md regenerate-don't-merge, machine-local `services/` symlinks, status fields as the shared state machine). Linked from modes.md + [[Wiki Sharing Patterns]].
- Improvement backlog (tiers 2–3) recorded in [[hot]]: verifier-failures→backlog, milestone holistic verify, grilling gate, vertical-slice rule, YouTube capture path in wiki-ingest, assertion-coverage ledger, metrics seam.

---

## [2026-07-03] ingest | Full Walkthrough: Workflow for AI Coding (Pocock, AI Engineer)
- Source: `.raw/yt-pocock-ai-coding-workflow.md` → [[yt-pocock-ai-coding-workflow]]. Created: [[Grilling Session]], [[Ralph Wiggum Loop]], [[Vertical Slices for Agent Tasks]], [[Deep Modules]], [[Matt Pocock]]. Updated: [[Context Rot]] (smart/dumb zone, ~100K marker, clear-over-compact), [[Context Engineering for Coding Agents]] (push-vs-pull standards, fresh-context review, model tiering, doc rot as anti-context), [[AGENTS.md]] (near-empty always-on file, pull-first counterpoint), [[Compounding Knowledge]] (contradiction callout: doc rot vs compounding — plans rot, as-built knowledge compounds), [[index]], sub-indexes. Key insight: the human's leverage is at alignment (grilling) and QA; implementation becomes an AFK loop over a vertical-slice issue DAG, and the repo's feedback-loop quality — not the model — is the ceiling on agent output.

---

## [2026-07-03] ingest | The Multi-Agent Architecture That Actually Ships (Alvoeiro, AI Engineer)
- Source: `.raw/yt-alvoeiro-multi-agent-architecture.md` → [[yt-alvoeiro-multi-agent-architecture]]. Created: [[Multi-Agent Communication Taxonomy]], [[Validation Contract]], [[Structured Handoff]], [[Factory]], [[Luke Alvoeiro]]. Updated: [[Generator-Evaluator Pattern]] (missions production case, cross-provider evaluators), [[Context Engineering for Coding Agents]] (clean-context workers, serial execution), [[index]], sub-indexes. Key insight: multi-day autonomous delivery works when correctness is defined before code (validation contract), state travels via structured handoffs with exit-code evidence, validators never see the code, and features run serially with only read-only ops parallelized.

---

## [2026-07-03] ingest | AI Agent Memory: from RAG to Wiki LLM to Graphify (Orlov, YouTube)
- Source: `.raw/yt-orlov-ai-agent-memory-wiki-llm.md` → [[orlov-rag-wiki-llm-graphify]]. Created: [[Orlov]]. Updated: [[Andrej Karpathy]] (vibe-coding coinage + flagged unverified "joined Anthropic" claim), [[Wiki vs RAG]] (three-waves framing), [[graphify-integration]] (external claims: video/audio inputs, 50–70x savings claim, small-project caveat), [[Contextual Retrieval]] (chunk-as-assertion heuristic), [[LLM Wiki Pattern]] (adoption beyond Claude stack), [[index]], sub-indexes. Key insight: the wiki pattern is being independently reproduced on non-Claude stacks (Antigravity + Gemini) and pitched to lay audiences as the successor to RAG, with graphs as the third wave.

---

## [2026-07-03] ingest | The Future Is Domain-Specific Agents (Schroeder, AI Engineer)
- Source: `.raw/yt-schroeder-domain-specific-agents.md` → [[yt-schroeder-domain-specific-agents]]. Created: [[Domain-Specific Agents]], [[Justin Schroeder]], [[StandardAgents]]. Updated: [[Context Engineering for Coding Agents]] (composition-over-inheritance section), [[Context Rot]] (DSA as architectural fix), [[index]], all three sub-indexes. Key insight: composition of small complete agents (own prompt/tools/history under a coordinator) beats inflating one agent's context — claimed >80% token efficiency, small-model viability, capability limits by construction; prediction: 2027 = year of multi-agent orchestration.

---

## [2026-07-03] ingest | After the AI Hype — What's Real, and What's Next (Campbell, NDC 2026)
- Source: `.raw/yt-campbell-after-ai-hype.md` → [[campbell-after-ai-hype]]. Updated: [[Generator-Evaluator Pattern]] (GPT-5 LLM-judge failure case), [[Product Management Layer Skill]] (vendor-volatility evidence), [[index]], [[sources/_index]]. Key insight: the first real LLM product impact was the agentic issue→PR→argue→accept loop — but same-model evaluation rubber-stamps garbage and half the 2025 agentic tools are already gone.

---

## [2026-07-03] eval | Product Management Layer skill — 4/4 pass + 5 fixes
- Role-played E1 (Embrace.ai sunset, golden), E2 (buy-vs-build + owned Arize asset), E5 (negative: ADR request), E6 (cross-trigger: buy inside shift-left escalates up) against the actual skill files via a subagent. Verdict: **PASS 4/4** — disjoint-vocabulary contract + non-transferability + buy-vs-build option set enforced as hard rules on both sides.
- Applied 5 minor fixes: (1) retroactive intake when a sunset/acquisition trigger hits an in-use *ungoverned* tool (was a silent no-op — the real E1 edge); (2) reworded §2 "automatically" to name the VENDOR-REVIEW gate (Anti-Magic self-conflict); (3) spelled out "open a NEW ApprovalEntry for the replacement" in the migration checklist; (4) added rationalization trigger phrases ("why are we still paying for X", "do we still need X", "consolidate our tools"); (5) clarified a mode's linked parts = one gate.

---

## [2026-07-03] impl | Product Management Layer skill shipped
- Built `skills/product-management-layer/` the claude-mem way (not the plan's absent skill-creator toolchain): `SKILL.md` (135 lines, pushy description w/ trigger phrases; On Init, 5 modes INTAKE/VENDOR-REVIEW/BUY-VS-BUILD/COMPLIANCE-SCOPE/REGISTRY-STATUS, domain invariants, ID scheme, handoffs) + `references/reference.md` (10 artifact templates). Auto-discovered via the plugin manifest — no plugin.json edit.
- Registry persistence (plan P3.6) resolved: Markdown under `wiki/governance/` when a vault exists, else `docs/governance/`; decision-log append-only.
- Handoffs wired: down (approved intake → shift-left Gate 1 packet w/ trace IDs), up (shift-left escalates here), sideways (evidence → solutioning). Vocabulary kept disjoint.
- [[Product Management Layer Skill]] flipped planned → implemented; README Skills table updated. NOT done: encoded E1–E8 eval harness, PlantUML diagrams, formal Gates 1–4 docs (documented as next steps).

---

## [2026-07-03] patch | shift-left advisor — Gate 0 governance escalation
- Companion change for [[Product Management Layer Skill]]: added a "Governance Escalation (Gate 0, up)" section to the bundled `shift-left-engineering-advisor.md` so vendor/tool/buy-vs-build/subscription/compliance/shelfware questions route **up** to the planned pm-layer skill (satisfies eval E6), keeping vocabularies disjoint; documented the down-handoff (approved intake → Gate 1 with trace IDs).
- Also fixed a dead `reference.md` link (dropped when shift-left was bundled) → `_index.md` + `technical-planning.md`; added a 5th ADLC override note in the bundle `_index.md`.
- Repo reality: shift-left is a bundled method doc read by `architecture-subagent`, not a standalone installable skill — no package/install/eval cycle (the plan's Phase 5b tooling is absent here); frontmatter `description` is vestigial, so no trigger regression.

---

## [2026-07-03] plan | Product Management Layer Skill (Gate 0 governance)
- Filed [[Product Management Layer Skill]]: new planned skill layering **above** [[shift-left-engineering-advisor]] — use-case intake/approval registry, vendor lifecycle + re-review triggers, buy-vs-build TCO, per-use-case compliance scoping, shelfware detection, portfolio STATUS. Bidirectional handoff (up: shift-left escalates vendor/tool Qs here; down: approved intake → shift-left Gate 1).
- Raw governing plan saved immutable at [[pm-layer-execution-plan]] (`.raw/`): 6 phases, Gates 1–4, 8 FRs, 8 evals (E1 golden = Embrace.ai sunset), built via ai-agent-builder + skill-creator.
- Main risk: trigger collision with shift-left → disjoint vocabulary + negative evals E5/E6 + description optimization. Companion shift-left patch is its own skill-creator mini-cycle.
- Index count 60 → 61.

---

## [2026-06-28] impl | Graphify Relative Paths (Phase 13 done)
- Implemented per [[Graphify Relative Paths]]: `to_rel()` helper in merge.py / update.py / regenerate.py rewrites node `source_file` to project-root-relative before graph.json is written. update.py prune compares relative (auto-migrates old absolute graphs). Subagent + ingest SKILL docs updated. Query skills unchanged (print stored relative paths).
- Verified: py_compile OK on all three scripts; to_rel unit-tested. Deterministic Python relativization chosen over LLM path math in the subagent.

---

## [2026-06-28] plan | Graphify Relative Paths (multi-member portability)
- Filed [[Graphify Relative Paths]]: committed graphify artifacts (graph.json source_file, GRAPH_REPORT.md, wiki/code/*) store machine-absolute paths that break for teammates at other checkout paths.
- Plan: post-merge relativization to project-root-relative source_file; subagent records relative; query skills resolve to absolute only when reading. Tracked as roadmap Phase 13.
- Already fine: runtime TARGET=$(cd&&pwd), gitignored .graphify_python, chunks.py/detect.py relative file lists.

---

## [2026-06-28] autoresearch | Recursive Language Models
- Rounds: 2 | Searches: 3 | Sources fetched: 4
- Pages created: [[Recursive Language Models]], [[Context Rot]], [[RLM-Optimized Wiki Querying]], [[Alex L. Zhang]], [[rlm-paper-arxiv]], [[rlm-blog-zhang]], [[rlm-github-repo]], [[rlm-reproduction-overthink]]
- Synthesis: [[Research Recursive Language Models]]
- Key finding: RLM stores long context in a REPL the model greps/chunks/recurses over (depth=1), sidestepping context rot; maps onto a bash-capable ADLC agent for grep-first + bounded-recursion wiki-query.
- Application: design filed at [[RLM-Optimized Wiki Querying]] — evolve wiki-query, do not rebuild; reinforce greppable frontmatter, per-folder _index, short pages, stable cross-wiki IDs.

---

## [2026-05-09] design | Project Profile Skill Suite (end-to-end)
- Type: design synthesis (no research; resolves open questions from prior two passes)
- Pages created: [[Project Profile Skill Suite]]
- Scope: 5 skills (`/project-profile`, `/capture-rule`, `/list-rules`, `/prune-rules`, `/resolve-rule-conflicts`) + 3 subagents (`mechanical-scanner`, `rule-generator`, `rule-evaluator`) + 1 hook (SessionStart)
- File layout decided: `AGENTS.md` (root) + `.agents/rules/*.md` (one per rule, <80 lines) + `.agents/rules/_index.md` (cheap conflict detection)
- Implementation sequence proposed: (1) /project-profile first-run, (2) /list-rules + index writer, (3) /capture-rule + 2 subagents, (4) status mode, (5) /prune-rules, (6) /resolve-conflicts, (7) integration
- Key constraint: SessionStart is the only automation; everything else is explicit user trigger
- Empirical caveats baked in (from [[evaluating-agents-md-eth]]): cut repository overviews from template, mechanical scanner focuses on commands not prose, generator biases toward concrete directives

## [2026-05-09] autoresearch | Feedback-Driven Project Profile (Round 2)
- Round: 1 (focused, smaller scope than the prior pass)
- Searches: 4 (Cursor /Generate Cursor Rules, Aider conventions, Reflexion, agent feedback UX)
- Fetches: 5 (Cursor docs redirect failed; recovered partial via search summaries + changelog 0-49 + Aider conventions docs + Reflexion abstract + Anthropic harness-design)
- Pages created: [[cursor-generate-rules]], [[aider-conventions]], [[reflexion-paper]], [[anthropic-harness-design]], [[Rule Generation from Chat]], [[Generator-Evaluator Pattern]], [[Feedback Loop for Project Profile]]
- Synthesis: [[Research Feedback-Driven Project Profile]]
- Key finding: Cursor's /Generate Cursor Rules (v0.49, April 2025) is the closest reference implementation. Manual + retrospective trigger; one concept per file under 80 lines; same format as hand-written. Aider takes the opposite approach (strict human authorship). Reflexion paper (2023) is the academic foundation: Actor/Evaluator/Self-Reflection. Anthropic explicitly recommends generator-evaluator separation as "a strong lever" against self-grading leniency.
- Design synthesis: three-role architecture (Generator skill, separate Evaluator subagent, Human gate); manual /capture-rule trigger; one rule per file with 80-line cap; separate /prune-rules skill; nothing writes without engineer accept.
- Total pages: 8 (4 sources, 3 concepts, 1 synthesis), within budget.
- Trigger: continuation of /project-profile design discussion; addresses open question 5 (tribal-knowledge UX) from prior research

## [2026-05-09] autoresearch | Pre-computed Context for Coding Agents
- Rounds: 2 (Round 1: 6 parallel searches + 5 deep fetches; Round 2: 2 search + 2 fetch gap-fill)
- Sources fetched: 7 primary URLs (agents.md spec, ETH Zurich AGENTbench paper, Aider repo-map blog, 2 Anthropic blogs, RACG survey, plus llms.txt + Cody/Continue searches)
- Pages created: [[agents-md-spec]], [[evaluating-agents-md-eth]], [[aider-repo-map]], [[anthropic-context-engineering]], [[anthropic-contextual-retrieval]], [[racg-survey-2025]], [[Context Engineering for Coding Agents]], [[AGENTS.md]], [[Repo Map]], [[Contextual Retrieval]], [[Project Profile]], [[ETH Zurich AGENTbench Team]], [[Aider]]
- Synthesis: [[Research Pre-computed Context for Coding Agents]]
- Key finding: ETH Zurich AGENTbench (Feb 2026) shows LLM-generated context files DEGRADE agent performance by 2-3%; even human-written ones give only +4% with +20-23% inference cost. Auto-summarization is net-negative; hand-curated tribal knowledge + AGENTS.md-compatible format + on-demand structural retrieval is the right pattern.
- Total pages: 14 created (within 15-page program limit)
- Trigger: design discussion about a `/project-profile` skill for brownfield repos

## [2026-04-26] session | Graphify Integration (v0.1.0 → v0.2.0)
- Type: multi-hour build session
- Location: [[2026-04-26-graphify-integration-session]]
- Built: `graphify-ingest` + `graphify-update` skills, `graphify-extract` subagent, `/graphify-ingest` + `/graphify-update` commands, `bin/setup-graphify.sh`
- Extended: `wiki-query` (graph routing), `wiki-lint` (9 graph-layer checks via `scripts/lint_graph.py`), `wiki-ingest` (parallel batch dispatch)
- Removed: `_templates/`, `.windsurf/`
- Test target: a local Next.js site (169 code files) — full E2E validated
- Key concept pages: [[graphify-integration]], [[maintenance-triggers]]
- Key lessons: labels.json poisoning is not self-healing; Jaccard 0.6 threshold preserves cluster identity across small touches; AST-ID hints fix the edge-drop issue; graphifyy excludes Python 3.14
- Plugin manifest: bumped to v0.2.0 with new keywords

## [2026-04-08] save | claude-obsidian v1.4 Release Session
- Type: session
- Location: wiki/meta/claude-obsidian-v1.4-release-session.md
- From: full release cycle covering v1.1 (URL/vision/delta tracking, 3 new skills), v1.4.0 (audit response, multi-agent compat, Bases dashboard, em dash scrub, security history rewrite), and v1.4.1 (plugin install command hotfix)
- Key lessons: plugin install is 2-step (marketplace add then install), allowed-tools is not valid frontmatter, Bases uses filters/views/formulas not Dataview syntax, hook context does not survive compaction, git filter-repo needs 2 passes for full scrub

## [2026-04-08] ingest | Claude + Obsidian Ecosystem Research
- Type: research ingest
- Source: `.raw/claude-obsidian-ecosystem-research.md`
- Queries: 6 parallel web searches + 12 repo deep-reads
- Pages created: [[claude-obsidian-ecosystem]], [[cherry-picks]], [[claude-obsidian-ecosystem-research]], [[Ar9av-obsidian-wiki]], [[Nexus-claudesidian-mcp]], [[ballred-obsidian-claude-pkm]], [[rvk7895-llm-knowledge-bases]], [[kepano-obsidian-skills]], [[Claudian-YishenTu]]
- Key finding: 16+ active Claude+Obsidian projects; 13 cherry-pick features identified for v1.3.0+
- Top gap confirmed: no delta tracking, no URL ingestion, no auto-commit

## [2026-04-07] session | Full Audit, System Setup & Plugin Installation
- Type: session
- Location: wiki/meta/full-audit-and-system-setup-session.md
- From: 12-area repo audit, 3 fixes, plugin installed to local system, folder renamed

## [2026-04-07] session | claude-obsidian v1.2.0 Release Session
- Type: session
- Location: wiki/meta/claude-obsidian-v1.2.0-release-session.md
- From: full build session — v1.2.0 plan execution, cosmic-brain→claude-obsidian rename, legal/security audit, branded GIFs, PDF install guide, dual GitHub repos


- Source: `.raw/` (first ingest)
- Pages updated: [[index]], [[log]], [[hot]], [[overview]]
- Key insight: The wiki pattern turns ephemeral AI chat into compounding knowledge — one user dropped token usage by 95%.

## [2026-04-07] setup | Vault initialized

- Plugin: claude-obsidian v1.1.0
- Structure: seed files + first ingest complete
- Skills: wiki, wiki-ingest, wiki-query, wiki-lint, save, autoresearch
