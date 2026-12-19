---
name: write
description: Write or translate a document for a human reader: a guide, a help page, a report, a question pack, a proposal. Use when asked to write up, document, summarise for someone, or translate a page.
---

# Write: a document for a reader

## Steps

1. **Who reads it and what will they do with it.** Ask once if the request does not say.
2. Load `writing-method` and read the rule set it points to.
3. Collect the facts from the wiki (`locate`) and the code, each with its source.
4. Write. A page for the vault goes under `wiki/guides/` and follows `page-dialect`. A document for someone outside the vault is drafted as a page first.
5. Run `adlc lint --only writing <the page>` and fix what it reports. When the source was a statement of work or a proposal, also `adlc lint --only commercial <the page>`.
6. If they need an office document, hand the page to `export`.

## Translating

Keep the structure, the ids, the commands and the file names. One term for one thing, taken from the project's own terms for that language when it has them: `adlc index glossary <term>` prints the word a domain page's `Terms in translation` table gives. A term the table lacks is put to the operator once and added to that table.

## Rules

- A long document can be written by the `method-worker` with `writing-method`, so the read stays out of this context.
- A claim with no source in the wiki or the code is marked as an assumption or left out.
- What the reader must decide or do comes first, not last.
