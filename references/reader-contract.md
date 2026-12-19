# The reader contract

What a reader of an ADLC vault can rely on. A reader is any program that shows a vault to a person: it renders the Markdown pages together with the data under `.adlc/`. The plugin's side of the contract is the page formats and the files named here. The reader presents them; it does not shape them, and it writes none of them.

The `adlc` command answers every question below from the same files, so a vault is usable with no reader at all.

## The files

The table lists each file a reader may read, whether every checkout has it, and the schema that describes it. The schemas are JSON Schema files in the plugin's `schemas/` folder.

| File | In every checkout | Schema |
|---|---|---|
| `wiki/**/*.md` | Yes | The page formats: `templates/pages/` and the `page-dialect` skill |
| `.adlc/profile.json` | Yes, committed | `adlc.profile/1` |
| `.adlc/workflows/<id>.json` | When the project edits a workflow, committed | `adlc.workflow-override/1` |
| `.adlc/local/index.json` | After `adlc index build` on that machine | `adlc.index/1` |
| `.adlc/local/runs/<run>/state.json`, `workflow.json`, `inputs.json`, `log.jsonl` | Only on the machine that ran the run | `adlc.run/1`, `adlc.workflow/1` |
| `.adlc/local/readiness/<date>-<epic>.json` | Only on the machine that computed it | `adlc.readiness/1` |
| `.adlc/local/facts.jsonl` | Only on the machine that stored them | `adlc.fact/1`, one object per line |
| `.adlc/local/manifest.json` | Only on the machine that ingested | `adlc.manifest/1` |

Everything under `.adlc/local/` is one operator's and is not in git. A reader shows it when it is there and says nothing when it is not. What the team needs from a run is also on a page: a gate's verdict and the readiness verdict are lines in the `Gates` section of the epic page.

## Paths

- In `index.json`, `page` is relative to `wiki/`. `service_records` paths are relative to the vault root, because they point into the services' code wikis.
- A service's code wiki is `<the service's path in the profile>/wiki/`.
- A story's folder is `changes/<EPIC>/<STORY>/` in the product wiki and the same path in each service's code wiki. A closed epic is under `changes/archive/<EPIC>/`.

## What a reader does, and from what

The table gives each thing a reader shows, the data it comes from, and the command that prints the same.

| The reader | From | The same from the command |
|---|---|---|
| Follows a link written as an id, `[[FR-101]]`, to its page and section | `index.json`: `ids[<id>].page` and `.section` | `adlc index resolve <id>` |
| Shows the requirement, story, bug, epic and decision registers | `index.json`: `registers`, then each id's entry | `adlc index register <name>` |
| Shows the rulings on tools and vendors, and which are due for review | `index.json`: `registers.approvals`; each entry's `tool`, `use_case` and `expires`. Due is computed, not stored: past the date, or within the profile's `governance.warn_days` (60 when absent) | `adlc index register approvals` |
| Shows the project's definitions: the id families, the domains with their capabilities and terms, every id | `index.json`: `terms` (term, definition, domain, page, translations), `capabilities` and `ids` | `adlc index glossary` |
| Shows the board: the stories of each open epic by status | `index.json`: entries of kind `story` and `bug`, their `epic` and `status` | `adlc index board` |
| Opens an epic as one thing: its page, its stories, each story's records in the wiki and in every service's code wiki | `index.json`: a story's `records` and `service_records` | `adlc index change <epic>` |
| Lists the capabilities first, each with its requirements | `index.json`: `capabilities` | `adlc index capabilities` |
| Shows where a run stands | `runs/<run>/state.json` with `workflow.json` for the order of steps | `adlc run status`, `adlc run list` |
| Shows the readiness verdict for an epic | The newest `readiness/<date>-<epic>.json`, or the line on the epic page | `adlc ready --epic <id> --last` |
| Marks a fact past its date | `facts.jsonl`: `recheck` | `adlc facts list`, `adlc facts check` |
| Shows which sources are ingested | `manifest.json` | `adlc sources status` |

## What a reader must know about the data

- **A requirement is a section, not a file.** Its entry has `page` and `section`; the section is the text of a level-3 heading on a capability page.
- **A requirement an open story adds** is in the index with `status: proposed` and the story page as its `page`, until the story is merged.
- **A removed requirement leaves the index.** A link to it from an archived epic no longer resolves, and a reader shows it as plain text.
- **An entry's `status` is the page's own word.** The board's column order is `planned`, `ready`, `in-progress`, `review`, `blocked`, `done`, then any other status by name.
- **`archived` marks an epic and its stories** under `changes/archive/`. A board leaves them out unless asked.
- **A step of a run is named by its id, or `id[item]`** inside a fan-out. `fanout` in the state gives each fan-out's items.
- **The index is rebuilt, never merged.** A reader that finds none can run `adlc index build`, or build the same from the pages; it never writes one by hand.

## Versions

Every file carries `schema`, a name and a number: `adlc.index/1`.

- A field added, or an allowed value added, keeps the number. A reader ignores a field it does not know.
- A field removed or renamed, or a field whose meaning changes, raises the number. The plugin's release notes say so.
- A reader checks the number of each file it reads and refuses one it does not know, with the file and the number in its message. It does not guess.
- The page formats have no number. A change to them is a change to the `page-dialect` skill and the templates, and ships with a release of the plugin.

## What the plugin does not promise

- The text output of a command. A program reads `--json`.
- The files the hooks keep under `.adlc/local/` (`ports.json`, `handbacks.json`), and the contents of `work/`, `exports/`, `spikes/` and `reflection/`.
- That `.adlc/local/` exists.
