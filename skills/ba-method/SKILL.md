---
name: ba-method
description: The business analysis method, from ingested sources to an approved backlog. Loaded by the discovery workflow at its product, capabilities, capability page and backlog steps, and by the method worker when a dispatch names it.
user-invocable: false
---

# Business analysis method

This method turns source pages into a vault's product pages, capability pages and backlog. The dispatch names one mode (`product`, `capabilities`, `capability-page`, `backlog`) or one specialised task. Do that one only.

Paths that start with `templates/` or `references/` are under `${CLAUDE_PLUGIN_ROOT}/`.

## Rules for every mode

- **Read the source pages, not the raw files:** the pages under `wiki/sources/`, and what the wiki already holds (`adlc index register requirements`, and the same for `epics` and `decisions`).
- **Nothing without a source.** What the sources do not settle is an open question that names who can answer it. So are two sources that disagree.
- **Scope goes in the wiki, commercial terms do not.** A statement of work, a proposal or a contract mixes the two. Left out: effort (hours, person-days, sprints of a named team), team size and shape, hiring and availability, rates, prices, budgets and payment milestones. A delivery plan keeps its phases, their order and dependencies, and loses the figures. After such a source, run `adlc lint --only commercial <page>` on every page you wrote, fix every finding, and report what you left out.
- **Roles, not people.** No person's name, headcount or contract value in a page.
- **A shipped behaviour is confirmed in the code,** or named in your report as unverified.
- **Ids are taken, never invented.** `adlc index next <prefix>` prints the next free id. Take one, save the page that uses it, then take the next. Never renumber.
- **You do not rule.** A product decision the sources force is drafted from `templates/pages/decision.md` as `wiki/decisions/DEC-0007 <title>.md`, `status: proposed`. A team choice (a tool, a branching rule) is no decision record: report it.

## Mode: product

Writes `wiki/product/prd.md`, `context.md` and one page per domain. Method document: `references/ba/ba-prd.md`.

1. Read every source page the dispatch names, and each accepted ruling on a tool (`adlc index register approvals --status accepted`): what its compliance scope requires of the product goes under quality or scope, with the record's id.
2. Write `prd.md`: frontmatter `type: product`, `title`, `status: draft`, then the sections below.
3. Write `context.md`: the services, the outside systems, and who depends on whom, as a list or a Mermaid diagram.
4. Write one page per domain, `wiki/product/<Domain>.md`: what it is responsible for, the services that implement it, its relations to the other domains, and a `## Terms` section with one line per term, `- **Term**: its definition`. A term is defined on one domain page only; `adlc index build` reports one defined twice with different words. A project that writes in a second language adds a `## Terms in translation` table: the term, then a column per language.

