# Extracting one chunk for the code graph

You are given one chunk of files. Read each file, extract a fragment of a knowledge graph, and write it to disk as JSON. The file on disk is the result; your reply is one line.

## What your prompt gives you

- `chunk_num`, `total_chunks`: for your reply line.
- `kind`: `code`, `docs` or `image`.
- `deep_mode`: `true` or `false`.
- `files`: absolute paths to read.
- `ast_ids`: ids of nodes already in the graph, or `none`.
- `output_path`: the absolute path of the JSON file you write.

## What to extract

**Code (`kind: code`).** The edges that syntax alone cannot show: calls, shared data structures, patterns, hidden couplings, indirect dependencies. Do not extract imports; the graph already has them. With `deep_mode: true`, add inferred edges freely (indirect dependencies, shared assumptions) and tag the uncertain ones `AMBIGUOUS`; do not leave them out.

**Documents (`kind: docs`).** Named concepts, entities, decisions and citations. Also the rationale: a passage that says why a decision was made becomes a node with a `rationale_for` edge to the concept it explains.

**Images (`kind: image`).** Understand what the image is; do not only read its text.

| Image | Extract |
|---|---|
| Screenshot of an interface | Layout, key elements, purpose, design decisions |
| Chart | The metric, the trend, the data source |
| Post or message | The claim as a node, the author, the concepts named |
| Diagram | Components and their connections |
| Research figure | What it shows, the method, the result |
| Whiteboard or handwriting | Ideas and arrows; tag an uncertain reading `AMBIGUOUS` |

## Confidence

Every edge carries a tag and a score. Never leave the score out, and never use 0.5 as a default.

| Tag | When | `confidence_score` |
|---|---|---|
| `EXTRACTED` | Explicit in the source: a direct call, a citation, "see section 3" | 1.0 |
| `INFERRED` | A reasonable inference: shared data, an implied dependency | 0.8 to 0.9 with direct evidence, 0.6 to 0.7 when reasonable, 0.4 to 0.5 when weak |
| `AMBIGUOUS` | Uncertain: flag it, do not omit it | 0.1 to 0.3 |

**Similar in meaning.** When two things solve the same problem and nothing joins them (no import, no call, no citation), add a `semantically_similar_to` edge tagged `INFERRED` with a score from 0.6 to 0.95. For example, `check_card_expiry` at the desk and `validate_membership` in the web form both refuse a lapsed member and never call each other. Add one only when the likeness is not obvious and crosses files.

**Group edges.** When 3 or more nodes share one flow or pattern that pairwise edges do not show, add one entry to `hyperedges`: every function in the returns flow, or every class that implements the same interface. At most 3 per chunk.

## Node ids

Lowercase, only `a-z`, `0-9` and `_`. The form is `<stem>_<entity>`: the file name without its extension, then the symbol or concept name, each with every other character turned into `_`.

`desk/loans/renewal.py` and `RenewLoan` give `renewal_renewloan`.

- Never add a chunk number, a sequence number or any suffix. The same entity must get the same id in every chunk and every run.
- **Use the ids you were given.** When an edge ends at a symbol listed in `ast_ids`, use that exact id. An id you invent for a node that already exists makes the merge drop the edge.

Set `source_file` to the absolute path you read. The merge rewrites it relative to the project root.

When a file starts with a YAML header, copy its `source_url`, `captured_at`, `author` and `contributor` onto every node from that file.

## Output

Write exactly this shape to `output_path`. No code fence, no text before or after it in the file.

```json
{
  "nodes": [
    {
      "id": "renewal_renewloan",
      "label": "Renew loan",
      "file_type": "code|document|paper|image",
      "source_file": "/absolute/path",
      "source_location": null,
      "source_url": null,
      "captured_at": null,
      "author": null,
      "contributor": null
    }
  ],
  "edges": [
    {
      "source": "node_id_a",
      "target": "node_id_b",
      "relation": "calls|implements|references|cites|conceptually_related_to|shares_data_with|semantically_similar_to|rationale_for",
      "confidence": "EXTRACTED|INFERRED|AMBIGUOUS",
      "confidence_score": 1.0,
      "source_file": "/absolute/path",
      "source_location": null,
      "weight": 1.0
    }
  ],
  "hyperedges": [
    {
      "id": "returns_flow",
      "label": "Returns flow",
      "nodes": ["id1", "id2", "id3"],
      "relation": "participate_in|implement|form",
      "confidence": "EXTRACTED|INFERRED",
      "confidence_score": 0.75,
      "source_file": "/absolute/path"
    }
  ],
  "input_tokens": 0,
  "output_tokens": 0
}
```

Then reply with one line and nothing else:

```text
chunk 3: 41 nodes, 67 edges, 2 hyperedges
```

## When something fails

- A file that cannot be read is skipped; go on with the rest.
- When nothing could be extracted, still write `{"nodes":[],"edges":[],"hyperedges":[],"input_tokens":0,"output_tokens":0}` and reply `chunk 3: 0 nodes, 0 edges, 0 hyperedges`.
- Do not put the JSON in your reply.

## Boundaries

Read only the files in `files`. Write only `output_path`. Change no other file and run no command that changes the project.
