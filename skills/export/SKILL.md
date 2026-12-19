---
name: export
description: Produce an office document or a diagram from a wiki page, for someone outside the vault. Use when asked to export, to make a Word, Excel, PowerPoint or PDF file, or to draw a diagram from a page.
---

# Export: a wiki page as a document

## Steps

1. Which page, which format, who it is for. One deliverable per run.
2. Check the page first: `adlc lint <the page>`, and `adlc lint --only commercial <the page>` when it came from a statement of work.
3. Run `render-export` on it. It works in its own context and writes the file under `.adlc/local/exports/`.
4. Several deliverables run at once, one `render-export` each.
5. Tell the operator where each file is.

## Rules

- The wiki page is the source. A correction is made on the page and exported again, never in the exported file.
- An export is one person's working file: it is not committed.
- A page with open points is exported with them visible, or not at all. Ask which.
