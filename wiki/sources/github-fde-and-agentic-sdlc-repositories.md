---
type: source
title: "GitHub search pass: forward-deployed courses, certification guides and agentic SDLC methods"
source_type: github-search
author: "various repository authors"
date_published: 2026-12-19
url: "https://github.com/search?q=forward+deployed+engineer+course&type=repositories"
confidence: low
status: reviewed
created: 2026-12-19
updated: 2026-12-19
tags: [source, github, forward-deployed, certification, agentic-sdlc, stages, sign-off]
key_claims:
  - "One community method publishes seven stages with a named human sign-off on four of them: specify (product owner), design (tech lead), test (human reviewer), release (release owner)."
  - "A sibling skills collection states that rules should shrink over time and that mechanical rules are promoted to deterministic checks."
  - "A twelve-factor statement of the agentic life cycle puts a mission brief and a spec before any task and formal review on all agent-generated code."
  - "A generalized playbook for one data platform orders the work as integrate, model, operationalize, govern the actions, extend with AI."
  - "Nothing about the xAI partner accreditation's content was found on GitHub."
---

# GitHub search pass: forward-deployed courses, certification guides and agentic SDLC methods

A search of public GitHub repositories on 2026-12-19, run after the web research found few published stage models. Repository searches for forward-deployed engineer courses, playbooks and certification study guides returned many results; code searches for the xAI partner accreditation returned none. Only readme outlines were read, except for one book filed on its own page: [[cca-professional-practitioner-guide]]. Star counts are as seen on the day and say nothing about accuracy.

## Certification study material

The search found more than ten community repositories for the foundations-level architect certification, the largest with about 5,600 stars, and one book for the professional level. The professional book is the one with a lifecycle and gates: see [[cca-professional-practitioner-guide]]. One foundations guide gives this reading rule for exam questions: if a rule must always hold, the answer is usually enforcement in code, not a stronger prompt.

## Agentic SDLC methods

The table lists the stage model of the one method read that names a sign-off per stage (`ericgandrade/agentic-sdlc`, 117 stars, MIT).

| Stage | Question | What it leaves behind | Sign-off |
|---|---|---|---|
| 1 Discover | Is it worth doing, how big and risky is it | A scored issue | none |
| 2 Specify | What exactly must it do | A spec with numbered acceptance criteria and non-goals | Product owner |
| 3 Design | How will we build it | A plan with tasks, dependencies and decisions | Tech lead |
| 4 Build | Does each task pass its test | Commits traced to tasks and criteria | none |
| 5 Test | Does it do what was asked and nothing else | A pull request with fresh evidence and review findings | Human reviewer |
| 6 Release | Can we ship it and undo it | Release notes, a rehearsed rollback | Release owner |
| 7 Operate | Is it working, what did we learn | An ops record, incidents, retrospective actions | none |

Two other repositories from one organisation are close to this plugin's own ground:

- **A team skills collection** (`tikalk/adlc-team-skills`, 151 stars) lists nine problems it solves. Among them: a spec contract before code; graders that are binary, with nothing merged automatically; session learnings extracted as records; and rules that "should shrink over time, not grow", with mechanical rules promoted to deterministic checks.
- **A twelve-factor statement** (`tikalk/agentic-sdlc-12-factors`, 37 stars). The ten factors read: strategic mindset; context scaffolding; mission definition, a brief in the tracker that produces a version-controlled spec; structured planning; two execution loops, synchronous and delegated; the human as the final filter; adaptive quality gates, with formal review for all agent-generated code; risk-based testing; traceability from intent to code; strategic tooling.

A handbook for executives and practitioners (`danielmeppiel/agentic-sdlc-handbook`, 213 stars) was seen and not read.

## Forward-deployed courses and playbooks

- **A generalized playbook for one data platform** (`manuelbomi/palantir-foundry-fde-playbook`) orders the work in five phases, each with the question it answers and the failure if skipped: integrate, model, operationalize, govern the actions, extend with AI. It adds a first-week discovery checklist of six questions. These are build phases of a data product, not engagement stages with gates.
- **A thirty-day learning path** (`vivianaranha/30-day-forward-deployed-engineer-playbook`) names four weeks: discover and define; design and prototype; integrate and deliver; operate, measure and scale.
- **A course with twelve reusable skills** (`Arun-Nagarathanam/forward-deployed-engineer-course`) includes a human release gate with rollback, a monitor for silent failures and a model watch with a human sign-off.
- **A course built on five capstones** (`ranadhir19/fde-architect-course`): messy data with a policy change mid-project, a regulated deployment with a security review, proving return against a baseline with a canary and a control, rescuing a distrusted deployment, and a timed hiring simulation.

## What was not found

> [!gap] No repository found carries the content of the xAI partner accreditation: code searches for its name and for the network's name returned nothing. No repository found carries notes from a vendor's forward-deployed training with phases and exit criteria. The course repositories were read at the level of their readme outlines only.

## Related

- [[Agentic SDLC Stages in Published Practice]]
- [[Forward-Deployed Engineering Engagement Stages]]
- [[Research FDE governance and wiki structure]]
