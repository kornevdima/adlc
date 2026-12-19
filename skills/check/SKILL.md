---
name: check
description: Check the health of the vault: pages that do not parse, links by id that do not resolve, history kept in a page, stories whose requirement changes no longer fit, facts past their date, and what only a reader can judge. Use when asked to check, lint or audit the wiki.
---

# Check: a health report on the vault

## Steps

1. **What a script can check,** run now:
   - `adlc profile validate`: the profile fits its schema.
   - `adlc index build`: every page with an id parses; no id is on two pages.
   - `adlc lint`: the writing check, history kept in a page, links by id that do not resolve.
   - `adlc delta check --all`: every open story's requirement changes still fit the capability pages.
   - `adlc facts check`: facts with no citation, a citation that no longer resolves, or a date in the past.
2. **What only a reader can check:** run `lint-vault`. It works in its own context and returns a report.
3. Put the two together, the most serious first.

## The report

One line per finding: the page, what is wrong, what would fix it. A lead-in sentence before each group. Totals as numbers. Say what was not checked.

## Rules

- This skill reports. It fixes only what the operator asks it to fix.
- A finding in a closed epic's archive is history, not a defect.
- A broken link by id after a merge removed a requirement is real: the page still describes something that is gone.
