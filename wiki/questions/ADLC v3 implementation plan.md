---
type: synthesis
title: "ADLC v3 implementation plan"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - v3
  - plan
status: open
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[ADLC v3 spec - the adlc folder, schemas and command]]"
  - "[[ADLC v3 spec - wiki layout, capability pages and deltas]]"
  - "[[ADLC v3 spec - workflows]]"
  - "[[ADLC v3 spec - plugin structure, skills, workers and hooks]]"
  - "[[Upstream ledgers reviewed on 2026-12-19]]"
  - "[[Research FDE governance and wiki structure]]"
  - "[[Knowledge Management in AI-Enabled SDLCs]]"
---

# ADLC v3 implementation plan

**What this page is.** The plan for building version 3 of the plugin, written so that a session with no memory of the design sessions can start from it. The operator accepted the architecture as the basis for this plan on 2026-12-19. The plan is ten work packages in order; each says what to read, what to build and how to know it is done.

**How to use it.** Start at "Start here". Work the packages in order, mark each one below as you finish it, and stop at a package boundary. Where a package says "decision", use the proposed default unless the operator has ruled otherwise, and list the defaults you used in your report.

Statuses: `[ ]` not started, `[→]` in progress, `[✓]` done, `[!]` blocked.

- [✓] WP0 The four defects, on the current version
- [✓] WP1 The command, the schemas and the folder
- [✓] WP2 The wiki layout: templates, the index, links by id, the delta merge
- [✓] WP3 Workflows as data and the run engine
- [✓] WP4 The hooks
- [✓] WP5 The workers
- [✓] WP6 The skills and the prompts
- [✓] WP7 Discovery, ingest and bringing an old vault over (the first real vault is the operator's to run)
- [✓] WP8 The reader contract
- [→] WP9 Evals, the architecture pages, the release (built and checked; the operator has not read the diff, and the release itself is theirs)

## Start here

**Read, in this order.** The first is the design; the next four are the specifications you build from; the rest is background you open when a package names it.

1. [[Proposed architecture for project scaffolding and rule enforcement]]: the eleven rulings, the principles, the nine parts.
2. [[ADLC v3 spec - the adlc folder, schemas and command]]
3. [[ADLC v3 spec - wiki layout, capability pages and deltas]]
4. [[ADLC v3 spec - workflows]]
5. [[ADLC v3 spec - plugin structure, skills, workers and hooks]]
6. [[Upstream ledgers reviewed on 2026-12-19]]: the reports version 3 answers, and the four defects.
7. The as-built pages for 1.3.2: [[Plugin architecture overview]], [[Skills and routing]], [[Workers and the dispatch pipeline]], [[Scripts]], [[Hooks and host adapters]], [[Shared references]], [[Evals]], [[Release and upstream flow]].
8. Background: [[Knowledge Management in AI-Enabled SDLCs]], [[Research FDE governance and wiki structure]], [[cca-professional-practitioner-guide]], [[claude-code-plugin-components-and-skill-visibility]], [[spec-kit-workflows-overview]], [[openspec-concepts]], [[github-docs-copilot-memory-and-instructions]].

**The state of the repository on 2026-12-19, after the first build session.**

- Branch `v3`. WP0 (1.3.3) and WP1 to WP8 are nine commits on it, not pushed. On top of them, uncommitted: WP9. Check `git status` first. This repository's commits use the address set in its own git config, not the machine's global one.
- The fixture vault for version 3 is `evals/_fixtures/v3-library/`: three capabilities, an open epic with two stories that both change one requirement, a closed and archived epic, two decision records. The tests copy it; do not run commands that write inside the fixture itself.
- The operator commits. Ask before any commit, and never add a co-author trailer.
- Run the tests with `python3 -m unittest discover -s adlc/tests -t . < /dev/null`: it covers the package, the check scripts in `adlc/checks/` and the prompts. Run `python3 adlc/checks/budgets.py` for the prompt budgets. `pytest` is not installed on the build machine.

**Rules for the work.**

- Version 3 is designed clean. Do not add a migration path, a legacy folder or a compatibility shim. Existing vaults are brought over by re-running ingestion (WP7).
- Do not let the two co-located vaults or the reader's current features limit a choice. They are test subjects, not constraints.
- Scripts use Python's standard library only. Every script has tests beside it.
- When you need a fact about a tool or the host, read it on GitHub first (official documentation repositories, a documentation mirror, a tool's own repository). Do not rely on a web summary, and never file a search excerpt as a fact.
- Every page a person reads follows `skills/wiki/references/writing-style.md`. Run the writing check and, for anything that came from a vault, the redaction check, before you report.
- A vault is named only by its key. No tracker ids, product names, paths or quotes from a vault go into the plugin's files. The specification pages use an invented lending-library example with placeholder ids (`FR-101`, `NFR-101`, `SR-101`, `US-901`, `US-902`, `EPIC-901`, `DEC-0001`, `DEC-0007`); pass these to the redaction check with `--allow`, and keep new examples in that invented domain.

## Decisions with a proposed default

The operator has not ruled on these. Use the default, and say so.

| # | Decision | Default |
|---|---|---|
| D1 | Do the four defects ship as 1.3.3 before version 3 | Yes, WP0 first: they are small and wrong under any design |
| D2 | The workflow step types | `skill`, `worker`, `script`, `gate`, `fan-out`; no loop step |
| D3 | The set of workflows | `delivery`, `discovery`, `manual`, `research` |
| D4 | Who decides at the contract gate and the commit gate | Contract: the operator at the delegated level, a check above it. Commit: a check unless the story's risk is high |
| D5 | The profile's required fields before a first epic | The list in the folder spec |
| D6 | The force of a readiness "no" | It stops a run at every level except the manual workflow, where it warns |
| D7 | The fact store | One file, one fact per line; a 90 day re-check; a fact confirmed in use gets a new date |
| D8 | Where a service's records live | In the service's code wiki under the same change path |
| D9 | The method personas | One `method-worker`; a separate definition only where tools or access differ |
| D10 | A decision record's `Rules` section | Present, short, optional for a product decision |
| D11 | The operator profile | Moves under `.adlc/local/`; the standing rulings that bind the team become rules in `AGENTS.md` |
| D12 | The ingest manifest for a second operator | Rebuilt from the source pages' frontmatter |
| D13 | Other hosts | Version 3 targets one host; the command, the schemas and the wiki formats stay host-neutral |
| D14 | Names of skills, workers and top-level folders | As written in the specifications |

## The work packages

### WP0 The four defects, on the current version

**Goal.** Fix what is wrong under any design, as 1.3.3, without touching the version 3 design.

**Read.** [[Upstream ledgers reviewed on 2026-12-19]], section "Four defects".

**Build.**

1. One rule on editing app code for every worker but the builder, replacing the "undo your own temporary edits" example in the reviewer, verifier and deploy worker files, and adding the rule to the scope analyst.
2. In `build_snapshot.py`: `**/__test-helpers__/**` and `**/__fixtures__/**` in the default test globs; an identical rewrite of a file that is not app source listed as a note; a `--builder-paths` option; a `diff` command that includes untracked files and leaves out the code wiki. Tests for each.
3. In `tells_check.py`: skip the target part of a wikilink in the dash and curly-quote rules; skip a top heading equal to the page's `title`. Tests for each.
4. A row in `upstream-shipped.md` for each report closed, with the second vault aliased `vault-g`.

**Done when.** The script tests pass; the two checker findings no longer reproduce on a page with a dash in a link target and a title-case product heading; the worker files state one rule and no file contradicts another.

### WP1 The command, the schemas and the folder

**Goal.** `.adlc/` exists in a vault, its files validate, and one command reads and writes them.

**Read.** [[ADLC v3 spec - the adlc folder, schemas and command]].

**Build.**

1. The Python package behind `adlc`, standard library only, with a small validator for the schemas (no third-party library), and `bin/adlc` as its entry.
2. A schema for each file: profile, readiness, run, fact, index, workflow.
3. `adlc init`, `adlc profile show|set|validate|verify-gates`, `adlc ready`, `adlc facts add|check|confirm|expire`, `adlc work path|clean|size|copy`.
4. The ignore line for `.adlc/local/` in the vault template.

**Done when.** In an empty folder, `adlc init` then `adlc profile validate` passes; `adlc ready` returns `no` on the empty profile and names each gap; a profile with a gate command that was never run returns `no`; `adlc work clean` refuses a path outside the workspace; every subcommand has tests and `--json` output.

### WP2 The wiki layout: templates, the index, links by id, the delta merge

**Goal.** A version 3 vault's pages exist in the new shape, an id resolves to its section, and a story's delta merges into a capability page.

**Read.** [[ADLC v3 spec - wiki layout, capability pages and deltas]]; [[openspec-concepts]] for the delta and its merge rule.

**Build.**

1. Templates for the capability page, the epic, the story with its requirement changes, the contract, the review, the verification and the decision record.
2. `adlc index build|resolve|register|board`: parse capability pages into requirement sections, change folders into epics and stories; write the index; print a register and the board.
3. `adlc delta check|merge`, with the base hash and the stop on a moved base.
4. `adlc lint`: the writing check, a check that a page holds no history, a check that a link by id resolves.
5. A small fixture vault under `evals/_fixtures/` in the new layout: three capabilities, two epics, one of them closed and archived.

**Done when.** On the fixture: the index lists every requirement with its page and section; `adlc index resolve` finds a requirement and a story; a story that adds, modifies and removes a requirement merges and the capability page shows only the current text; a second story written against the old text stops at merge with the reason; the board matches the stories' statuses.

### WP3 Workflows as data and the run engine

**Goal.** A run is driven from a workflow file, checkpointed, and resumable.

**Read.** [[ADLC v3 spec - workflows]]; [[spec-kit-workflows-overview]].

**Build.**

1. The four workflow files under `workflows/`.
2. The condition evaluator: the small expression language over `profile`, `story` and `steps`.
3. `adlc run start|next|record|gate|status|resume`: choose the workflow from the profile, snapshot it into the run folder, return the next step, record results, pause at a gate, resume without repeating a finished step.
4. A project override in `.adlc/workflows/` applied on top of the shipped workflow.

**Done when.** On the fixture, a scripted walk of `delivery` with stub steps reaches the end; a service without an end-to-end layer skips `test` with the condition recorded; a rejected review returns to `build` and stops after three rounds; a run interrupted at a gate resumes at that gate; `adlc run status` prints where the run is without reading anything but the run folder.

### WP4 The hooks

**Goal.** The rules that a check can hold are held by hooks.

**Read.** [[ADLC v3 spec - plugin structure, skills, workers and hooks]], section "Hooks"; [[claude-code-plugin-components-and-skill-visibility]]. Before building, confirm with a throwaway hook the two unverified host facts: that a refused subagent stop keeps the worker going, and whether a tool hook can tell which worker is calling.

**Build.**

1. The access hook from the profile: env files, resolved configuration, commands reserved for the operator, bare `rm`, writes under `.adlc/` not made by the command. Carry over the cases and tests of `guard_env.py`, including message text and heredoc bodies that only mention a command.
2. `adlc handback check` and the stop hook that calls it.
3. The session-start hook: run status, readiness, facts due.
4. The stop hook: what still listens in the profile's port range.
5. If the host allows it: the hook that keeps every worker but the builder out of app code.

**Done when.** Each hook has payload tests; a missing hook script warns and does not block every tool; in a live session a worker's report with a missing record is refused and the worker corrects it.

### WP5 The workers

**Goal.** Eight worker definitions, each within its size budget, each stating why it is separate.

**Read.** The worker section of the plugin structure spec; [[Workers and the dispatch pipeline]]; the current files under `agents/`.

**Build.**

1. `references/worker-rules.md`, the one copy of the shared rules.
2. The eight definitions, written new from the role, the boundaries, the steps and the report shape. Do not carry over incident stories or rules a hook now holds.
3. Preloaded skills in each definition.

**Done when.** No definition is over its budget; no rule appears in two files with different wording; every rule removed is either held by a hook, moved to a technical skill, or listed in the package report as dropped with the reason.

### WP6 The skills and the prompts

**Goal.** Twelve skills a person runs, the technical skills hidden from the menu, and a short routed `AGENTS.md`.

**Read.** The skill sections of the plugin structure spec; [[Skills and routing]]; [[Shared references]]; [[github-gh-aw-repository-knowledge-layout]] for the routed instruction file.

**Build.**

1. The operator skills, each a thin entry that starts a workflow or one task.
2. The technical skills, marked not user-invocable; the context and batch jobs as skills that fork.
3. `references/` at the plugin root: the method documents moved out of the wiki skill.
4. The vault `AGENTS.md` template: the rules that always apply, the route table, the profile pointer.
5. A script that checks the size budgets, run in the release steps.

**Done when.** The menu lists twelve entries; the budget script passes; a fresh session in the fixture vault can run `deliver` for one story with stub services and reach the commit gate following the workflow.

### WP7 Discovery, ingest and bringing an old vault over

**Goal.** The discovery workflow produces an approved capability list, capability pages and a backlog, from raw sources and from an old vault given as a source.

**Read.** The discovery workflow in the workflows spec; the layout spec, section "What existing vaults do"; the BA method documents.

**Build.**

1. Ingest into `sources/` with the manifest under `.adlc/local/`.
2. The capability draft and its gate: nothing is written to `capabilities/` before the operator approves the list.
3. Requirements as sections with scenarios; epics and stories as change folders with deltas.
4. Reading an old vault as a source: its requirement pages, stories and decisions are input; closed epics become archive folders or stay behind, by the operator's choice.
5. The commercial check as a gate.

**Done when.** On a copy of a small old-layout fixture, discovery ends with an approved list, capability pages whose requirements keep their ids, and an index with no unresolved id. The first real vault is run by the operator, not by the build session.

### WP8 The reader contract

**Goal.** What the reader needs is specified from the plugin's side and filed as work for the reader's own backlog.

**Read.** The layout spec, section "What the reader does".

**Build.**

1. A contract page in the plugin: the index file's schema, the change paths, the run and fact files, with versioning.
2. The work for the reader, as stories the operator files in the reader's project: resolve a link by id; render the registers and the board from the index; open a change with every service's records; show run state and readiness; mark a stale fact; capabilities first in navigation.

**Done when.** The contract page exists and the `adlc` command can answer each of the reader's questions from the same files. No change is made in the reader's repository from this plan.

### WP9 Evals, the architecture pages, the release

**Goal.** Version 3 is tested, described as built, and released.

**Read.** [[Evals]]; [[Release and upstream flow]].

**Build.**

1. Eval suites for the operator skills on the new fixture; remove suites for skills that no longer exist.
2. The architecture pages rewritten to the as-built state of version 3, with a changelog row each.
3. `README.md`, the plugin's `AGENTS.md`, the manifest at 3.0.0.
4. Rows in `upstream-shipped.md` for every report version 3 closes, taken from the table in the architecture page.
5. A note for vaults: what to do to move to version 3 (scaffold, ingest, discovery with the old vault as a source).

**Done when.** All script tests and the fast eval set pass; the writing check and the redaction check are clean on every changed page; the operator has read the diff.

## Order and size

The packages depend on each other in the order written, with two exceptions: WP0 stands alone, and WP8 can be written any time after WP2. WP1 to WP3 are scripts with tests and can be built and checked without a live vault. WP4 to WP6 need a live session to prove. WP7 needs the operator for its gates.

The first build session built all ten packages. What is left is not a package: the operator reads the diff, commits and pushes; then the plugin's first run on a real story (install it from this branch, `init` and `discover` on a copy of a real vault, `deliver` on one story); then the items under "What is not done in the prompt layer" in the plugin structure specification. The reader's stories on [[Reader work for ADLC v3]] are the operator's to file.

## What version 3 closes

The reports in [[Upstream ledgers reviewed on 2026-12-19]], through the parts named in the architecture page's table. The repeated failures (a worker left running, a green report without its gate, a status stated from memory, a record that does not exist) are the acceptance tests of WP3 and WP4: each must be shown to be stopped by a check, not by a sentence.

## Not verified

- WP0 to WP9 are built and their tests pass (196 tests for the `adlc` package, 13 for the footprint script, 17 for the writing checker). The command was run by hand in one empty folder and on a copy of the fixture vault, and by sessions in the eval runs. No real vault and no worker has used it.
- `adlc lint` and `adlc footprint` load the writing checker, the page-history checker, the commercial check and the snapshot script from their files under `skills/`. WP6 moves those skills, and the paths in `adlc/lint.py` and `adlc/footprint.py` move with them.
- WP3's run engine was walked by tests that stand in for the skills and workers. The workflows name skills and workers that WP5 and WP6 build. WP3 used the defaults of D2, D3, D4 and D6.
- WP1 used the defaults of D5 (the required fields) and D7 (the fact store), and wrote the readiness rules the specification left open. They are in the folder specification.
- The specifications are a first draft by the design session. The implementer is expected to find gaps; a gap is fixed in the specification page, with the reason.
- WP9's ten eval cases all scored 1.00, one run each, after one defect in the plugin and several in the graders were fixed. Single runs are noisy: one case that passed in the first run was judged a fail in the second on the same answer. A release decision wants three runs. The evals cover the operator skills as far as the first worker and no further.
- The manifests say 3.0.0. That is the version of what is on the branch, not a statement that it was released.
- WP8's contract is the plugin's side only. The reader's code was not read, and no reader has opened a version 3 vault.
- WP7's discovery walk was done by a test that stands in for the skills, with a small 1.3-layout fixture of three requirements as the older vault. It shows the gates hold. It does not show that the BA method writes good capability pages from a real vault: that is the operator's first run. WP7 used the default of D12.
- WP6's skills have not been loaded by a session. The plan's check for WP6, a fresh session running `deliver` on the fixture as far as the commit gate, was not done: it needs the plugin installed from this branch. Ten of the technical skills were distilled from the 1.3 files by four subagents and spot-checked, not read line by line.
- WP5's eight worker definitions have not been dispatched: no live run has used one, and nothing shows yet that a shorter definition holds a worker to its role as well as the long one did. The first delivery run on a real story is that test.
- WP4's two host facts were confirmed with a throwaway hook in a live session. The shipped hooks themselves have run only in tests: no installed copy of the plugin has refused a real worker's report, because the workers are WP5.
- The new hooks sit beside the 1.3 hooks in `hooks/hooks.json`. The env guard now applies wherever the plugin is installed, not only in a vault that opted in.
