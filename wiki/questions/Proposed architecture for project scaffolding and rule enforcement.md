---
type: synthesis
title: "Proposed architecture for project scaffolding and rule enforcement"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - architecture
  - v3
  - scaffolding
  - delivery-loop
  - knowledge-management
  - upstream
status: open
upstream: [vault-a/UP-011, vault-a/UP-025, vault-a/UP-026, vault-a/UP-027, vault-a/UP-028, vault-a/UP-029, vault-a/UP-030, vault-a/UP-031, vault-a/UP-032, vault-g/UP-001, vault-g/UP-002]
related:
  - "[[Research FDE governance and wiki structure]]"
  - "[[Knowledge Management in AI-Enabled SDLCs]]"
  - "[[Project Qualification Gate for Coding Agents]]"
  - "[[Agentic SDLC Stages in Published Practice]]"
  - "[[Grouped Wiki Tree for Human Readers]]"
  - "[[Workers and the dispatch pipeline]]"
  - "[[Skills and routing]]"
  - "[[Scripts]]"
  - "[[Release and upstream flow]]"
  - "[[Upstream channel from vaults to the plugin]]"
sources:
  - "[[cca-professional-practitioner-guide]]"
  - "[[github-docs-copilot-memory-and-instructions]]"
  - "[[openspec-concepts]]"
  - "[[github-gh-aw-repository-knowledge-layout]]"
  - "[[github-fde-and-agentic-sdlc-repositories]]"
  - "[[umbrex-fde-playbook-lifecycle-and-timeline]]"
  - "[[gitlab-ai-native-maturity-ladder]]"
  - "[[nist-ai-600-1-generative-ai-profile]]"
  - "[[aws-well-architected-agentic-ai-lens]]"
  - "[[nngroup-flat-vs-deep-hierarchies]]"
  - "[[spec-kit-workflows-overview]]"
  - "[[claude-code-plugin-components-and-skill-visibility]]"
---

# Proposed architecture for project scaffolding and rule enforcement

**This page is the target architecture for version 3 of the plugin. Nothing here is built.** The operator accepted it on 2026-12-19 as the basis for the plan, which is [[ADLC v3 implementation plan]]. The detail a builder needs is in four specification pages: [[ADLC v3 spec - the adlc folder, schemas and command]], [[ADLC v3 spec - wiki layout, capability pages and deltas]], [[ADLC v3 spec - workflows]] and [[ADLC v3 spec - plugin structure, skills, workers and hooks]]. The review that opened the work is [[Upstream ledgers reviewed on 2026-12-19]]. What is decided is under "Decided"; what the architecture still needs is under "Open architecture questions".

**Opened from** two co-located vaults' upstream ledgers and operator profiles, read on 2026-12-19, and checked against published practice in [[Research FDE governance and wiki structure]] and [[Knowledge Management in AI-Enabled SDLCs]].

## Decided

The operator ruled on these in the review session of 2026-12-19 (decided_by: the operator; evidence: the session).

1. A requirement is a section of its capability page, and the register of all requirements is generated from those sections.
2. A story's records belong to its epic's change folder and are archived with it.
3. Learned facts carry a citation and a re-check date, and only the dispatcher writes them.
4. The reader does not dictate the format. It is a tool for the plugin; where the layout needs something the reader lacks, the reader is changed.
5. Version 3 is designed clean. Existing vaults and the reader do not constrain it: they are brought over by re-running ingestion, and the time that takes is accepted.

6. The plugin owns a `.adlc/` folder in each vault. Its data lives there as JSON: the profile, the workflows, the run state, the index, the facts. `.raw/` goes back to holding ingested inputs only.
7. Workflows are data. A small number of written workflows with branches, chosen by the project's two axes, drive the loop.
8. The capability list is drafted by the BA pass from the PRD and the domains and approved by the operator before any requirement is written.
9. The workers and the skills are reorganised. Workers are kept for a stated reason, not inherited; skills a person runs are separated from technical skills only agents load.
10. Pages stay plain Markdown for content. Boards, registers, links by id and other metadata come from `.adlc/` data, and the reader renders both.
11. Only the `.adlc/` settings that affect how the plugin behaves for the team are committed. An operator's own work is not.

Ruling 5 removes every compromise made for compatibility. This page therefore describes the target only: no migration path, no frozen legacy folders, no transitional forms.

## Why the architecture changes

