# Service worktrees: one repository, a branch per service

A way to keep a vault and its services in one repository. Each service's code is on its own branch, checked out as a git worktree at `services/<service>`. The main branch holds the vault and ignores `services/`, so its history holds no code. Nothing in the profile names this layout: to the plugin a service is the folder `services.<service>.path` points to, whether that folder is a worktree, a clone or a link.

Use worktrees when the operator wants one repository and one remote for everything. Use separate repositories when the services already have their own, or when different teams own them.

## Layout

The table shows what each branch holds and where it is checked out, for a vault with two services.

| Branch | Checked out at | Holds |
|---|---|---|
| `main` | the vault root | `wiki/`, `.adlc/`, `.raw/`, `AGENTS.md` |
| `<service-a>` | `services/<service-a>` (a worktree) | that service's code, its `AGENTS.md` and its code wiki, `wiki/` |
| `<service-b>` | `services/<service-b>` (a worktree) | the same for the second service |

The branches never merge into each other. Each service branch starts as an orphan branch, so it shares no history with the main branch.

```
<vault>/
├── .gitignore            # contains /services/ and .adlc/local/
├── .adlc/                # the profile; local state is ignored
├── wiki/                 # the product wiki
└── services/             # ignored on main; one worktree per service branch
    ├── <service-a>/
    │   └── wiki/         # the service's code wiki: architecture/, changes/
    └── <service-b>/
```

## Setting it up

The vault needs a commit first: `git init`, then commit what `adlc init` wrote. For each service, run the plugin's script from anywhere:

```bash
sh <plugin>/bin/add-service-worktree.sh <vault> <service>
```

It adds `/services/` to `.gitignore` when the line is missing and checks out the service branch at `services/<service>`, creating it as an orphan branch with `git worktree add --orphan`, which needs git 2.42 or later. It is safe to rerun and commits nothing. Then:

1. Commit `.gitignore` on the main branch.
2. Tell the profile where the service is: `adlc profile set services.<service>.path services/<service>`. The `init` skill sets its layers and gate commands.
3. Commit the first code on the service branch.

A fresh clone gets the worktrees back with `git worktree add services/<service> <service>` per service, or by rerunning the script. Push each branch on its own; the main branch's push does not carry them.

## Where a service's records go

A story's review and verification for a service are written into that service's code wiki, at `services/<service>/wiki/changes/<epic>/<story>/`, and its architecture pages into `services/<service>/wiki/architecture/`. Both are inside the worktree, so they are committed on the service branch, with the code they describe.

## Commits

A story that changes a service makes a commit on the service branch for the code and that service's records, made in the worktree (`git -C services/<service> commit`). The product wiki's pages for the story (the story page, the contract, the capability pages its merge changed) are committed on the main branch. The story's id goes in both messages, so `git log --all --grep <id>` finds the pair.

## Line endings

Worktrees on Windows and macOS share one object store, so a file checked out with CRLF in one worktree shows as changed in another. `adlc init` writes a `.gitattributes` with `* text=auto eol=lf` at the vault root; add the same line on each service branch.

## Cleaning up

`git worktree remove services/<service>` drops a checkout and keeps the branch. `git worktree prune` clears entries whose folder was deleted by hand.
