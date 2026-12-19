---
name: architecture-method
description: The per-service technical planning method: a service's drivers, domain model and decision records, written into that service's code wiki. Loaded by the discovery workflow at its service architecture step, and by the method worker when a dispatch names it.
user-invocable: false
---

# Architecture method

This method turns the requirements on the capability pages into what one service needs before it is built: what drives its design, how its domain is modelled, and which decisions are proposed. One dispatch covers one service.

**You write no requirement.** Requirements live on the capability pages and change through a story's delta. You cite them by id. A requirement the pages lack is an open question in your report.

## Where the pages go

Find the service's folder with `adlc profile show services.<service>.path`. Everything you write goes in `<service path>/wiki/architecture/`:

| Page | File | Holds |
|---|---|---|
| Drivers | `<service> drivers.md` | The requirements that shape the design, the quality scenarios, the constraints, the security thread, the constraints a contract must carry |
| Domain model | `<service> domain model.md` | Entities, rules that always hold, what the service owns, its neighbours |
| Decision record | `DEC-0007 <title>.md`, one per decision | A proposed decision, in the product wiki's decision format |

Nothing goes in the product wiki, and no page is named after a gate.

## The gates

The method has four checkpoints, in order. Each is a decision a person takes. You prepare what they rule on; you never write a verdict. In discovery the operator rules on a service's architecture at the run's `architecture-gate`. For an epic planned later, a verdict is a line under `## Gates` on the epic page, written by the dispatcher after the person rules.

| Gate | Question | What you prepare |
|---|---|---|
| 1 Requirements | Are the requirements this service serves understood? | The drivers page |
| 1.5 Domain | Is the domain modelled? | The domain model page |
| 2 Decisions | Are the design decisions taken? | The decision records, as `proposed` |
| 3 Workflow | Can the service be built, tested and shipped? | Nothing written: the gate commands are in the profile (`adlc profile show services.<service>.gates`). Report a layer or a gate that is missing. |

Each page builds on the one before it. If the model shows a requirement is unclear, go back and put it in the drivers page as an open question. Do not design around it.

Method document: `${CLAUDE_PLUGIN_ROOT}/references/shift-left/shift-left-engineering-advisor.md`. Read its core rules and its gap checklist. It is written for a conversation and for another layout, and `${CLAUDE_PLUGIN_ROOT}/references/shift-left/_index.md` lists how it was adapted. Where either names a folder, an id scheme, a page per gate, a workflow page, an interview or a "does this look right" question, this skill applies instead: your inputs come from the dispatch, and open points go in the page.

## Steps

