---
type: decision
id: DEC-0010
status: accepted
decided_by: "the head librarian"
decided_on: 2026-06-01
evidence:
superseded_by:
scope: governance
tool: Cardex
use_case: Scan a member card at the desk
expires: 2026-09-01
---

# DEC-0010 Cardex scans the member cards

## Context

- Use: the desk scans a member's card to open their record.
- Tool or vendor: Cardex, a scanner with its own driver.
- Asked by, and who owns the use: the desk lead; the head librarian owns it.
- Data it touches: the card number only.
- Risk: low.
- Class of the data: internal. Kinds of data: none personal.
- Controls required before use: none.

## Decision

Cardex is approved for this purpose and for no other.

## Alternatives considered

Typing the card number: not chosen, because it is slow and error-prone.

## Consequences

The ruling is reviewed by its date. A new purpose for Cardex needs its own ruling and its own compliance scope.

## Rules

- The desk MUST read a card number through the Cardex driver.
- The driver MUST NOT send a card number outside the branch network.
