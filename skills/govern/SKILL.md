---
name: govern
description: Decide whether a tool or a vendor may be used for a purpose before anything is built on it: intake, vendor review, buy or build, compliance scope, and what to do when a vendor is acquired or closes. Use when asked whether a tool is approved, to compare buying with building, to review a vendor, or for the state of the approvals.
---

# Govern: a ruling on a tool or a vendor

This comes before discovery and delivery. Its outcome is a decision record the operator accepted. A ruling covers one tool for one purpose and carries a date by which it is reviewed. The session-start hook reports a ruling past its date; a person decides what follows.

## What is being asked

| The question | What you produce |
|---|---|
| May we use this tool for this purpose | An intake: the use, the data it touches, who owns it, the alternatives |
| Is this vendor sound | A vendor review: viability, terms, what would force a second review |
| Buy or build | A comparison of total cost over the period that matters, with every figure sourced |
| Which rules apply | The compliance scope for this use: what data, where it goes, which obligations |
| A vendor was acquired, closes or changes its terms | A review of every ruling on that vendor, each with a migration checklist |
| Which approvals do we have, and which are due | The register, as printed. Nothing is written |

The forms are in `${CLAUDE_PLUGIN_ROOT}/references/governance.md`. Each says which section of the decision record it fills.

## Steps for a ruling

1. Take the question and the use case. One use case, one ruling: a tool approved for one purpose is not approved for another, and its compliance scope is not carried over.
2. Look at what exists: `adlc index register approvals --tool "<tool>"`. A ruling for the same tool and purpose is superseded, never written twice.
3. Gather the facts, each from a source: the vendor's own pages read in full, the contract, the project's profile (`adlc profile show risk`, `adlc profile show access`).
4. Fill the form for the question.
5. Draft the record under `wiki/decisions/` from `${CLAUDE_PLUGIN_ROOT}/templates/pages/decision.md`, with the id from `adlc index next DEC` and status `proposed`. Its frontmatter carries `scope: governance`, `tool`, `use_case` and `expires`, a date no more than a year ahead unless the operator names another. The body has the alternatives with why each was not chosen, and the rules that follow as MUST and MUST NOT lines.
6. Run `adlc index build` and fix what it reports about the record.
7. Put it to the operator: the outcome first, then the options. They accept it or not; you do not.

## A vendor event

1. `adlc index register approvals --tool "<vendor>"` lists every ruling that depends on it.
2. For each accepted one, draft a new `proposed` record that supersedes it. Its decision is one of: keep with conditions, move to another tool, stop the use. Its Consequences section holds the migration checklist from the reference.
3. A purpose the tool serves that has no ruling gets an intake first, marked "after the fact" in its Context, so there is a record to review.
4. Put the set to the operator as one question per ruling.

## A status question

Print `adlc index register approvals` and say what is `expired` or `soon`, and which record to open first. Never answer from memory.

## Rules

- A vendor's claim about itself is marked as the vendor's.
- A figure with no source is an estimate and is labelled one.
- An accepted record is never edited. A change of mind is a new record that supersedes it.
- A ruling that limits what an agent may do says so in the record's Rules section. When it binds the whole team, name the line for the vault's `AGENTS.md` in your report; the operator adds it. Only a command kept for the operator goes into the profile.
- Requirements, stories and architecture are not written here. A ruling's compliance scope is input to `discover`.
- What a company pays for and does not use is outside this skill: report it in one line and go on.
