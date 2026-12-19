# Moving a vault to version 3

Version 3 has no migration. A vault in the version 1 layout is not converted: a new vault is scaffolded, and the old one is read as a source. The time that takes is accepted; what it buys is a wiki sorted by what the product does, with nothing carried over that nobody checked.

Stay on 1.3.3 until you choose to move. This version does not read a version 1 vault's board, ledger or registers, and its skills have other names.

## What changes for a person

The table lists what a version 1 vault had and what replaces it.

| Version 1 | Version 3 |
|---|---|
| One page per requirement, in a requirements folder | A requirement is a section of its capability page; `adlc index register requirements` prints the register |
| Feature pages, user-story pages, epic pages in their own folders | One page per capability; one folder per epic under `wiki/changes/`, with a folder per story holding its contract, review and verification |
| The board and the registers as Markdown pages | `adlc index board` and `adlc index register <name>`; a reader shows them from the index |
| The run ledger, the hot cache, per-folder indexes and changelogs | A run's state under `.adlc/local/runs/`; `adlc run status`; history is in the change that made it and in the archive |
| Vault modes and a `Toolset:` block in `AGENTS.md` | The delivery profile, `.adlc/profile.json`, set with `adlc profile set` |
| The skills `wiki`, `adlc`, `wrap-up`, `wiki-query` and the rest | `init`, `discover`, `deliver`, `assist`, `ask`, `write`, `research`, `close`, `export`, `govern`, `check`, `help` |
| Rules a worker was told | Rules a hook holds: env files, app code, `.adlc/`, the worker's report |

## Steps

1. **A new folder beside the old vault,** with the services' repositories in it or linked as before. Keep the old vault as it is; nothing in it is changed.
2. **`init`** in the new folder: the profile, each service's gate commands run once, the settings lines from `references/permissions.md`, a readiness verdict.
3. **Copy the old vault's raw sources** into the new `.raw/`. They are ingested again.
4. **Look at what the old vault holds:** `adlc sources vault <the old vault's folder>` lists every page with an id, by kind.
5. **`discover`,** with the old vault as a source: `adlc run start --workflow discovery --input old_vault="<its folder>"`. You approve the capability list before any requirement is written, and you accept the backlog at the end.
6. **Every requirement keeps its id,** or you drop it by name: the run stops while an id of the old vault is neither in the new wiki nor dropped with `adlc sources drop <id> --why "..." --by "<your name>"`.
7. **Closed epics:** bring one over as a folder under `wiki/changes/archive/`, or leave it in the old vault as history. Your choice, per epic.
8. **Open work:** a story in flight is written as a story in the new layout by the backlog step. It starts again from its contract.
9. **The reader:** a reader that knows only the version 1 layout shows the new vault as plain pages. What it needs is in `references/reader-contract.md`.
10. **The upstream ledger:** copy `wiki/meta/adlc-upstream.md` over as it is, and close the entries `references/upstream-shipped.md` lists.

## What is not carried over

The operator profile's correction log, the usage page and the logs stay in the old vault. Standing rulings that bind the team become lines in the new `AGENTS.md`; the rest is one person's and goes under `.adlc/local/reflection/`.

## Not verified

No real vault has been moved this way yet. The discovery run was walked by a test on a fixture with three requirements. Move a copy first.