- **Rules written as prose are broken again after they ship.** Seven rules that reached the prompts in three releases were broken again in later runs. The rules that are scripts held. The certification material names it: a rule that exists in prose and nowhere in machinery is an unencoded policy, and a convention written into a memory file and treated as a control is an anti-pattern (Source: [[cca-professional-practitioner-guide]]).
- **Every fix added a sentence.** The delivery skill is 53 KB against a 935-word instruction file with a routing table in a repository where agents do much of the work (Source: [[github-gh-aw-repository-knowledge-layout]]). Two worker files now contradict each other.
- **Nothing records what kind of project this is,** so the dispatcher decides in each run which stages to skip. A path that is settled before the work starts is a workflow, not a judgment (Source: [[cca-professional-practitioner-guide]]).
- **Project facts are learned by failing:** workspace friction, access found out late, effort out of proportion, questions asked before reading. All four patterns appear in both operator profiles.
- **Knowledge is sorted by document type.** One vault holds 170 requirement pages beside one feature page. No working setup read sorts knowledge that way (Source: [[Knowledge Management in AI-Enabled SDLCs]]).

## Principles

1. **Qualify the project before building in it:** a written verdict, with access and success criteria settled first.
2. **A rule is a check when a check can hold it.** A guarantee needs a point of control outside the model. Prose informs; a hook, a deny rule or a script binds.
3. **Three owners.** The model for judgment, deterministic checks for facts and repeatable answers, people for accountable decisions.
4. **A settled path is a workflow.** The pipeline for a kind of project is written down once, with its branches.
5. **Knowledge is stored by kind and lifetime,** each kind with one place, one writer and one way of being kept true.
6. **The always-loaded part is small and routes to the rest.**
7. **A record is real only if something later consumes it.**
8. **Human review follows harm:** whether the outcome can be undone, whether it repeats, who bears it.

Principles 1 to 4 and 7 to 8 are stated in the certification material; 5 and 6 are read from the working setups in [[Knowledge Management in AI-Enabled SDLCs]].

## The architecture

Nine parts. Each says what it is and what it rests on.

### 1. Qualification: the delivery profile and the readiness verdict

**The delivery profile** is `.adlc/profile.json`, written at scaffold and checked against a schema. Each field is answered by the operator or measured, and the block says which. It holds what the project is; the operator profile keeps how the person works.

| Field | What it holds |
|---|---|
| `phase` | Where the project is in its life (part 4) |
| `autonomy` | How much of the work is handed to agents (part 4) |
| `risk` | A tier that accounts for the systems the project touches |
| `baseline`, `target`, `constraints`, `owner` | The four things discovery settles in writing |
| `access` | Per environment: what an agent may read and write, with which tool, under which identity, and what stays the operator's |
| `workspace` | The port range and the compose project names for the workspace (part 8) |
| `gates` | Per service: the lint, typecheck, unit, end-to-end and image-build commands, which layers exist, and whether each command was run |
| `review` | Which actions need a person, by harm |
| `stop` | The conditions that halt a run, the way to halt it, who to tell |
| `records` | Whether the service repository is public, and retention |
| `models` | The model and version each worker runs on |

**The readiness verdict** is a script run before an epic opens. It reads the profile and returns one of three written answers: yes; yes if, with each gap listed and an owner for it; or no, with what would have to change. It is recorded with a date and the name of the person who accepted it.

Rests on: the certification's feasibility verdict and discovery exit; a published "Week 0" that settles access and criteria before an engagement starts ([[umbrex-fde-playbook-lifecycle-and-timeline]]); the risk profile's go or no-go, inventory and stop criteria ([[nist-ai-600-1-generative-ai-profile]]); least privilege and review tiered by reversibility ([[aws-well-architected-agentic-ai-lens]]). The `workspace` and `gates` fields rest on the vaults' evidence only.

### 2. The knowledge model

Knowledge is kept by kind. The table is the model; the tree follows from it.

| Kind | Where it lives | Kept true by | Writer |
|---|---|---|---|
| Rules and routing | A short `AGENTS.md`: the rules that always apply and a table that routes a task to a skill | Review of a commit | The operator; the plugin proposes |
| Project values and machine data | `.adlc/`: the profile, the workflows, the index, the board data (part 3) | A schema per file; scripts are the only writers | Scripts and the dispatcher |
| Procedures | Skills, loaded by route | Review of a commit | The plugin |
| Current behaviour | One page per capability: what it does, its requirements with their scenarios, its plan and status | A change's delta merges into it when the change closes | The change that alters the behaviour |
| Work in flight | One folder per epic: the epic, its stories, and per story the contract, the review and the verification | Reviewed as a folder, archived whole | The workers on that change |
| Decisions | A numbered, append-only folder; each record has a narrative for people and a normative part an agent can follow | Never edited after acceptance; superseded by a new record | The operator decides; a worker drafts |
| Learned facts | `.adlc/local/facts.jsonl`: the fact, its subject, the reason, a citation, a re-check date | Checked against its citation at use; re-checked or dropped at its date | The dispatcher only |
| Run state | `.adlc/local/runs/` and the workspace `.adlc/local/work/` | Overwritten by the run | The dispatcher; workers in the workspace |

