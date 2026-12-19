---
type: capability
title: "Borrow a book"
domain: "Lending"
status: live
owner: "product"
---

# Borrow a book

## Purpose

A member takes a book home. The librarian records the loan at the desk, and the member is told when the book is due.

## Plan and status

Borrowing is live. The loan limit is being raised from three to five in [[EPIC-901]].

## Requirements

### FR-101 Borrow an available book

The system MUST let a member with no overdue loan borrow a book that is on the shelf.

- status: implemented
- since: EPIC-900

#### Scenario: a book on the shelf

- GIVEN a member with no overdue loan
- WHEN they borrow a book that is on the shelf
- THEN the loan is recorded and the due date is shown

#### Scenario: an overdue loan

- GIVEN a member with an overdue loan
- WHEN they try to borrow a book
- THEN they are told which loan is overdue, and no loan is recorded

### BR-101 Three loans at once

A member MUST NOT hold more than three loans at once.

- status: implemented
- since: EPIC-900

### NFR-101 Checkout time

A checkout MUST complete within 2 seconds at the 95th percentile, measured at the desk terminal over one working day.

- status: specified
