---
type: capability
title: "Return a book"
domain: "Lending"
status: live
owner: "product"
---

# Return a book

## Purpose

A member brings a book back. The librarian records the return, and a late return adds a fine to the member's account.

## Plan and status

Returns are live. Nothing is in flight.

## Requirements

### FR-201 Record a return

The system MUST close the loan when the librarian records the book as returned.

- status: implemented
- since: EPIC-900

#### Scenario: a return on time

- GIVEN a loan that is not overdue
- WHEN the librarian records the return
- THEN the loan is closed and the book is shown as on the shelf

### FR-202 Fine for a late return

The system MUST add a fine to the member's account when a book is returned after its due date.

- status: implemented
- since: EPIC-900

#### Scenario: a return three days late

- GIVEN a loan that is three days overdue
- WHEN the librarian records the return
- THEN a fine for three days is added to the member's account