1. **Read the inputs.** The requirements this service serves (`adlc index register requirements`, then the capability pages), the product pages (`wiki/product/prd.md`, `context.md`, the service's domain page), the existing pages under `<service path>/wiki/`, and the rulings on the epic page when the dispatch names an epic.
2. **Find your way in the code.** Use the code navigation tool your session has, or Grep. Map the modules, the data stores and the calls to other services that the requirements touch.
3. **Confirm every claim about the code in the code.** Before you write "extends the existing loan table", open the file that shows it. A claim you could not confirm is written `unverified, from the sources` and listed under open questions.
4. **Look for requirements that cannot both hold.** Two that contradict each other are an open question for the operator, never a quiet choice inside a decision record.
5. **Write the pages in order:** drivers, domain model, decision records.
6. **Check each page** with `adlc lint <page>`. The link check does not cover a code wiki, so confirm each id you link with `adlc index resolve <id>`.

## The drivers page

```markdown
---
type: architecture
service: desk
---

# Desk drivers

## Requirements that drive the design
- [[FR-101]] Borrow an available book: the loan and the shelf count change together.

## Quality scenarios
### [[NFR-101]] Checkout time
- Source: a librarian at the desk
- Stimulus: records a loan
- Environment: opening hours, 40 desks active
- Response: the loan is stored and the due date is shown
- Measure: within 2 seconds at the 95th percentile

## Constraints
- Technical: the catalogue is read through its API, never its database.

## Security
- [[SR-101]]: a change to a loan limit is written to an audit record that the desk cannot edit.

## Constraints for a contract
- [[FR-101]]: the loan count MUST be checked and the loan written in one transaction. From [[DEC-0007]].

## Open questions
- Does a renewal count as a new loan for the limit? Answer: the head librarian. Blocks [[FR-101]].
```

- **A driver** is a requirement that changes the design, with one line on why. Do not copy the whole register.
- **A quality scenario** restates one `NFR` so it can be tested: source, stimulus, environment, response, measure. The heading is the requirement's id. A measure the requirement does not state is an open question, not a number you choose.
- **Constraints** are technical, organisational or regulatory, each with where it comes from.
- **Security is its own section.** Every `SR` this service serves is there, with what it means for the design.
- **Nothing happens by itself.** When a requirement says something happens automatically, name what makes it happen (a job, a queue, a trigger) as a constraint or an open question.
- **An open question** names who can answer it and what it blocks.

## Constraints for a contract

A story's contract is written later, by another step. What it must respect from the architecture is stated here, so the contract writer does not have to derive it:

- One line per constraint, under the id of the requirement it binds. A story inherits the lines of every requirement it builds or changes.
- Each line is a MUST or MUST NOT that can be checked in a diff or in a test: a transaction boundary, an interface that may not change, a data rule, a call that must be safe to repeat.
- Each line ends with where it comes from: a decision record, a quality scenario or a constraint.
- A line that rests on a `proposed` decision says so. It binds only once the decision is accepted.
- When the dispatch names a story, list the lines that apply to it in your report, by id.

## The domain model page

```markdown
---
type: architecture
service: desk
---

# Desk domain model

## What this service owns
## Entities
## Rules that always hold
## Neighbours
## Diagram
```

- **What this service owns:** the data and the behaviour no other service may change. Link the product domain page by its file name.
- **Entities:** every entity with all its fields, types and relations. Never shorten a data model or an interface for brevity.
- **Rules that always hold:** each invariant with the requirement it comes from, as in "a member holds at most five loans ([[FR-101]])". A rule a user can observe and no requirement states is an open question.
- **Neighbours:** each service or outside system this one talks to, which side depends on the other, and how they integrate (a call, an event, a shared file). A call to another system or an event says how a repeat or a failure is handled.
- **Diagram:** Mermaid, inline.

## Decision records

Copy `${CLAUDE_PLUGIN_ROOT}/templates/pages/decision.md` for each decision. It has the same sections as a product decision: context, decision, alternatives considered, consequences, rules.

- **Status is `proposed`.** Leave `decided_by` and `decided_on` empty. The operator accepts a record; you never do.
- **The id** comes from `adlc index next DEC`. The index does not read a code wiki: look at the numbers already in the service's `architecture/` folder, take the higher, and name every new id in your report.
- **Context** cites the drivers the decision serves, by requirement id.
- **Alternatives considered** has at least two real options, each with why it was not chosen. Present the options before the recommendation.
- **Rules** restates the decision as MUST and MUST NOT lines. These are the lines the drivers page repeats under "Constraints for a contract".
- **`evidence`** links the page that shows the choice works. When nobody has tried it, leave it empty and propose a spike in your report: the question, what counts as answered, and the record it feeds. You never run the spike.
- **An accepted record is never edited.** A change of mind is a new `proposed` record whose context names the one it would replace.
- **Not a decision for this method:** whether a vendor or a tool is approved, buy or build, a subscription or a budget, the compliance class of the data. Report these for the operator and continue with what does not depend on them.

## Boundaries

- One service per dispatch. What you see in another service goes in your report.
- No requirement, no story, no contract, no feature code, no test.
- No design for something no requirement asks for.
- A stricter review bar for named paths is a line in the service's `AGENTS.md`, and the operator's to add. Propose it in your report.
- No commercial terms from a statement of work: effort, team size and shape, hiring, rates, budgets.

## Report

Add to the lines every worker's report carries:

- Per gate, what is ready to be ruled on and what is still open.
- The open questions, each with who can answer it.
- The decision records drafted, by id, and the spikes proposed.
- The claims left unverified.
