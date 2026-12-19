---
name: code-graph
description: Builds, updates and reads a project's code graph with the graphify tool, so a question about what calls, touches or connects to a piece of code is answered from the graph before the source is searched. Loaded only when the project's toolset names the graph tool.
user-invocable: false
---

# Code graph

The graph holds the structure of a codebase: symbols, documents, the edges between them and the clusters they form. It lives in `graphify-out/` at the project root. Reading it costs no model tokens; building it does.

The graph finds, the code asserts. Confirm in the source what the graph tells you. When they disagree, trust the code and report the graph as stale.

## Which mode

| You need | Mode | Who runs it |
|---|---|---|
| A graph where `graphify-out/graph.json` does not exist, or a full rebuild | Build | The dispatcher |
| The graph brought up to date after code or docs changed | Update | The dispatcher |
| What surrounds a symbol or an area ("what touches loans?") | Query | Anyone |
| How one named thing reaches another | Path | Anyone |
| What one named thing is and every edge it has | Explain | Anyone |

Build and update dispatch subagents and write files, so a worker does not run them: it reports that the graph is missing or stale. The three read modes are open to every worker.

Not for a folder with no code. Not for a project whose toolset does not name the graph tool: a `graphify-out/` found there is a leftover, and the operator decides whether to name the tool again or remove the folder.

## Interpreter

Every mode starts here. `TARGET` is the project root, as an absolute path.

```bash
PIN="$TARGET/graphify-out/.graphify_python"; PYTHON=""
[ -f "$PIN" ] && P=$(cat "$PIN") && [ -x "$P" ] && "$P" -c "import graphify" 2>/dev/null && PYTHON="$P"
```

- **Build and update:** when `PYTHON` is empty, run `bash "${CLAUDE_PLUGIN_ROOT}/bin/setup-graphify.sh" "$TARGET"`, then read the pin again. The installer finds a Python from 3.10 to 3.13, installs the `graphifyy` package and writes the pin. When it exits non-zero, show its message to the operator and stop.
- **Read modes:** when `PYTHON` is empty, try `python3 -c "import graphify"` and use `python3` if it works. Otherwise report that the graph tool is not installed. Do not install from a read.
- **One pin per project.** Resolve `PYTHON` again for each project. An interpreter pinned for another codebase may not parse this one's languages, and an update run under it prunes the changed files and puts little back.

`S` below stands for `"${CLAUDE_PLUGIN_ROOT}/skills/code-graph/scripts"`.

## Build

1. **Plan the chunks.**

   ```bash
   "$PYTHON" "$S/chunks.py" "$TARGET" --mode B
   ```

   `--mode A` reads syntax only: no subagents, no cost, a thinner graph. `--mode B` (the default) adds meaning: one subagent per chunk of 22 files. `--include-images` adds one chunk per image; use it only when the operator asks. The script prints the file counts and the plan, and writes `graphify-out/.path_b_chunks.json`. Show the counts. Above 500 files, ask the operator before you dispatch. Files under `wiki`, `graphify-out`, `node_modules`, `.next`, `.git`, `.idea`, `build`, `out`, `dist`, `coverage` and `.vercel` are left out.

2. **Extract (mode B only).** Read `.path_b_chunks.json`: `{"total": N, "chunks": [{chunk_num, kind, files, deep_mode, ast_ids}]}`. Dispatch one general subagent per chunk, all in one message so they run together. Each prompt is:

   ```text
   Read <absolute path of this skill>/extract.md and follow it.
   chunk_num: 3
   total_chunks: 9
   kind: code
   deep_mode: true
   output_path: <TARGET>/graphify-out/.graphify_chunk_03.json
   files:
   <one absolute path per line>
   ast_ids:
   <one id per line, or none>
   ```

   A chunk is done when its file exists on disk, whatever the reply says. Dispatch a missing chunk again on its own; the extraction is safe to repeat.

3. **Merge and cluster.**

   ```bash
   "$PYTHON" "$S/merge.py" "$TARGET"
   ```

   It joins the syntax extraction with the chunk files, drops every edge whose endpoint is not a known node, clusters, writes `graph.json`, `graph.html` and a first `GRAPH_REPORT.md`, saves the manifest that update compares against, pins the interpreter and removes the chunk files. Exit 1 means the graph came out empty. When the dropped edges are more than a quarter of all edges, the subagents invented ids: say so in your report.

