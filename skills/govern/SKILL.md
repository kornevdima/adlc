---
name: govern
description: Decide whether a tool or a vendor may be used for a purpose before anything is built on it: intake, vendor review, buy or build, compliance scope. Use when asked whether a tool is approved, to compare buying with building, or to review a vendor.
---

# Govern: a ruling on a tool or a vendor

This comes before discovery and delivery. Its outcome is a decision record the operator accepted, and nothing is built on a tool until there is one.

## What is being asked

| The question | What you produce |
|---|---|
| May we use this tool for this purpose | An intake: the use, the data it touches, who owns it, the alternatives |
| Is this vendor sound | A vendor review: viability, terms, what would trigger a second review |
| Buy or build | A comparison of total cost over the period that matters, with every figure sourced |
| Which rules apply | The compliance scope for this use: what data, where it goes, which obligations |
| What do we already have | The tools in use, who owns each, which are unused |

The forms for each are in `${CLAUDE_PLUGIN_ROOT}/references/governance.md`.

## Steps

1. Take the question and the use case. One use case, one ruling: a tool approved for one purpose is not approved for another.
2. Gather the facts, each from a source: the vendor's own pages read in full, the contract, the project's profile (`adlc profile show risk`, `adlc profile show access`).
3. Fill the form for the question.
4. Draft a decision record under `wiki/decisions/` with the id from `adlc index next DEC`, status `proposed`, the alternatives and why each was not chosen, and the rules that follow as MUST and MUST NOT lines.
5. Put it to the operator: the outcome first, then the options. They accept it or not; you do not.

## Rules

- A vendor's claim about itself is marked as the vendor's.
- A figure with no source is an estimate and is labelled one.
- An accepted record is never edited. A change of mind is a new record that supersedes it.
- When a ruling limits what an agent may do, it is also set in the profile's access field.
