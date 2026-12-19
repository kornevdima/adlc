---
name: reader-obsidian
description: What an ADLC vault needs when its reader is Obsidian: opening the vault, and Bases files that show pages as tables and cards. Loaded only when the project's reader is Obsidian; not something a person runs.
user-invocable: false
---

# Reader: Obsidian

A vault's pages are plain Markdown and need no reader. When the project reads them in Obsidian, three things help.

## Opening the vault

Open the folder that holds `wiki/` as the vault, not `wiki/` itself, so links between the product wiki and a service's code wiki resolve. Hide what is not content in the editor's file list: `.adlc/`, the services' source folders, tool caches.

## What Obsidian does not know

- **A link by id.** `[[FR-101]]` shows as an unresolved link, because the id is a section of a capability page and not a file. That is accepted: the page still reads, and `adlc index resolve FR-101` says where it lives. Do not "fix" such a link by pointing it at a heading.
- **Registers and the board.** They are printed by `adlc index register <name>` and `adlc index board`. Do not build a page that lists them by hand.

## A Bases file, when a person wants a table of pages

A `.base` file is YAML that shows pages as a table, cards or a list, filtered by their frontmatter. Use one for pages that are files: stories by status, decisions by date, sources by confidence. It cannot list requirements, which are sections.

```yaml
filters:
  and:
    - file.inFolder("wiki/changes")
    - 'type == "story"'
properties:
  status:
    displayName: Status
views:
  - type: table
    name: Stories
    order:
      - file.name
      - epic
      - status
    groupBy:
      property: status
```

Rules that are easy to get wrong:

- A filter that holds a quote, a colon or a bracket is itself quoted: `'type == "story"'`.
- `file.inFolder("...")` takes the path from the vault root. `file.hasTag("...")` takes the tag without `#`.
- A formula is named under `formulas:` and used as `formula.<name>`; a property is used by its plain name.
- Save the file under `wiki/meta/`. Embed it in a page with `![[stories.base]]`.
- A Bases file is a view. It never replaces `adlc index build`, and nothing reads it but Obsidian.

## Setting up access for an agent

An MCP server or the REST plugin lets an agent read and write notes through Obsidian. They are optional: every skill works on the files. If the project wants one, `${CLAUDE_PLUGIN_ROOT}/references/mcp-setup.md` and `${CLAUDE_PLUGIN_ROOT}/references/rest-api.md` describe the setup.
