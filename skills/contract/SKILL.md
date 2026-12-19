---
name: contract
description: How the dispatcher writes one story's contract and its requirement changes, and how it puts a ruling question to the operator. Loaded by the contract step of the delivery workflow; not something a person runs.
user-invocable: false
---

# Writing a story's contract

The contract is the one page the builder builds from, the tester writes specs from, the reviewer checks the diff against and the verifier judges the running system against. You write it in the main context. A worker builds what a row says and nothing more.

The step leaves `contract.md` in the story's change folder, `wiki/changes/<epic>/<story>/`, and the story's requirement changes on the story page, passing `adlc delta check <story>`.

## Read first

1. The story page and its epic page, whole: the acceptance, the `Open` lines, the epic's `Rulings`. The page is right where memory disagrees with it.
2. `census.md` in the change folder, when there is one. Take its measured numbers over the story's claims. What it could not determine stays written as not determined.
3. Each requirement the story touches: `adlc index resolve FR-101` prints its page, section and base.
4. Each service of the story: its `AGENTS.md`, and `adlc profile show services.desk`, which gives its `layers`, `runnable` and `gates`.

Every ruling on the epic page that lands in this story gets a row. A ruling you cannot map to a row in any story is put to the operator before you go on.

## The page

Start from `templates/pages/contract.md`, with `status: draft`. Three sections, in this order.

### What is built

One row per thing the build must leave. Lead in with one sentence, then the table.

| Column | Holds |
|---|---|
| Behaviour | What can be observed afterwards, in the user's or the calling system's terms |
| Serves | The requirement id as a link, `[[FR-101]]`, or the epic ruling |
| Checked by | The scenarios below, by number, or a gate from the profile |

Rules for a row:

- **The outcome, not the mechanism.** Say what must be true afterwards, and what must keep working: "after a renewal the due date moves; the loan stays in the member's list". Name a mechanism only when a ruling fixed it.
- **Every row serves something.** A row with no requirement and no ruling is either out of scope or a missing requirement change.
- **Name the shared component or source.** When a behaviour comes from a component, a schema, a catalogue or a constant the code already has, the row gives its file and symbol, and says the build and the spec use that one. Never a copy made by hand: a spec that restates a list passes while the app's list changes.
- **In a story with several services,** each row names its service.

When the story moves something from one source to another (a fixed list to a table, a config value to a setting), add a readers table under the rows. Take the readers from the census or from a search for the symbol.

| Reader (file, symbol) | In this story | Until then the user sees |
|---|---|---|
| `desk/src/loans/limit.ts`, `maxLoans` | moved here | |
| `desk/src/reports/overdue.ts`, `LIMIT` | deferred to a later story | The old limit in the overdue report |

The reviewer checks the list against the diff.

### Scenarios

Open the section with the target the verifier must find: the address, the database, and one seed row the scenarios rely on. Then one scenario per case.

```markdown
#### S2 A sixth loan is refused

- Serves: [[FR-101]]
- Setup: a member with five loans; the spec creates the member and the loans and removes them after
- Do: borrow a book that is on the shelf
- Observe: the message from `desk/src/loans/messages.ts` key `loan.limit`; no sixth loan in the member's list
- Covered by: spec
- Instrument: the `e2e` gate of `desk`, filtered to the loans spec
- Done when: the spec exits 0 and fails with the limit check removed
```

Rules for a scenario:

- **Setup is spelled out.** The verifier changes only the data a scenario's own setup names, so a starting state you do not write down is a scenario skipped.
- **Covered by is one of three.** `spec`: the tester automates it. `verifier`: a person-style check in the running system. `not automated`: nobody in the run can see it, with the reason and who confirms it, usually the operator.
- **Cover only with what the service has.** Without `e2e` in the service's layers no tester runs, so `spec` is not a choice: the logic goes to a row checked by the `unit` gate. A service that is not `runnable` has no verifier.
- **Name the instrument, not the property.** The gate command from the profile, the service's own preview script, a screenshot of a named element at a named width. With a filter, write the direct runner command, not a wrapper that drops the flag.
- **The instrument must be able to see it.** A DOM test environment cannot see a layout; that scenario goes to the verifier.
- **A done-condition.** "Done when X is observed", never only "check X".
- **Effort follows what a wrong claim costs.** A claim that is invisible when it breaks, or cannot be undone, gets a spec that stays in the suite and a named mutation that must fail it. A claim one look settles gets one verifier scenario.
- **Every scenario of the story's requirement changes** maps to at least one scenario here.

