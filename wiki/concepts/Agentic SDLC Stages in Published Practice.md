---
type: concept
title: "Agentic SDLC Stages in Published Practice"
created: 2026-12-19
updated: 2026-12-19
confidence: medium
tags: [concept, agentic-sdlc, lifecycle-stages, gates, maturity-model, readiness, governance]
status: draft
sources: ["[[redhat-agentic-sdlc-core-concepts]]", "[[microsoft-ai-led-sdlc-azure-github]]", "[[gitlab-ai-native-maturity-ladder]]", "[[claude-ai-native-sdlc-playbook]]", "[[aws-ai-dlc-phases-and-stages]]", "[[kiro-specs-docs]]", "[[spec-kit-research]]", "[[bmad-method-docs]]", "[[vibe-coding-new-sdlc-day1]]"]
related:
  - "[[Agentic Lifecycle Methods Compared]]"
  - "[[Agentic Orchestration Levels]]"
  - "[[Gates as Checkpoints Without Documents]]"
  - "[[Software Lifecycle Inputs and Handoffs]]"
---

# Agentic SDLC stages in published practice

How vendors staged the agentic software development life cycle (SDLC) in 2025 and 2026, and where their models agree. This page adds three models read on 2026-12-19 (Red Hat, a Microsoft demonstration, GitLab's maturity ladder) to the five already compared in [[Agentic Lifecycle Methods Compared]].

The short answer: the vendor models agree on a spine of intent, spec, plan, build, verify, review, ship and operate, with the output of operations fed back in as new intent. They agree on two human gates: approval of the intent or spec before agents build, and human review of the pull request before merge. They agree less on a production release gate and on how much of verification a person signs. No consultancy model with named phases and gates was read; that part of the question stays open.

## Phases, roles and gates per model

The table has one row per model. The first three rows are new; the rest summarize pages already in the wiki.

| Model (date) | Phases | Roles | Human gates | Confidence |
|---|---|---|---|---|
| Red Hat agentic SDLC (2026-07-27) | Plan, Build, Verify, Ship | Engineers define, shape and review; unnamed agents do the work; a dashboard is the source of truth | Intent approval before the autonomous run; steering when the system asks; final review of the closing pull request | medium |
| Microsoft AI-led SDLC demonstration (2026-02-05) | Spec, implementation, code quality review, build and deploy, day-two operations | Developers, architects, testers, reliability engineers remain and manage agents; coding agent, quality tooling, operations agent | Pull request review; approved action types in operations. No stated spec review or production gate | medium |
| Anthropic AI-native SDLC playbook (2026-08-21) | Plan, Design, Build, Test, Deploy, Maintain, as a loop | Product owner, engineer, tech lead, code owner; agent at every stage; verifier subagent | Product owner accepts intent and spec; engineer accepts the plan; code-owner approval; named release authorization for production | high |
| AWS AI-DLC (2025-11 and guide fetched 2026-11) | Initialization, Ideation, Inception, Construction, Operation; 33 stages | One agent following rules; the user approves | Approval at the end of every in-scope stage in Ideation, Inception and Operation; per-Unit approval in Construction, optionally automatic; verification gate at each phase boundary | medium |
| Kiro specs (fetched 2026-11) | Requirements, design, tasks, then execution | Editor agent; the user reviews | Review of each of the three documents; Quick Spec has none | medium |
| GitHub Spec Kit | Constitution, specify, plan, tasks, implement | One agent session; the user edits the files | The user reviews each file before the next command | medium |
| BMAD (fetched 2026-11) | Clarify, Plan, Build and verify, Learn and adjust | Skills, with a product owner and one build skill | Requirements and architecture reviewed before stories | low to medium |

(Sources: [[redhat-agentic-sdlc-core-concepts]], [[microsoft-ai-led-sdlc-azure-github]], [[claude-ai-native-sdlc-playbook]], [[aws-ai-dlc-phases-and-stages]], [[kiro-specs-docs]], [[spec-kit-research]], [[bmad-method-docs]])

## Where the models agree

### Phases most share

The table maps each shared phase to the models that name it.

| Shared phase | Named by | Confidence |
|---|---|---|
| Intent or requirements, written down before any build | All seven | high |
| Design or spec as its own artifact | Anthropic, AI-DLC, Kiro, Spec Kit, BMAD, Microsoft (through Spec Kit); Red Hat folds it into Plan | high |
| Plan or task breakdown | All seven; Red Hat as epics, Microsoft as an issue | high |
| Build by agents | All seven | high |
| Verify or test as a phase apart from build | Red Hat, Anthropic, AI-DLC, Microsoft (as quality review); Kiro and Spec Kit leave it inside task execution | medium |
| Ship or deploy | Red Hat, Anthropic, AI-DLC, Microsoft; out of scope for Kiro, Spec Kit and BMAD | medium |
| Operate, with findings returned as new work | Anthropic, AI-DLC, Microsoft; Red Hat does not state it | medium |

Two further points of agreement:

- Deploy is deterministic. Microsoft runs deployment on pipelines with no agents, and Anthropic stops the agent at the production gate. Confidence medium (two sources).
- The spec-focused tools (Kiro, Spec Kit, BMAD) stop at implemented code. The full life cycle models add ship and operate. A harness that wants both needs the second group for its later stages. Confidence medium.

### Human gates

| Gate | Stated by | Not stated by | Confidence |
|---|---|---|---|
| Approve the intent or spec before agents build | Red Hat, Anthropic, AI-DLC, Kiro, Spec Kit, BMAD | Microsoft demonstration | high |
| Approve the plan or task list before code changes | Anthropic, AI-DLC, Kiro, Spec Kit | Red Hat, Microsoft | medium |
| Human review of the pull request before merge | Red Hat, Anthropic, Microsoft; GitHub's rollout guide says the agent cannot merge its own pull request (search result, not fetched) | AI-DLC uses per-Unit approval in its place | high |
| Named approval for production release | Anthropic; AI-DLC through its Operation stage approvals | Red Hat, Microsoft | medium |
| Human sign-off on verification results | AI-DLC at phase boundaries | Red Hat describes its evaluation gates as automated | low |

The direction of travel is the same in every full life cycle model: fewer gates, placed at intent and at the pull request, with automated checks between. Red Hat calls this moving from in the loop to on the loop. AI-DLC allows per-Unit approval to run automatically once the user opts in. GitLab describes a designed human review line that autonomy must be earned behind. Confidence medium.

### Readiness conditions before agents build

No single model publishes a full readiness checklist. Assembled across the models, four conditions recur.

| Condition | Stated by | Confidence |
|---|---|---|
| A committed rules file for the project: standards, stack, test policy | Spec Kit constitution (also in the Microsoft demonstration), Anthropic (CLAUDE.md, skills, hooks), AI-DLC practices discovery | high |
| An approved intent or spec for the change | All except the Microsoft demonstration | high |
| The existing code is mapped before change | AI-DLC reverse engineering stage for brownfield only; GitLab's agent-ready repositories at stage 2 | medium |
| Verification exists and runs without a person: tests, evaluations, automated checks | Anthropic (each session checks its own work; evaluations in CI), GitLab stage 3, the Google whitepaper (tests and evaluations both required), the Microsoft constitution's test-first rule | medium |

> [!gap] None of the sources read defines what agent-ready means for a repository in checkable terms. GitLab uses the phrase without a list on the page read.

## Maturity and adoption stages

One published ladder was fetched: GitLab's six stages, Ad hoc, Assisted, Delegated, Rewired, Orchestrated, AI-native, each with a condition for the step up ([[gitlab-ai-native-maturity-ladder]]). The Google whitepaper already in the wiki gives a three-position spectrum: vibe coding, structured AI-assisted coding, agentic engineering ([[vibe-coding-new-sdlc-day1]]). The wiki's own four-level ladder is in [[Agentic Orchestration Levels]].

No source read names the three situations this research asked about as one set: greenfield agent-run work, an existing product with a team, and AI-assisted hand work. The pieces exist separately:

- Greenfield versus brownfield is a branch inside one method, not a maturity level. AI-DLC adds a reverse engineering stage for brownfield work. The Microsoft demonstration is a new application built from scratch. Confidence medium.
- Hand work with AI help is GitLab stage 1 (Assisted) and Google's structured AI-assisted position. Confidence medium.
- Method depth scales with the size of the change, not with the project: BMAD picks an entry point by how formed the idea is, Kiro offers Quick Spec with no gates, AI-DLC skips stages that are out of scope. Confidence medium.

The mapping below is this page's inference, not a published model. Confidence low.

| Situation | Closest published position | What the sources say must be true first |
|---|---|---|
| AI-assisted hand work | GitLab stage 1, Google structured AI-assisted | Sanctioned access and a clear policy |
| Existing product with a team | GitLab stage 2, AI-DLC brownfield path | Agent-ready repositories, code mapped, bounded tasks, human review of each output |
| Greenfield agent-run work | GitLab stages 3 to 4, Red Hat on the loop, the Microsoft demonstration | Rules file, approved spec, automated verification, a designed review line |

> [!gap] Other maturity models appeared only as search results and were not read: the SEI and Accenture AI adoption maturity model (five levels: Exploratory, Implemented, Aligned, Scaled, Future Ready), Gartner's 2026 maturity model for AI-native software engineering (abstract only), and vendor ladders from Augment Code, Vention and Tessl. Their stage definitions are not recorded here. Confidence low that any of them distinguishes greenfield from brownfield.

## Consultancies

> [!gap] No consultancy life cycle with named phases and human gates was read. The fetch budget went to three vendor pages. What follows comes from search result excerpts only. Confidence low throughout.

- McKinsey, "Rewiring software delivery for the agentic era" and "Beyond the copilot: Scaling the agentic product development life cycle": the excerpts recommend rewiring the product development life cycle to remove human handoffs, show agentic squads across requirements, design, build and deployment, and call knowledge graphs the unlock for agent autonomy. A related excerpt describes a two-shift model with humans on the day shift setting direction and enforcing quality. No gate list was visible.
- Thoughtworks, Looking Glass 2026: the excerpt defines AI-first software delivery as generative and agentic systems across requirements, design, development, testing, deployment and maintenance, and says the goal is not fully autonomous development. No gate list was visible.
- Deloitte, Accenture, PwC and IBM pages appeared in results and were not opened.

## Contradictions between sources

- Removing handoffs versus keeping gates. The McKinsey excerpt recommends eliminating human handoffs across the life cycle. Anthropic, AI-DLC and Red Hat each keep named human gates. These may be compatible, since a handoff is not a gate, but the McKinsey text was not read. Confidence low.
- Spec review. Six models gate the spec; the Microsoft demonstration sends a generated spec to the coding agent as an issue with no stated review. Confidence medium.
- Who signs verification. AI-DLC puts a human verification gate at each phase boundary; Red Hat describes automated evaluation gates. Confidence medium.

## What this means for a delivery harness

- Stage names that match the most models: plan (intent and spec), build, verify, ship, operate. Review sits between verify and ship as the pull request gate. Confidence medium.
- Two gates are safe defaults for any project type: intent or spec approval, and human review before merge. A release gate is the third and is stated by fewer sources. Confidence medium.
- Project type changes the preconditions, not the phases. Brownfield adds a mapping step before planning; hand work with AI help needs none of the pipeline. Confidence low, because it rests on the inferred mapping above.