```
wiki/
├── product/        the PRD and the domains
├── capabilities/   one page per capability
├── changes/        one folder per epic; archive/ for closed ones
├── decisions/      numbered, append only
├── guides/         user docs, tutorials, runbooks
├── sources/        one page per ingested source
└── meta/           the operator profile, the upstream ledger, the log
```

- **A requirement keeps its id and lives in its capability.** It is a section with its scenarios under it, in a behaviour-first form: what a user or a downstream system can observe, not how it is built.
- **A change carries a delta.** A story or an epic states the requirements it adds, modifies and removes. Closing it merges the delta into the capability page. The page always shows the current behaviour, and the archive keeps why it changed.
- **A merge stops on a moved base.** A delta records the requirement text it was written against. If that text has changed when the change closes, the merge stops for the dispatcher, who keeps the requirement that matches what is built. The spec tool handles the same case as an ordinary merge conflict, resolved in favour of what is implemented, and calls it rare (Source: [[openspec-concepts]]).
- **Registers are views, not pages.** The requirement index, the test index, the bug list and the board are data in the index under `.adlc/local/`, built by a script from sections and frontmatter. The reader renders them. No one edits a register, and none is a Markdown page.
- **A link is written by id.** The index maps an id to its page and section, so a link survives a reworded heading and a moved page. The reader and the plugin's tools resolve it from the index.
- **A code wiki uses the same shape.** A service's records for a story sit under the same change path in that service's code wiki, and the epic links them.
- **Rigor follows risk.** A lite capability page and a lite change by default; the full set of artifacts when a change crosses services, alters a contract, migrates data or touches security.
- **Three readers are served by name:** the implementer, the operator and the reviewer.

Rests on: [[openspec-concepts]] for capability specs, change folders and deltas; [[github-docs-copilot-memory-and-instructions]] for facts with citations, validation at use, expiry and one writer; [[github-gh-aw-repository-knowledge-layout]] for the short routed file and two-part decision records.

### 3. The `.adlc` folder

One folder in the vault that the plugin owns. Everything a script reads or writes is here, as JSON with a schema. Markdown under `wiki/` is for content a person reads.

```
.adlc/
├── profile.json       the delivery profile (part 1)            committed
├── workflows/         this project's edits to the workflows    committed
└── local/             one operator's work                      never committed
    ├── runs/          one folder per run: state, inputs, the workflow it started with, an event log
    ├── readiness/     the dated readiness verdicts
    ├── facts.jsonl    learned facts with citation and re-check date
    ├── index.json     ids to page and section; the data behind registers and the board
    ├── manifest.json  what was ingested, with hashes
    ├── exports/       generated documents for people outside the vault
    ├── spikes/        raw logs of spikes
    ├── reflection/    the operator's words as typed
    └── work/          the workspace (part 8)
```

- **Two kinds of content, one rule (ruling 11).** What sets the plugin's behaviour for everyone on the project is committed: the profile and the project's workflow edits. Everything an operator's sessions produce sits under `local/`, which one ignore line keeps out of git.
- **What the team needs to keep is content, and content is a wiki page.** A gate's verdict, a readiness verdict and a story's outcome are written on the epic's page in its change folder, with who decided and when. The run's mechanics stay local; the decision is on the page. A learned fact that should bind the team becomes a rule or a line on a page through distillation, which the operator approves; left alone it stays local and expires.
- **The index is rebuilt, never shared.** Each operator's tools build it from the pages, so two people never merge it.
- **`.raw/` holds inputs only:** the sources a person dropped in, never changed by an agent. Today the same folder also receives exports, spike logs, the reflection files and the ingest manifest, which is how it grew past its purpose.
- **Scripts are the only writers of JSON.** An agent calls a tool that validates against the schema; it does not hand-edit the file.
- **The run ledger becomes data.** The operator reads it through the reader; a Markdown ledger that a script must parse goes away.

