---
name: page-dialect
description: How a wiki page is written in an ADLC vault: frontmatter, links by id, the page formats and what a page may not hold. Loaded by anything that writes a page; not something a person runs.
user-invocable: false
---

# Page dialect

A vault's pages are plain Markdown with YAML frontmatter and wikilinks. They read in any editor; a reader that knows the index also follows links by id and shows registers and the board.

## Where a page goes

| Folder under `wiki/` | Holds | Format |
|---|---|---|
| `product/` | The PRD, the context, one page per domain | Free, with frontmatter |
| `capabilities/` | One page per capability, named by what a user can do | `${CLAUDE_PLUGIN_ROOT}/templates/pages/capability.md` |
| `changes/<EPIC>/` | The epic page and a folder per story | `epic.md`, `story.md`, `contract.md`, `review.md`, `verification.md` in `${CLAUDE_PLUGIN_ROOT}/templates/pages/` |
| `changes/archive/<EPIC>/` | A closed epic, moved whole | Unchanged |
| `decisions/` | Numbered decision records, never edited after acceptance | `decision.md` |
| `guides/` | User documentation, tutorials, runbooks | Free |
| `sources/` | One page per ingested source | Written by `ingest-source` |
| `meta/` | The log, the upstream ledger | Free |

A service's code wiki, `<service path>/wiki/`, uses the same `changes/<EPIC>/<STORY>/` path for that service's records, and `architecture/` for its drivers, domain model and decision records.

No folder holds a register and no page is a generated list. A register is printed by `adlc index register <name>` and the board by `adlc index board`.

## Frontmatter

- The first line of the file is `---`. Keys are lower case. A value with a colon, a hash or a leading bracket is quoted.
- Every page has `type`. A page with an id has `id`, and the file is named by it: `US-901.md`, `DEC-0007 A loan is renewed once.md`.
- `status` is a plain word. A list is written `[a, b]` or as `- item` lines.
- Dates are `YYYY-MM-DD`.

## Links

- A link to anything with an id is the id alone: `[[FR-101]]`, `[[US-901]]`, `[[DEC-0007]]`. `adlc index resolve <id>` says where it lives. Do not link to a requirement by its heading text.
- A link to a page without an id is its file name without the extension: `[[Borrow a book]]`. An alias follows a pipe: `[[Borrow a book|borrowing]]`. Inside a table cell the pipe is escaped, `\|`.
- A new id comes from `adlc index next <prefix>`, never from memory.
- An embed is a link with `!` in front: `![[shot.png]]`.

## What a page holds

- A page says what is true now. No dated update blocks, no "was X, now Y", no struck-through text. Why something changed is on the story that changed it, and a closed epic keeps its history in the archive.
- A requirement is a section of its capability page: `### FR-101 Borrow an available book`, one or two sentences with MUST, SHOULD or MAY that state what can be observed, then `- status:` and `- since:`, then scenarios as `#### Scenario: <the case>` with GIVEN, WHEN, THEN lines. Only a story's merge changes that section; a writer changes a requirement by writing a change on a story page.
- One `#` title per page. Headings are in sentence case.
- A callout is a quote block with a type: `> [!note]`, `> [!warning]`, `> [!gap]` for something a source does not say.
- A table has a sentence before it that says what it lists.

## Before you finish

Run `adlc lint <the page>`: it runs the writing check, the check for history in a page, and the check that every link by id resolves. Fix what it reports.