### Not in scope

What a reader might expect and this story does not do, one line each, with the story that does it when there is one.

Something found while writing that is not this story goes here too, and gets a page: a new story with `status: planned` in the epic's folder, its id from `adlc index next US`. A defect is filed as a story of `kind: bug` only after its cause was read in the code or the failure reproduced. Until then it is a line under the story's `Open`, with the cause written as a hypothesis.

## Check every named fact against the code

Before the contract leaves your hands, each thing a row or a scenario names is looked up:

- a screen state: who can reach it, in the loader or the permission scope;
- a message key or a label: its spelling in the message catalogue;
- a list of reasons, a count, a status value: the action or the schema that defines it;
- a file, a symbol, a route: that it exists where the row says.

What you could not check is marked `unverified` on that line, for the tester to confirm. It is never written as fact.

For a story of `kind: bug`: the first scenario reproduces the failure as reported. If the cause is not measured, the contract says so and its first row is the reproduction, not a fix. A fix whose only check is something no worker can see is `not automated`, and it is reported as pending the operator's confirmation, not as fixed.

## The requirement changes

Under `## Requirement changes` on the story page, one block per requirement.

```markdown
### MODIFIED FR-101 in [[Borrow a book]]

base: e11e86

The system MUST let a member with no overdue loan borrow a book that is on the shelf, up to five loans at once.

#### Scenario: a sixth loan

- GIVEN a member with five loans
- WHEN they try to borrow a book
- THEN they are told the limit, and no loan is recorded

### ADDED SR-101 Record who changed a loan limit in [[Borrow a book]]

The system MUST record who changed a member's loan limit and when.
```

- `MODIFIED` replaces the whole requirement, so write the statement and every scenario as they read after the story, including the ones that do not change.
- `MODIFIED`, `IMPLEMENTED` and `REMOVED` carry `base` as their first line: the hash `adlc index resolve <id>` prints now. `REMOVED` adds one line on why.
- `IMPLEMENTED` is for a requirement the story builds as it is written. It takes no text.
- `ADDED` takes its id from `adlc index next <prefix>` and carries a title between the id and `in`.
- The capability page is a plain link with no alias. The requirement states what can be observed, with MUST, SHOULD or MAY.

Then run `adlc delta check <story>`. Exit 1 names what does not fit: a base that moved, an id that is taken, an id that is not on the page named. Fix the block and run it again. When a base moved because another story merged, rewrite the change on the requirement as it reads now.

Finish with `adlc lint <path of contract.md> <path of the story page>`.

## A ruling question to the operator

Ask when the contract needs a decision that is the operator's: a behaviour the requirement leaves open, a choice between two outcomes, a side effect of a ruling.

- **Outcome first.** Open with what the user will see or lose under each option. The mechanism comes second, if at all.
- **One decision per question.** Several questions may share one stop; one question never holds two decisions.
- **Every premise sourced.** A status, an earlier ruling, a requirement or "what the product does today" is given with the page, the file and symbol, or the command it was read from, checked now. A worker's figure you did not check is labelled "estimate, not measured".
- **Name the side effect.** When an option brings a mechanism that hides a control or removes an ability, say so in the option.
- **Recommend one option** and say what it costs.

```markdown
**Should a member at the limit be able to reserve a book?**

Today a member with five loans sees "loan limit reached" and no other action (`desk/src/loans/messages.ts`, key `loan.limit`; [[FR-101]]).

- A. Offer "reserve" beside the message. The member leaves with a place in the queue. Adds a requirement to [[Borrow a book]].
- B. Keep the message alone. Nothing changes for the member. Recommended: reservations are a later epic (EPIC-901, `Not in scope`).
```

A reply accepts only what it names. After a broad reply ("ok", "go on") to several questions, list back what you take as decided, one line each, and ask once. Write each ruling on the epic page under `Rulings`: what was decided, by whom, the date. A decision nobody has evidence for is not ruled on; it is a spike.

## Boundaries

- You write the contract, the requirement changes and nothing else: no code, no specs, no capability page. The merge rewrites the capability page when the story closes.
- A rejected contract comes back here. Change what the rejection names and run the delta check again.
- After its gate a contract changes only through the gate. A worker who thinks a row is wrong reports it; you decide.
