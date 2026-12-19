---
type: source
title: "Claude Certified Architect, Professional: a practitioner guide (community book)"
source_type: github-repository
author: "vkorost (community author; built from Anthropic's documentation)"
date_published: 2026-12
url: "https://github.com/vkorost/claude-certified-architect-professional-guide"
confidence: medium
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, certification, architect, lifecycle, discovery, feasibility, guardrails, human-review, handoff, enforcement]
key_claims:
  - "The professional architect exam, version 1.1 effective 2026-12-07, has seven domains with weights: solution design 18%, models and context 13%, integration 21%, evaluation 17%, governance and safety 16%, stakeholder communication and lifecycle 7%, developer productivity and enablement 8%."
  - "The lifecycle is discovery, design, handoff, monitoring, iteration, held as a chain of obligations: a phase output is real only if a later phase consumes it."
  - "Discovery is finished when four things are agreed in writing by people who can commit: the measured baseline, the target, the constraints and the owner."
  - "A feasibility verdict is a written deliverable issued before the build, with three outcomes: yes, yes if (with the condition written down and owned), and no."
  - "A guardrail must clear two bars: a failure is shown to be caught before anything ships, and a point of control outside the model can turn the action down. Prompt wording, records after the fact and anecdote do not count."
  - "Memory files are context and do not bind; a hook is enforcement. A convention written into a memory file and treated as a control is a named anti-pattern."
  - "Human review is routed by harm (reversibility, repeatability, who bears it), with triggers written before any case is seen."
  - "Handoff is finished when the receiving team can run, diagnose and change the system without access to the builder; it needs the reasoning behind decisions, the operating procedures and a set of checks."
---

# Claude Certified Architect, Professional: a practitioner guide (community book)

A 21-chapter book on GitHub for the professional-level architect certification. It is unofficial. Its author states that the corpus is Anthropic's own documentation (close to 500 pages, downloaded in August 2026), the published exam guide of July 2026, and the revised guide effective 2026-12-07 researched on 2026-11-30, and that every behavioural claim carries an endnote with the documentation page's address. The repository had 58 stars when read on 2026-12-19. The preface says a language model wrote the book and tells the reader to check its references. What was read: the readme, the preface, the summary section of all 21 chapters, the exam coverage map for four of the seven domains, and six sections in full. The chapters' full text (about 96,000 words) was not read end to end.

This is the nearest published statement of what the vendor expects an architect to do across an engagement. It is one author's reading of the exam guide and the documentation, so its wording is the author's, not the vendor's.

## The seven domains

The table lists the exam's domains and weights as the guide reports them for version 1.1.

| Domain | Weight |
|---|---|
| Solution design and architecture | 18% |
| Claude models, prompting and context engineering | 13% |
| Integration | 21% |
| Evaluation, testing and optimization | 17% |
| Governance, safety and risk management | 16% |
| Stakeholder communication and lifecycle management | 7% |
| Developer productivity and operational enablement | 8% |

## The lifecycle and what each phase owes the next

The guide names five phases: discovery, design, handoff, monitoring, iteration. It treats them as a chain of obligations. A phase output counts only if a later phase consumes it: a reusable evaluation set does, a status deck does not.

- **Discovery** is finished when four things are agreed in writing by people who can commit to them: the baseline (measured, not remembered), the target (what number, by when), the constraints, and the owner. A prompt, a model choice and screen designs are not discovery outputs.
- **The feasibility verdict** is a written answer, issued before the build starts, to whether this can be built inside the stated constraints. It has three outcomes: yes; yes if, where the condition is written down and has an owner; and no, with what would have to be true for the answer to change.
- **Acceptance criteria come before the evaluation that measures them.** A criterion pins the threshold, the sample size and the instrument; without any one of the three it cannot be checked.
- **Handoff** is finished when the team taking over can run the system day to day, work out what went wrong when it misbehaves, and change it without breaking something, with no access to whoever built it. Three artifacts get there: the reasoning behind each design decision, the operating procedures, and a set of checks the new team can run. The project's history and timeline are not part of it.
- **Monitoring** looks at the system on a schedule, judges it against test cases topped up from real traffic, and lets that judgment decide whether a change ships. Acting on the calendar, on a vendor release or on a complaint are the three named failures.

## Enforcement