Rests on: the working setups keep machine state apart from prose. One spec tool owns a project folder with exactly this split: installed workflow definitions, project-local edits to them, and per run a state file, the resolved inputs, a snapshot of the definition and an append-only log. One repository keeps memory on a branch and in a cache ( [[spec-kit-workflows-overview]], [[github-gh-aw-repository-knowledge-layout]]). The host documents no per-project folder for a plugin, only a per-user data directory, so the folder is the plugin's own convention (Source: [[claude-code-plugin-components-and-skill-visibility]]).

### 4. The pipeline: workflows as data

**Two axes place a project.** Life cycle phase: discovery, design, handoff, monitoring, iteration, each output real only if a later phase consumes it. Autonomy level: ad hoc, assisted, delegated, rewired, orchestrated, AI-native, each step with a stated condition. A project that starts as a client engagement adds qualify and scope before discovery and feedback after handoff.

**A few workflows with branches.** The pair selects one of a small number of workflows shipped with the plugin, not one per combination. A workflow is a JSON document: its stages in order; for each stage the worker or the script that runs it, what it requires, what it must leave behind, and its gate (a check, a person, or none); and the conditions under which a stage is skipped, written against the profile and the story's fields. A service with no end-to-end layer, a change with no user interface and a story built by hand are conditions in the data, not rulings in a run.

- **The dispatcher follows the workflow.** It reads the next stage from the data and records the stage reached in the run's folder.
- **A run keeps the workflow it started with.** An update to a workflow applies to the next run.
- **A run is checkpointed and resumable.** It is created, running, paused at a gate, completed, failed or aborted. A resumed run does not repeat a finished stage or re-decide a branch already taken. This replaces the Markdown run ledger and the rule that the dispatcher must re-read it.
- **A gate is a stage of its own,** with its options, what a rejection does (stop or retry) and the recorded verdict with a name and a date.
- **A project may override a workflow** in `.adlc/workflows/`; the override is a diff the operator can read.
- **Depth still follows the size of the change.** The profile sets the default and one story can run lighter or heavier on the operator's word, recorded in the run.

**Two human gates stay where the published models put them:** the contract before the build, and the review before the commit. A release gate applies when the profile's `review` field says the action is irreversible or reaches someone outside.

Rests on: [[cca-professional-practitioner-guide]] for the life cycle and for a settled path being a workflow; [[gitlab-ai-native-maturity-ladder]] for the autonomy levels; [[Agentic SDLC Stages in Published Practice]] for the shared gates; [[spec-kit-workflows-overview]] for workflows as data with review gates and resumable runs.

### 5. Workers

The workers were added for different reasons over time. Sorted by reason, the 17 fall into three groups, and only the first needs a definition per worker.

**Roles with a constraint that cannot coexist, or a review that must be independent.** These pass the published test for a second agent and stay as definitions.

| Worker | Why it is separate |
|---|---|
| Builder | The only one that may change app code |
| Tester | Must never change app code; a test written by the author of the code proves less |
| Reviewer | Reviews a diff it did not write, with read-only tools |
| Verifier | Judges the running system with the browser and the stack; never fixes |
| Deploy worker | Acts outward only under a named authorisation, with its own access |
| Census (from the scope analyst) | Re-derives the dispatcher's own claims from the code and is expected to refute them |
| Design review (from the designer) | An independent judgment of built UI against the design system |

**Method personas.** The BA worker, the architecture worker, the doc writer, the designer's brief mode, the spike worker and the scope analyst's reconcile mode carry a method, not a constraint. The method is a skill. Each becomes one general worker loaded with that skill, and keeps a definition of its own only where its tools or its access differ.

**Context offloading and parallel batches.** The ingest worker, the lint worker, the graph extraction worker, the config scanner, the research worker and the export worker exist to keep a large read out of the main context or to run many independent items at once. Both are sound reasons to dispatch a subagent and neither needs a persona. The host lets a skill run in a forked subagent context, so these six become skills that fork, with no worker definition at all.

That takes 17 definitions to about eight: seven roles and one method worker.

- **The dispatcher is the one owner of sequencing.** No worker starts or waives a stage.
- **A worker's skills are preloaded by its definition,** so the packet carries the task and not the manual.
- **The dispatcher's re-verify answers the failure the loop cannot see,** a confident, well-formed, wrong report, and it defaults to "not shown" when it cannot re-derive a claim.

