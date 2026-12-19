# adlc

**Agentic Development Life Cycle harness.** A plugin for Claude Code that keeps a project's knowledge in a Markdown wiki and builds stories from it with agents, under checks. The model does the judgment, scripts hold what must always be true, and a person decides what a person should decide.

This is version 3. It is designed clean: a vault from version 1 is not converted, it is read as a source by a new one ([`references/moving-to-v3.md`](references/moving-to-v3.md)). The last release for a version 1 vault is 1.3.3.

## What it is made of

The table lists the parts and what each one does.

| Part | What it does |
|---|---|
| **The wiki** | One page per capability, with its requirements as sections. One folder per epic, with a folder per story holding its contract, review and verification. Numbered decision records. Plain Markdown that reads in any editor |
| **The delivery profile** | `.adlc/profile.json`: what the project is. Its phase, how much is handed to agents, its risk, each service's gate commands, what an agent may read and write, who decides at each gate |
| **Four workflows** | Delivery, discovery, manual and research, as data. A run follows one step by step, is saved after each step and can be resumed |
| **The `adlc` command** | The one reader and writer of `.adlc/`. It builds the index, merges a story's requirement changes, drives a run and makes the checks |
| **Twelve skills** | What a person runs. Sixteen more are loaded only by agents |
| **Eight workers** | Each kept for a stated reason: the builder alone changes app code; the tester, the reviewer and the verifier never do |
| **Five hooks** | The rules a check can hold are held by a check, not by a sentence in a prompt |

## Install

```bash
claude plugin marketplace add https://github.com/kornevdima/adlc
claude plugin install adlc@adlc-marketplace
```

For development, load it from the folder: `claude --plugin-dir /path/to/adlc`. After editing the source of an installed copy: `claude plugin marketplace update adlc-marketplace`, then `/reload-plugins` in the session.

It needs Python 3.9 or later and git. The command uses the standard library only.

## Start

In the project's folder, run the `init` skill. It scaffolds the vault, asks what no file can say, measures the rest, runs every gate command once and gives a readiness verdict.

The table lists the twelve skills.

| You want to | Run |
|---|---|
| Set up a project, or find out why a run will not start | `init` |
| Turn documents and notes into a backlog | `discover` |
| Have stories built, reviewed, verified and committed | `deliver` |
| Build a story yourself, with the wiki's context and record | `assist` |
| Ask what the product does, what was decided, what is open | `ask` |
| Get a document written or translated for a reader | `write` |
| Research a topic and file what was found | `research` |
| End a session cleanly | `close` |
| Get an office document or a diagram from a page | `export` |
| Decide on a tool or a vendor before building on it | `govern` |
| Check the wiki's health | `check` |
| Find out where to start | `help` |

## A vault

```
.adlc/
  profile.json     the delivery profile                       committed
  workflows/       this project's edits to a workflow         committed
  local/           runs, readiness verdicts, facts, the index, the workspace    one operator's, not in git
.raw/              source documents, never changed
wiki/
  product/         the PRD and the domains
  capabilities/    one page per capability, with its requirements
  changes/         one folder per epic; archive/ for closed ones
  decisions/       numbered decision records
  guides/          user documentation and runbooks
  sources/         one page per ingested source
  meta/            the log, the upstream ledger
services/          the services' repositories, each with its own code wiki
```

A register is not a page. `adlc index register requirements` prints one, `adlc index board` prints the board, `adlc index resolve FR-101` says where an id lives, and `adlc index glossary` prints what the project's ids and terms mean. A reader that knows the index shows the same; what a reader can rely on is in [`references/reader-contract.md`](references/reader-contract.md).

## What the checks hold

- **A project is qualified before work starts.** `adlc ready --epic <id>` answers yes, yes-if or no, and names each gap. A run does not start on no.
- **A gate command counts once it was run.** `adlc profile verify-gates` stamps the ones that exit 0; nothing else can.
- **A step is done when its files exist.** `adlc run record` refuses it until then, and the engine runs a script step or a check gate itself.
- **Only the builder changes app code.** A hook refuses the edit from any other worker, and a footprint check after the tester is the second line.
- **A worker's report is complete before the dispatcher sees it.** A hook refuses it while a line is missing, a record does not exist or a gate has no exit code.
- **A requirement changes through a story.** A story's change is checked against the text it was written from, and a merge stops when that text has moved.
- **No env file is read, and nothing but the command writes under `.adlc/`.**

What stays in a prompt is judgment: how a contract row is worded, how a question is put to a person, when a cause is still a hypothesis.

## Optional tools

- **A code graph:** `bash bin/setup-graphify.sh /path/to/your-app` (Python 3.10 to 3.13). Record it in the profile (`adlc profile set toolset.graph true`); the `code-graph` skill builds and reads the graph when asked.
- **Service worktrees:** `sh bin/add-service-worktree.sh /path/to/vault <service>`: a service's code on its own branch of the vault's repository.
- **A second person in the vault:** `sh bin/setup-team.sh /path/to/vault`: a secret scan before each commit and the rules for a shared vault.
- **An engineering mode with extra gates:** `sh bin/setup-ub-mode.sh /path/to/vault`. It installs the tools; you set their commands as gates in the profile, as the script's last lines say.
- **A reader:** any Markdown editor. For Obsidian, the `reader-obsidian` skill.

## Reporting back to the plugin

A vault records what the plugin itself got wrong in `wiki/meta/adlc-upstream.md`, in the form [`references/adlc-upstream.md`](references/adlc-upstream.md) gives. A release that fixes a report adds a row to [`references/upstream-shipped.md`](references/upstream-shipped.md), which a vault reads to close its entries.

## Develop

```bash
python3 -m unittest discover -s adlc/tests -t . < /dev/null   # the command, the hooks, the prompts; no model call
python3 adlc/checks/budgets.py                                # prompt sizes and the menu
claude plugin eval . --scaffold --allow-tools Write Edit Bash --ablation none --no-publish --tag fast -j 4
```

The eval cases and how to write a grader are in [`evals/README.md`](evals/README.md). How the plugin is built is in `wiki/architecture/`; this repository's own wiki is still in the version 1 layout.

## What is not there yet

- No session has run a full delivery of a real story with this version. In an eval a session took a delivery run as far as the operator's contract gate; no worker has been dispatched in a run. The unit tests and ten eval cases are what stands behind it.
- The method documents under `references/ba/` and several others were written for version 1 and still name its folders and skills.
- Other hosts: the manifests and hook files for two other hosts are from version 1. Version 3 targets Claude Code.
- A reader for the new layout is specified, not built.

## License

MIT. See [LICENSE](LICENSE) and [ATTRIBUTION.md](ATTRIBUTION.md). Built on [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