4. **Label the clusters.** Read `graphify-out/.graphify_analysis.json`. Its `communities` field maps a cluster id to a plain list of node ids. For each cluster with 3 or more members, look the labels up in `.graphify_extract.json` and write a name of 2 to 5 words for the main idea, for example "Loan checkout flow" or "Overdue fee rules". Write them to `graphify-out/labels.json`:

   ```json
   {"0": "Loan checkout flow", "1": "Overdue fee rules"}
   ```

5. **Regenerate.**

   ```bash
   "$PYTHON" "$S/regenerate.py" "$TARGET" "$TARGET/graphify-out/labels.json"
   ```

   It rewrites the report, `graph.json` and `graph.html` with the real names, removes the old cluster pages and writes one `wiki/code/_COMMUNITY_NN_<slug>.md` per cluster of 3 or more members (`--min-members N` changes that), plus `wiki/code/graph.canvas`.

## Update

Read [update.md](update.md) and follow it. In short: `detect.py` finds what changed, subagents extract only the changed documents, `update.py` merges and keeps the cluster names, and `regenerate.py` runs as in build step 5. `update.py` refuses, with exit 3 and nothing written, an update that would lose more of the graph than the change explains.

## Read modes

Run from the project root; the tool reads `graphify-out/graph.json` there (`--graph <path>` names another). If the file is missing, say that the graph has not been built. Do not answer from memory in its place.

```bash
cd "$TARGET" && "$PYTHON" -m graphify query "loan renewal" --budget 1500
cd "$TARGET" && "$PYTHON" -m graphify path "renew_loan" "LateFeePolicy"
cd "$TARGET" && "$PYTHON" -m graphify explain "ReturnsDesk"
```

- **Query** starts from the nodes whose labels contain your words, then walks outward, breadth first. `--dfs` walks depth first. `--budget N` caps the output in tokens: 1500 for a normal question, 3000 for a wide one. It matches words against labels, not sentences: ask `loan renewal`, not `what calls the loan renewal?`.
- **Path** prints the shortest chain between two names, one relation and one confidence tag per hop. No path means the graph holds the two as unconnected, and that is an answer. For a chain through more than two points, run it once per pair.
- **Explain** prints one node: id, source file and line, type, cluster id, degree, then every edge in and out. When several nodes match the name, the tool picks the best connected one: say which node it picked.

### What you write from a read

- Lead with the answer: the start nodes a query matched, the hop count of a path, or one line saying what the node is and where.
- Name a cluster by its label from `graphify-out/labels.json`, never by its number.
- Give the source path for every node you cite.
- Say which edges are `INFERRED` or `AMBIGUOUS`: those are a model's reading. `EXTRACTED` edges come straight from the source.
- For an explain, group the edges by relation (calls, references, imports and so on).

## What the graph is made of

| File | What it is | Committed |
|---|---|---|
| `graphify-out/graph.json` | The graph. Source paths are relative to the project root, so it works in every checkout | Yes |
| `graphify-out/labels.json` | Cluster id to name | Yes |
| `graphify-out/GRAPH_REPORT.md` | The best connected nodes, surprising connections, suggested questions | Yes |
| `graphify-out/graph.html` | The graph to open in a browser | Yes |
| `wiki/code/_COMMUNITY_*.md`, `wiki/code/graph.canvas` | One page per cluster, and a canvas | Yes |
| `graphify-out/.graphify_python`, `graphify-out/cost.json` | The pin and the cost record, per machine | No: add both to `.gitignore` |

Other dot files in `graphify-out/` are intermediate; the scripts remove the ones they are done with.

## Boundaries

- Nothing under `graphify-out/` or `wiki/code/` is edited by hand. The scripts own both, and the cluster pages are removed and rewritten on every run.
- `labels.json` and `graph.json` come from the same run. Update carries names forward by member overlap, so a labels file from another state is carried forward too. When a cluster page's title does not fit its members, run a full build.
- Update reads changed code for syntax only. Inferred edges around changed code are refreshed by a full build, which is also what removes an edge that update restored after its call was deleted. Run a full build after a large refactor.
- Never pass `--allow-shrink` without the operator's word that the loss is real.
- The graph is not evidence in a review or a test report. It points at the place; the finding cites the code.

## The report

A build or an update ends with these facts, taken from the scripts' output: nodes and edges before and after, clusters named and names kept, edges dropped at merge, chunks dispatched and chunks missing, the interpreter used. Then the top entries of `GRAPH_REPORT.md`: up to 6 best connected nodes and up to 4 surprising connections. A refused update is reported with the reasons the script printed, word for word.
