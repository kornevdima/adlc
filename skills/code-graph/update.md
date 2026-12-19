# Updating the code graph

Read by the dispatcher in update mode. It brings an existing graph up to date after code or documents changed. `TARGET`, `PYTHON` and `S` are set as in [SKILL.md](SKILL.md); resolve `PYTHON` from this project's own pin.

Needs `graphify-out/graph.json`. Without it, run a build.

## Steps

1. **Detect what changed.**

   ```bash
   "$PYTHON" "$S/detect.py" "$TARGET"
   ```

   `--include-images` counts changed images too. Exit 2 means there is no graph. The script compares the files with the manifest of the last run, prints the counts and writes `graphify-out/.update_changes.json`. Then one of three things holds:

   - "Nothing changed since last run": stop and say so.
   - Only code changed: no chunks are planned. Go to step 3.
   - Documents or images changed: `graphify-out/.path_b_chunks.json` holds one chunk per 22 changed documents and one per image. Go to step 2.

2. **Extract the changed documents.** Dispatch one general subagent per chunk, in one message, with the prompt shown in build step 2 of SKILL.md (`deep_mode: false`, `ast_ids: none`). A chunk is done when its `.graphify_chunk_NN.json` exists; dispatch a missing one again on its own.

3. **Merge.**

   ```bash
   "$PYTHON" "$S/update.py" "$TARGET"
   ```

   Exit 2: step 1 was not run. Exit 3: the update was refused and nothing was written (see the guards). Otherwise it writes the graph, the report, `graph.html`, `labels.json` with the names it kept, and `.unlabeled_communities.json`; it saves a new manifest and removes the scan and chunk files. It prints the interpreter it ran under, and the lines `Labels inherited` and `Labels needed`.

4. **Name the new clusters.** Read `graphify-out/.unlabeled_communities.json`. An empty list means every name was kept: go to step 5. Each entry looks like this:

   ```json
   {"community_id": 7, "size": 12, "best_match_jaccard": 0.42,
    "best_match_old_label": "Loan checkout flow",
    "sample_members": ["renew_loan", "LoanPolicy", "due_date_for"]}
   ```

   Write a name of 2 to 5 words from the sample members. When the best match is between 0.4 and 0.6, decide whether this is the old cluster grown or shrunk (keep the old name) or a new theme. Add the names to `graphify-out/labels.json` under the cluster id as a string key, keeping the entries already there.

5. **Regenerate.**

   ```bash
   "$PYTHON" "$S/regenerate.py" "$TARGET" "$TARGET/graphify-out/labels.json"
   ```

## The guards

These are what the scripts do to keep an update from damaging the graph. Report their lines as printed; do not work around them.

**In the scan (`detect.py`)**

- A changed file is left out when it sits under a folder that never holds the project's own source: `wiki`, `graphify-out`, `node_modules`, `.next`, `.git`, `.idea`, `build`, `out`, `dist`, `coverage`, `.vercel`, `Pods`, `DerivedData`, `.gradle`, `.venv`, `__pycache__`, `test-results`, `playwright-report`.
- A changed file is left out when git ignores it (`.gitignore`, `.git/info/exclude`, the global excludes file). A tracked file is always kept.
- The `Left out:` line counts both.
- Above 500 changed files the script prints the folders they come from. Read that list before step 2. A vendored or generated folder at the top is neither ignored nor on the list: add it to `.gitignore` and run `detect.py` again. Do not dispatch chunks for it.

**In the merge (`update.py`)**

- **Path anchoring.** Every changed path is made absolute under the project root before extraction, the same shape the build uses, so a file keeps the node ids it had.
- **Meta-document filter.** Nodes, edges and group edges whose source is `AGENTS.md`, `CLAUDE.md`, or anything under `wiki/`, `.raw/` or `graphify-out/` are dropped from the chunks and from the prune set. They describe the vault, not the code, and they disturb the clusters.
- **Pruning.** Nodes from changed code files, deleted files and changed documents are removed before the new extraction is merged in, so a concept taken out of a document leaves the graph.
- **Edge restoration.** Before pruning, the script records every edge that joins a pruned node to a node in an unchanged file. After the merge it puts back each one whose two ends still exist. Without this, the callers of a changed function would lose their edges, because their files are not read again.
- **Group edges.** The existing group edges are kept and joined with the new ones; a new one replaces an old one with the same id; one whose members no longer all exist is dropped.
- **Unknown endpoints.** An edge whose end is not a node is dropped.
- **Shrink check.** Before anything is written, the merged graph is compared with the one on disk. The update stops with exit 3 when any of these holds:
  - more than 2, and more than a tenth, of the changed files that had nodes give none now;
  - more than a tenth of the nodes are gone beyond what deleted files explain;
  - no file was deleted and fewer than seven tenths of the edges remain.
- **Relative paths.** Every node's source path is rewritten relative to the project root.
- **Name keeping.** A new cluster of 3 or more members takes the name of the old named cluster it overlaps most, when the overlap (shared members over all members of both) is 0.6 or more. The rest go to `.unlabeled_communities.json`.

## When the update is refused

Exit 3 leaves `graph.json`, `labels.json` and the scan files as they were. The script prints the reasons and the interpreter.

1. Check the interpreter first. If it is not this project's own pin, or its graph tool cannot parse the project's languages, run `bash "${CLAUDE_PLUGIN_ROOT}/bin/setup-graphify.sh" "$TARGET"` and run step 3 again.
2. If the interpreter is right, run a full build.
3. Run `"$PYTHON" "$S/update.py" "$TARGET" --allow-shrink` only when the operator confirms that the loss is real, for example a large removal.

## Limits of an update

- The whole graph is clustered again on every run, so cluster ids can shift. Names follow the members, not the ids.
- A cluster that split in two, or two that joined, is matched to its nearest old cluster only. Read `GRAPH_REPORT.md` after a large change.
- A restored edge from a changed file stays even when the edit removed the call behind it. A full build clears it.
- Changed code is read for syntax only. Inferred edges around it are refreshed by a full build.
