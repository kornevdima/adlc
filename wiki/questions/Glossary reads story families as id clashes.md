---
type: synthesis
title: "Glossary reads story families as id clashes"
created: 2026-12-19
updated: 2026-12-19
tags:
  - adlc
  - wiki
  - glossary
  - upstream
status: resolved
upstream: [vault-f/UP-001]
related:
  - "[[Glossary links ids to work pages that share them]]"
  - "[[Identifiers with no glossary]]"
  - "[[Scripts]]"
  - "[[Upstream channel from vaults to the plugin]]"
---

# Glossary reads story families as id clashes

**Opened from** two reports under one key: a hand-delivered report in `.raw/upstream/` (written against 1.0.9) and an entry in the same vault's later ledger, read directly on 2026-12-19. The vault had removed its first ledger and numbered the new one from one again, so both carry the same number. Kind: plugin bug.

**Outcome:** a story numbered inside its epic, a test case named after its story and a decision with a two-part letter prefix each link to their own page. `build` and `link` print no `id-clash` line for them and exit 0.

## What happened

`glossary.py` read the id at the start of a filename as one letter prefix and one number. Three naming schemes the plugin itself prescribes did not fit:

1. **Stories numbered inside an epic** (prefix, epic number, story number). The script took the first two parts as the id, found every story of the epic under it, and printed one `id-clash ... unresolved, not linked` line per epic, each several kilobytes long, on every run. It also told the operator to rename the pages. The real result line was lost under them, and no story id was linked.
2. **Decisions with a two-part letter prefix.** The filename did not match at all, so `build` wrote no lookup table for them and `link` never linked them.
3. **Test cases named after a story and a case type.** These did not match either, and matched wrongly once two-part prefixes were allowed: the fix for point 2 alone would have printed a clash per story.

The hand-delivered report also found that `build` adds a "Plugin issues" section whenever the upstream ledger exists. In a vault that keeps `meta/` out of version control, the section still landed on the shared glossary page.

## Resolution (2026-12-19, shipped in 1.3.1)

- **One id grammar.** An id is a letter prefix followed by letter or number parts, ending in a number. The whole id is the page's id. Two pages clash only when they carry the same whole id.
- **Slug filenames.** In the form `<id>-<slug>` a number after the id may be the first word of the title. It counts as part of the id only when another page shares the first part with a different continuation.
- **One lookup table per letter prefix**, where the script used to cut at the last hyphen. Vaults with simple ids see the same tables as before.
- **The "Plugin issues" section** is left out when git ignores the upstream ledger or the glossary frontmatter says `plugin_issues: false`.
- `test_glossary.py` has 9 new vault tests (14 in all): the three naming schemes, a real clash still refused, the slug rule both ways, the section shown, ignored and opted out.
- Checked on a scratch copy of the reporting vault's wiki: `build` exits 0 with no `id-clash` line (it printed one per epic before) and the `link` dry run finds 742 first mentions in 136 pages.

The ledger entry proposed skipping a clash when every page in it carries a longer id of its own. The grammar does that without a special case, and the same rule covers the two-part prefixes of the earlier report.

## Open

- Vault-side: update the plugin, run `build`, then `link --apply`, and take out the filter on `id-clash` lines. The glossary page grows: on the reporting vault the lookup tables gain about 1,500 rows, most of them test cases. If that is too long for a page people read, a per-family opt-out is the next step; nobody has asked for it yet.
