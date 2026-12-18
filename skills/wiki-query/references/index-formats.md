# Index formats and the JSON locator

Reference for `wiki-query`: the optional `wiki/index.json` locator and the shape of the index pages the skill reads. The skill body points here so that a worker that loads the skill to find one page does not load these formats.

## Generating `wiki/index.json` (optional locator)

A machine-readable mirror of the vault's frontmatter for large vaults where raw greps get noisy. Generate or refresh it with the bundled script:

```bash
# Resolve the skill directory across hosts (same pattern as wiki-lint).
SKILL_DIR=""
for cand in \
    "${CLAUDE_PLUGIN_ROOT:+$CLAUDE_PLUGIN_ROOT/skills/wiki-query}" \
    "$HOME/.claude/plugins/adlc/skills/wiki-query" \
    "$HOME/.codex/skills/adlc/skills/wiki-query" \
    "$HOME/.opencode/skills/adlc/skills/wiki-query" \
    "$HOME/.cursor/skills/adlc/skills/wiki-query"; do
    [ -n "$cand" ] && [ -d "$cand" ] && { SKILL_DIR="$cand"; break; }
done
python3 "$SKILL_DIR/scripts/build_index_json.py" .            # product wiki only
python3 "$SKILL_DIR/scripts/build_index_json.py" . --services # + the code wikis (services/*/wiki, service-wikis/*)
```

Ship it only when the vault is actually large (50+ pages or multi-wiki); small vaults don't need the moving part. Once it exists, `wrap-up` refreshes it each session and `wiki-lint` flags it when stale.

## Index Format Reference

The master index (`wiki/index.md`) looks like:

```markdown
## Domains
- [[Domain Name]]: description (N sources)

## Entities
- [[Entity Name]]: role (first: [[Source]])

## Concepts
- [[Concept Name]]: definition (status: developing)

## Sources
- [[Source Title]]: author, date, type

## Questions
- [[Question Title]]: answer summary
```

Scan the section headers first to determine which sections to read.

---

## Domain Sub-Index Format

Each domain folder has a `_index.md` for focused lookups:

```markdown
---
type: meta
title: "Entities Index"
updated: YYYY-MM-DD
---
# Entities

## People
- [[Person Name]]: role, org

## Organizations
- [[Org Name]]: what they do

## Products
- [[Product Name]]: category
```

Use sub-indexes when the question is scoped to one domain. Avoid reading the full master index for narrow queries.