Rests on: [[cca-professional-practitioner-guide]] for the test (constraints that cannot coexist, or sub-tasks that do not consume each other's results), for subagents suiting parallel work and isolated context, and for a definition earning its place only when the work recurs and differs from the default; [[claude-code-plugin-components-and-skill-visibility]] for preloaded skills. The sorting of the 17 is this page's assessment from the worker files, not a measurement.

### 6. Enforcement: checks before prose

The grading ladder sets the order: a code-based check first, a model-based review when the judgment needs it, a person last. Deny rules and hooks ship in the repository so they apply before anyone opts in.

| What must hold | The check |
|---|---|
| A hand-back is complete | A hook on the worker's stop reads its report and refuses the stop, with the reason, while a field is missing, a named record does not exist or a covering gate has no exit code. The worker fixes it before the dispatcher ever sees it |
| Nothing is left running | What listens in the profile's port range and which agents are still live |
| Only the builder changes app code | A footprint check after every worker round, with test-support folders known and identical rewrites of non-source files noted, not flagged |
| A mutation proves what it claims | The edit is addressed by a line already read, printed before and after, and an unchanged line fails the step |
| An agent stays inside its access | Deny rules and a hook built from the profile's `access` field |
| A fact is still supported | Its citation resolves and its re-check date has not passed |
| A page states current behaviour only | The delta merge at close; a check for history kept inside a page |
| The workflow was followed | The stages recorded in the run's folder against the workflow's data; a hook can refuse a worker's stop when its required output is missing |

What stays in prose is judgment: a ruling question that opens with the outcome, a contract that names the component the spec names, a cause held as a hypothesis until measured. For these the rule is fewer words in one place.

### 7. The plugin's own structure

The plugin has 20 skills and 17 workers today. One skill holds 25 shared references and 11 scripts that every other skill uses. Five skills only wrap a graph tool. Two only describe a Markdown dialect. A person sees all of them in one menu.

**Skills a person runs.** A short list that matches what an operator does: set up and qualify a project, ingest sources, run the BA pass, run delivery, ask the wiki, write for a reader, research, close a session. These are the only entries in the menu.

**Technical skills.** Methods and dialects that only agents load: the BA methods, the architecture method, the page dialect, the writing method, the graph and search procedures, the checks. They are marked as not user-invocable, so they are hidden from the menu and still loadable by the model and preloadable into a worker.

**One home for shared parts.** References, schemas, workflows and scripts move out of a single skill into the plugin's own folders, and the scripts sit behind one command on the path.

```
plugin/
├── skills/         operator entry points, and technical skills marked not user-invocable
├── agents/         seven roles and one method worker
├── workflows/      the shipped workflows, as JSON
├── schemas/        one per `.adlc` file
├── hooks/          the enforcing hooks
├── bin/            one command for every script
└── references/     shared method text, loaded by route
```

**Prompts.**

- **`AGENTS.md` holds the rules that always apply and a route table,** within a size limit checked at release.
- **Each worker file keeps its role, its boundaries and its report shape.** Rules for one toolset, layout or autonomy level load only when the profile names them.
- **One owned copy of a shared rule.** A contradiction is removed, never arbitrated.
- **Evidence lives in the plugin wiki,** not in a prompt.
- **Compensating rules are re-examined at a model upgrade.**

Rests on: [[claude-code-plugin-components-and-skill-visibility]] for the visibility field, the folders a plugin may ship and hooks as the place for rules that must always hold; [[github-gh-aw-repository-knowledge-layout]] for the small routed file.

### 8. The workspace

`.adlc/local/work/`, never committed, with a subfolder per story, for probes, scratch copies, logs, screenshots and a browser profile per session. Workers never call `rm`: a plugin script on the allow list empties a story's folder and refuses any path outside it, so the `ask` rule on bare `rm` stays. The profile's port range replaces each worker's guess. The workspace is a convention and a script; it is not isolation, and the architecture does not claim it is.

### 9. What the architecture asks of a reader

By rulings 4 and 10 the reader presents the model and does not shape it. It renders Markdown pages together with the data in `.adlc/`.

- Resolve a link written as an id through the index.
- Render the registers and the board from the index.
- Open a change as one thing: the epic, its stories and each service's records, wherever the files sit.
- Show the run state and the readiness verdict from their data.
- Show a person what they came for: capabilities and the plan first, working records one step back, an entry per kind of reader.
- Show a fact's age.

The plugin ships tools that do the same from the command line (resolve an id, print a register), so a vault is usable without the reader, though not as pleasant.

## Also in version 3

**The research skill.** The research for this page exposed two faults: it searched the web only, with three fetched pages per question and no step for GitHub repositories, and its workers passed on a search excerpt that a later read refuted. Version 3 gives it a source list per topic that can name GitHub, a rule that an excerpt is never filed as a claim until the page is read, and a budget that follows the question.

**Defects that are wrong under any design.** The contradiction between worker rules on editing app code, the footprint false positives, the two writing-checker findings and the key shared by two vaults. They can be fixed in the current version without waiting for this one.

## How the open reports map to the parts

| Report | Part |
|---|---|
| vault-a/UP-028 (reviewer and census edit app code) | 6 and 5, and a defect to fix now |
| vault-a/UP-029 (footprint false positives) | 6 |
| vault-a/UP-027 (hand-back names a missing record) | 6 |
| vault-a/UP-032 (mutation on the wrong line) | 6 |
| vault-a/UP-026 (refused command retried or handed on) | 1 (`access`) and 6 |
| vault-a/UP-025 (read-back left open) | 1 (`access` says which reads the dispatcher runs) |
| vault-a/UP-030 (shared browser profile) | 8 and 1 |
| vault-a/UP-031 (contract drops the named component) | Prose, in the contract rule |
| vault-a/UP-011 (visual defects escape) | Not ratified by the operator; left as it is |
| vault-g/UP-001, vault-g/UP-002 (writing checker) | Defects to fix now |
| The clean-up prompt, a tree copy that filled a disk, records in a public repository | 8 and 1 |
| Unrun gate commands, a service with no end-to-end layer | 1 and 4 |
| Stale statuses reported from roll-ups | 2 (facts), 3 and 6 |

## Open architecture questions

Answered in the session of 2026-12-19 and now under "Decided": the number of workflows, who names the capabilities, the worker test and the plain-Markdown rule. The delta's merge rule is read and written into part 2.

Still open. The plan gives each a proposed default, so the build does not wait on them:

1. **The workflow schema.** One spec tool's format is read and is a close fit: typed inputs, steps with a type (a command, a prompt, a shell task, a gate, if, switch, loops, fan-out and fan-in, a call to another workflow), a gate with options and a rejection rule, and expressions over earlier steps' outputs. Open: adopt that shape in JSON, and how much of its control flow the plugin needs (proposed: command, script, gate, if and fan-out only).
2. **The set of workflows.** Proposed: delivery, discovery and BA, hand-implemented, and research. Which autonomy levels each covers.
3. **Where a service's records live.** Proposed: in the service's code wiki under the same change path, shown as one by the reader.
4. **The profile's required fields.** Which of the eleven must be set before a first epic.
5. **The readiness verdict's force.** Does a "no" stop a run at every autonomy level.
6. **The fact store.** The re-check period (the published default is 90 days), and whether a fact confirmed in use extends its own date.
7. **The worker merge.** Whether the method personas become one worker, and which of them keep a definition for their tools or access.
8. **Decision records.** Whether a record gains a normative part an agent can follow, and whether product and architecture decisions share one numbered folder.
9. **Two things ruling 11 leaves to place.** The operator profile describes one person and today is a committed wiki page; by the same rule it would move under `local/` or to the person's own settings. The ingest manifest is local, so a second operator's first ingest re-reads the sources; whether that is acceptable or the manifest is rebuilt from the source pages.
10. **Other hosts.** The visibility field for technical skills and the hooks are documented for one host. The plugin also targets hosts that read only a skill's name and description.

## Not verified

- No failure was replayed in a run. The plugin's text and scripts were read at 1.3.2.
- The certification material is a community book that a language model wrote from the vendor's documentation and exam guide. Its chapter summaries, its exam map and six sections were read; the vendor's own exam guide was not.
- The maturity ladder's page is undated, and the mapping of the plugin's modes onto its levels is this page's reading.
- The knowledge-management sources are primary and in wide use, but none reports a measured effect of one layout over another.
- No capability page, delta, fact store, readiness verdict, workflow file or `.adlc` schema has been written or run.
- The sorting of the 17 workers into three groups is an assessment from their files. No worker was run against the test.
- The host facts were read on 2026-12-19, first by a helper agent on the live pages and then directly in a third party's mirror of the documentation on GitHub. No hook was written or run to confirm that a stop can be refused in practice.
- That an `ask` rule beats an allow rule is taken from one vault's ledger and the host's documented precedence; it was not re-tested here.