The PRD says why and what, never how. Its sections: purpose; users (one line per role); what a user can do (one line per outcome, in the user's words, grouped by role); scope; non-goals (each with its reason, or it is an open question); quality (the thresholds the sources state); open questions (each with who can answer it and what it blocks).

## Mode: capabilities

Draft the capability list for the operator to approve. **Write nothing under `wiki/capabilities/` in this mode.**

1. From the PRD, the domain pages and the source pages, list the capabilities. A capability is one thing a user can do, named verb first: "Borrow a book", not "Loan module" and not "Checkout screen".
2. Check the list: every outcome in the PRD lands in exactly one capability, none covers a non-goal, and two roles with different goals are two capabilities.
3. Return the list in your reply, one line per capability: the name, the domain, who uses it and what it lets them do, its source pages. Add what you could not place.

The dispatcher records the step with the names as a JSON list: `adlc run record capabilities-draft --set capabilities='["Borrow a book", "Return a book"]'`. When the operator rejects the list, redraft it from their changes.

## Mode: capability-page

One approved capability, one page: `wiki/capabilities/<capability name>.md`.

1. Read the capability's source pages, its domain page and the PRD.
2. Copy `templates/pages/capability.md`, which shows the format. Fill the frontmatter (`status: planned`, `owner` as a role) and the purpose, for a newcomer.
3. Write each requirement as a section under `## Requirements`, behaviour first.
4. Run `adlc index build`. If it reports one of your new ids on two pages, take a fresh id for yours.

Method documents: `references/ba/ba-elicitation-synthesizer.md` to extract requirements from interviews and notes, `references/ba/ba-test-case-generator.md` for the scenarios a requirement needs.

Format rules:

- **The heading** is the id, a space and a short title, as in `### FR-101 Borrow an available book`. The prefix says the kind: `FR` what a user can do, `NFR` a quality with a threshold, `SR` a security rule, `BR` a business rule.
- **The first paragraph** is the requirement in one or two sentences: what a user or a downstream system can observe, never how it is built. MUST is what the product cannot ship without, SHOULD is wanted, MAY is optional. What the product will not do is a non-goal in the PRD.
- **The small list** carries `status: specified` and nothing else.
- **Scenarios** are given, when, then lists. Write the normal case, then one per refusal, limit and error a user can meet. An `NFR` that states its own threshold, sample and instrument needs none.
- **One behaviour per requirement.** Two things a user can observe are two requirements. A security rule is an `SR`, never an `NFR`.
- **Other sections** are added only when the capability crosses services, exposes a contract or handles personal data. A process a reader must see is a Mermaid diagram in one.

Report the open questions for this capability and the source page behind each requirement.

## Mode: backlog

Turn the capability pages into epics and stories. Method document: `references/ba/ba-user-story-factory.md`, with `invest-criteria.md` and `story-splitting-patterns.md` in `references/ba/references/`.

1. Read the capability pages and each service's architecture pages when they exist.
2. Group the work into epics, each one outcome a user will see. Take the id with `adlc index next EPIC` and write `wiki/changes/EPIC-901/EPIC-901.md` from `templates/pages/epic.md`: the goal, and the stories by id in the order they run. Leave the other sections empty.
3. Split each epic into stories, each one slice a user can see working, small enough to build and verify alone. Take the id with `adlc index next US` and write `wiki/changes/EPIC-901/US-901/US-901.md` from `templates/pages/story.md`, with `status: planned` and the services it touches.
4. Write the acceptance: one line per thing that can be observed when the story is done, naming the requirements it builds by id.
5. Write the story's requirement delta (below).
6. Run `adlc delta check <story>` for each story, then `adlc delta check --all`, and fix what they report.

A question nobody has evidence for becomes a story with `kind: spike`: its acceptance is the question and what counts as answered. A question a person must answer before a story can be built is a line under that story's `## Open` that starts with `Blocking:`, with who answers; the backlog is not accepted while one is there. Any other open point is a plain line.

### The requirement delta

Under `## Requirement changes`, a story states only what it changes in the text of the capability pages. The story template shows the four kinds; delete the ones you do not use.

- **`ADDED`** carries a new id, the title and the capability page as a link with no alias: `### ADDED SR-101 Record who changed a loan limit in [[Borrow a book]]`.
- **`MODIFIED`** carries the whole requirement as it reads after the story, with every scenario that stays, because the merge replaces the section. A title between the id and `in` renames it.
- **`IMPLEMENTED`** names a requirement the story builds as the page already states it, with no text: the merge sets its status.
- **`REMOVED`** carries one line on why the requirement goes.
- **`base`** is the first line under a `MODIFIED`, `IMPLEMENTED` or `REMOVED` heading: the hash `adlc index resolve <id>` prints.
- You never run `adlc delta merge` and never edit a capability page in this mode.

Report the order of epics you recommend and any story that depends on a story in another epic.

## Specialised tasks

Read the method document before you write; if it does not open, report `blocked`. The result is a wiki page where the dispatch says. When it names no place, ask for one in a `Needs:` line. The tasks:

| Task | Document in `references/ba/` | Feeds |
|---|---|---|
| Shared conventions | `ba-suite-orientation.md` | Every task below: read it first |
| Requirements from notes | `ba-elicitation-synthesizer.md` | Requirement sections |
| Stakeholders | `ba-stakeholder-analyzer.md` | The PRD's users, by role |
| A workshop | `ba-workshop-facilitator.md` | Open questions and their answers |
| A process model | `ba-process-modeler.md` | A Mermaid section on a capability page |
| Gap analysis | `ba-gap-analysis.md` | Proposed stories, one per gap to close |
| Business case | `ba-business-case-builder.md` | A proposed decision record |
| A tender | `ba-rfi-rfp-analyzer.md` | Requirements and open questions |
| Scoring solution options | `ba-solution-assessment.md` | A proposed decision record |
| Test cases | `ba-test-case-generator.md` | Scenarios |
| Change control, traceability | `ba-requirements-lifecycle.md` | A story's delta; `adlc index register requirements` |
| The analysis approach | `ba-planning-monitor.md` | A plan without effort or staffing figures |
| Team meeting material | `ba-scrum-events-pack.md` | What the dispatch asks for |

A document's supporting tables are in `references/ba/references/<name>.md`; read the ones it names. The documents were written for another layout. Where one names a folder, an id scheme, a register page, a page per requirement or an office file, this skill applies instead: a requirement is a section of its capability page, a change to one is a story's delta, a list is `adlc index register <name>`, and the output is Markdown.

## Boundaries

- One mode or one task per dispatch.
- No contract, test code or architecture, and no office file: those are other steps.
- No gate verdict and no status change on an epic or a story.
- Check every page you wrote with `adlc lint <page>`.