- **Two bars for a guardrail.** Someone can show that a failure of this kind is caught before anything ships, and there is a point of control outside the model that can turn the action down. Record keeping after the fact, prompt hygiene and self-reported anecdote fail both bars.
- **The unencoded policy.** A rule that exists in prose, a conversation or a system prompt and nowhere in machinery holds only as long as the model chooses to comply.
- **A "never" has two places to live:** a control on what can be drafted, and a gate on what is authorized to leave.
- **Memory is context; hooks are enforcement.** Memory files are loaded at the start of a conversation and inform without binding. To block an action whatever the model decides, the documentation's remedy is a hook before the tool call. A convention written into a memory file and treated as a control is the named anti-pattern.
- **Where a setting lives.** Organization-wide enforcement sits above where any individual can write; team-shared configuration sits in the versioned repository.
- **Permission and isolation are different controls.** A permission mode decides whether a tool call runs and whether the user is asked; isolation restricts what a running command can reach.

## Human review

Review is routed by what goes wrong when the decision is wrong: whether it can be undone, whether one bad decision repeats across similar cases, and who bears the cost. Transaction size is not the axis. The triggers are written before anybody sees a case, so the same case comes out the same way whoever is working.

## Design doctrine that bears on a delivery harness

These points come from the chapters' own summary sections.

- **Three owners.** The model for judgment over ambiguity, deterministic systems for facts and calculation, people for accountable decisions. Most design defects are a fact held by the wrong owner. "The same case must always get the same answer" is a requirement on a deterministic component, not on the model.
- **The delegation boundary is placed by stakes, not confidence:** what a wrong result costs while nobody notices, whether it can be undone, and whose name is on it.
- **Pattern selection.** One step is an augmented call, a settled path is a workflow, and only a path that emerges during the work is an agent. If the variation could have been written down in advance as a branch, it is a workflow with a condition. Step boundaries are an asset: they are where a design validates, attributes cost and stops.
- **A second agent is justified by two properties only:** instructions, tools or constraints that cannot coexist, and sub-tasks that do not consume each other's results. Splitting removes designed ordering, halt on exception and a single audit trail, so one component must own sequencing.
- **The uncatchable failure** is a subagent returning a confident, well-formed, wrong result. The countermeasure is a verification pass that re-derives claims from source and defaults to refuted when uncertain.
- **A subagent definition earns its keep** only when the work comes back repeatedly and needs handling that differs from the default.
- **Prompts.** A contradiction is removed, never arbitrated. A rule ignored in a long prompt is fixed by position and structural separation, not by repetition or emphasis. A capability upgrade is a reason to re-examine instructions that compensate for weaknesses that no longer exist. A reusable prompt asset has one centrally owned version and enters the context only for the tasks that need it.
- **Context.** The window is working memory, and accuracy and recall degrade as it fills, silently and unevenly. Loading on demand pays when most of a catalog is irrelevant to a given request. A skill's body loads only when used.
- **Grading ladder.** Code-based checks first, then model-based, then human; climb only when the rung below cannot make the judgment. A review means something only when whatever reviews knows nothing of what wrote.
- **Experiments.** The question and the sample size are fixed before the run. A difference smaller than run-to-run spread is not a result, and most of that spread is in the harness.
- **Access.** A grant is sized to the job and enforced where the model cannot reach. A writing agent is constrained in three places: what its identity may do, which operations are exposed to it, and which actions need a person.
- **Repository settings.** From a committed project file, deny and ask rules apply at once, while allow rules wait until a teammate trusts the folder. A non-interactive run loads a project's hooks and servers with no trust dialog unless bare mode is used.
- **Documentation.** Three readers: the implementer, the operator, the reviewer. A decision record is written, dated, attributed and carries the rejected alternatives. Anything written down that will silently become untrue needs a mechanism keeping it current or a note of when it was true. Raw history (tickets, chat) is not a handoff.
- **Debugging.** Take the cheapest observation that separates the leading hypotheses and leaves the state intact. A change made before diagnosis destroys attribution. When access is denied, diagnose before widening it.

## The lifecycle domain in the exam blueprint

The stakeholder and lifecycle domain has three skills in the guide effective 2026-12-07: unsupportable commitments in requirements and service levels; architecture decision records; and operational handoff completeness. Its weight was halved to 7%. The developer enablement domain has three: packaging and distributing workflows (plugins, hooks, subagents, managed settings, and which controls are enforced centrally so the workflow stays safe unattended); configuration of permission modes, hooks and subagents; and accountability for generated code.

## What it does not give

> [!gap] The book is a study guide. It does not publish the exam itself, a stage-by-stage delivery method with named sign-offs, or anything about forward-deployed engagements as a commercial motion. The full text of most chapters was not read; their summary sections were.

> [!gap] The seven domains and weights are the guide's report of the exam guide; the vendor's own exam guide was not read here.

## Related

- [[Anthropic Deployment Phases and Partner Certification]]
- [[four-role-based-claude-certifications]]
- [[Project Qualification Gate for Coding Agents]]
- [[Gates as Checkpoints Without Documents]]
