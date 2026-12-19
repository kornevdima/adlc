---
type: concept
title: "Knowledge Management in AI-Enabled SDLCs"
created: 2026-12-19
updated: 2026-12-19
tags:
  - concept
  - knowledge-management
  - memory
  - spec-driven
  - wiki-structure
  - adlc
status: developing
confidence: medium
related:
  - "[[Proposed architecture for project scaffolding and rule enforcement]]"
  - "[[Research FDE governance and wiki structure]]"
  - "[[Grouped Wiki Tree for Human Readers]]"
  - "[[SDLC Wiki Concerns]]"
  - "[[Agentic Lifecycle Methods Compared]]"
  - "[[Context Engineering for Coding Agents]]"
sources:
  - "[[github-docs-copilot-memory-and-instructions]]"
  - "[[openspec-concepts]]"
  - "[[github-gh-aw-repository-knowledge-layout]]"
  - "[[cca-professional-practitioner-guide]]"
  - "[[spec-kit-research]]"
  - "[[kiro-specs-docs]]"
---

# Knowledge Management in AI-Enabled SDLCs

How working AI-enabled development setups store what agents and people need to know. The page is built from primary material read on GitHub on 2026-12-19: GitHub's own documentation, the concepts of a widely used spec tool, and the layout of a GitHub repository that agents help build. It was written to check the wiki layout in [[Proposed architecture for project scaffolding and rule enforcement]].

## The main finding

None of the setups read keeps knowledge in one flat store sorted by document type. Each one separates knowledge by **what kind of thing it is and how long it stays true**, and gives each kind its own place, its own writer and its own way of being kept current. The reader's entry is the capability or the change, never the register.

## Seven kinds of knowledge

The table lists the kinds found, where each lives in the setups read, and how it is kept true.

| Kind | Where it lives in practice | How long it lives | How it is kept true | Who writes it |
|---|---|---|---|---|
| Rules and routing | One short file loaded every time: about 935 words in the repository read, with a table that routes a task to a skill | Until changed by a reviewed commit | Review; a size limit on what must fit at the front | People, or an agent through a pull request |
| Procedures | Skills, loaded only when the task matches a route | Until changed by a reviewed commit | Review | The same |
| Current behaviour | One spec page per capability, with its requirements and scenarios inside the page | As long as the behaviour holds | A change's deltas merge into it when the change is archived | The change that alters the behaviour |
| Work in flight | One folder per change: proposal, design, tasks, delta specs; or one folder per feature or enhancement | Until merged, then archived whole | Reviewed as a folder | The agent and the person on that change |
| Decisions | One numbered folder of records, append only; each record has a narrative for people and a normative part for agents | Permanent | Never edited after acceptance; superseded by a new record | The deciders, who may include an agent |
| Learned facts | A memory store: facts about the repository shared with collaborators, and preferences that follow one person | 90 days without reinforcement by default | Each fact cites the code that supports it and is checked against the current branch before use | Only the root agent; subagents read |
| Run state | A cache with a retention of days, files on a dedicated branch, or a managed comment on the work item | The run, the item or the trend | Overwritten by the next run | The running agent, through ordinary files synced for it |

(Sources: [[github-gh-aw-repository-knowledge-layout]] for rules, procedures, decisions and run state; [[openspec-concepts]] for current behaviour and work in flight; [[github-docs-copilot-memory-and-instructions]] for learned facts. Confidence high for what each source says, medium for reading them as one model.)

## What the setups agree on

- **The always-loaded part is small and routes to the rest.** One repository states it as a rule: load only the instruction file and the capability list at the start, and load task guidance lazily (Source: [[github-gh-aw-repository-knowledge-layout]]). The certification material gives the reason: accuracy and recall degrade as a context fills (Source: [[cca-professional-practitioner-guide]]).
- **Current state and change history are different stores.** Specs describe how the system behaves now; a change is a folder until it merges, and then an archive (Source: [[openspec-concepts]]). The plugin already holds the same rule for pages (a page shows the current state, history goes to a changelog).
- **Requirements belong to a capability.** In the spec tools read, a requirement is a section of its capability's page with its scenarios under it, not a file of its own in a register (Sources: [[openspec-concepts]], [[kiro-specs-docs]], [[spec-kit-research]]).
- **Everything for one change is in one folder.** Proposal, design, tasks and the spec deltas sit together, so a reviewer opens one place (Source: [[openspec-concepts]]). The enhancement proposals of one large open-source project use the same shape: a folder per proposal with a readme and a metadata file.
- **A learned fact is not a rule.** The platform's documentation says a stored fact is a judgment and should not be relied on as a rule that is always followed; rules go in instruction files, and even those do not guarantee compliance (Source: [[github-docs-copilot-memory-and-instructions]]). The certification material draws the same line between memory and enforcement.
- **A fact carries its evidence and an expiry.** Citations to the code, a check against the current branch at use, and retirement when not reinforced (same source).
- **Only one writer for shared memory.** The root agent writes; subagents read (same source).
- **Consolidation proposes, a person merges.** Memories update on their own; changes to checked-in instruction and skill files arrive as a pull request (same source).
- **Rigor follows risk.** A lite spec by default and a full one for cross-team, contract, migration or security changes (Source: [[openspec-concepts]]).

## Where they differ

- **Gates.** One spec tool rejects phase gates as a principle; the certification material and the delivery methods with sign-offs keep them. The disagreement is about ceremony inside a change, not about where knowledge lives.
- **Who may be a decider.** One repository lists an agent among the deciders of a decision record. The plugin reserves rulings for the operator.
- **Memory as files or as a service.** One platform keeps memory in a managed store with voting; one repository gives it to the agent as ordinary files synced before and after a run, because an agent asked to call a tool to save memory forgets or saves only the end of the run.

## What this says about the plugin's wiki

- **The flat row of type folders is the outlier.** One vault has 170 requirement pages, 384 story pages and 367 test-case pages beside one feature page. In the setups read, the 170 would be sections of a few dozen capability pages.
- **A story's records are scattered by type** (contracts in one folder, reviews in another, verification in a third). In the setups read they would sit in the story's or the epic's own folder and be archived with it.
- **The hot cache, the Carry-forward and the correction log are learned facts with no citation and no expiry.** That is where the reported stale-status failures came from.
- **The plugin's prompts are the reverse of the small routed file:** a 53 KB delivery skill against a 935-word instruction file with a routing table.
- **Already aligned:** pages hold the current state only; decisions carry who decided, when and on what evidence; workers do not write the shared log or the board; distillation proposes and the operator ratifies.

## Gaps

> [!gap] The spec tools were read for where knowledge lives, not for how well that works at the size of a long-running product. No source read reports a measured effect of one layout over another.

> [!gap] Two other tools already in this wiki (Spec Kit and Kiro) were not re-read; their layouts are taken from the existing source pages. One method's output layout (BMAD) was searched for and not found.

> [!gap] Only one decision record of about 1,257 was read in the repository, and none of its skills.
