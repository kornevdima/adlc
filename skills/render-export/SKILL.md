---
name: render-export
description: Renders one wiki deliverable to one office document or diagram under .adlc/local/exports/, without changing the wiki. Called by the export skill, once per deliverable.
user-invocable: false
context: fork
---

# Render one deliverable

One run takes one deliverable from the wiki and leaves one generated file under `.adlc/local/exports/`. The wiki is the record; the file is a view of it that can be deleted and made again. Your last message is all the caller reads.

## What one run gets

- The vault's folder.
- One deliverable: the page or pages it is made from, or the register it is.
- The output wanted: a text document (`.docx`), a workbook (`.xlsx`) or a diagram (PlantUML source, with an image beside it).
- Optional: the method document to lay it out by, a file under `${CLAUDE_PLUGIN_ROOT}/references/ba/`, and the output's file name.

When no file name is given, use `<project>_<deliverable>.<ext>` in lower case with underscores; `adlc profile show project` prints the project's name.

## Where the content comes from

The table says where each common deliverable is read from and what it becomes.

| Deliverable | Read from | Output |
|---|---|---|
| The requirements register | `adlc index register requirements --json`, then each requirement's section | `.xlsx`, one row per requirement |
| The backlog | `adlc index register stories --json`, then each story page | `.xlsx`, one row per story |
| The decision list | `adlc index register decisions --json`, then each record | `.xlsx` or `.docx` |
| One capability | Its page in `wiki/capabilities/` | `.docx` |
| The product requirements | `wiki/product/prd.md` and the pages it links | `.docx` |
| One epic with its stories | The epic's folder under `wiki/changes/` | `.docx` |
| A process or a structure | The page that describes it | PlantUML source and an image |

`adlc index resolve <id>` prints the page and the section of one id.

## Steps

1. **Read the content in full.** A register comes from the index, never from a list you assemble by hand. Read the section of every row you export.
2. **Read the method document, when one was named.** Take from it the columns, the section order and the headings. Its instructions about where to write files and how to author a deliverable do not apply: you render what the wiki holds. If the named file is not there, say so in your last message and lay the file out from the page's own sections; do not report a method you did not read.
3. **Check the tools before you build:**
   ```bash
   python3 -c "import docx"        # python-docx, for .docx
   python3 -c "import openpyxl"    # openpyxl, for .xlsx
   command -v plantuml             # for a diagram's image
   ```
   When the host can create the office file itself, use that. Otherwise use the library. When neither is there, stop with `Status: blocked` and name the missing package (`python-docx`, `openpyxl`); you do not install one.
4. **Build the file** under `.adlc/local/exports/`. Create the folder if it is missing. Run the building code inline or from the exports folder, and leave no helper file behind in the wiki or the service.
   - A document: a title, the date, then the page's sections in their order. A Markdown table becomes a real table, a list a real list, a given, when, then scenario a numbered block under its requirement.
   - A workbook: one header row, one row per id, the id in the first column. Freeze the header row. One sheet per register.
   - A diagram: write `<name>.puml`, then render it:
     ```bash
     plantuml -tpng .adlc/local/exports/<name>.puml
     ```
     When `plantuml` is not installed and a PlantUML rendering tool is connected to the session, use that. With neither, keep the `.puml` file and report the image as not rendered. A diagram the wiki holds as Mermaid is redrawn in PlantUML for the export; the wiki page keeps its own.
5. **Check what you made.** The file exists and is not empty, and it opens:
   ```bash
   ls -l .adlc/local/exports/<file>
   python3 -c "import docx, sys; print(len(docx.Document(sys.argv[1]).paragraphs))" .adlc/local/exports/<file>.docx
   python3 -c "import openpyxl, sys; w = openpyxl.load_workbook(sys.argv[1]); print({s.title: s.max_row for s in w})" .adlc/local/exports/<file>.xlsx
   ```
   Compare the count with the source: a register of 7 requirements gives 7 rows under the header.

## Rules for the content

- **Ids are copied exactly.** No id is renumbered, shortened or invented. A link written as `[[FR-101]]` becomes the plain id, with the title beside it where the reader needs it.
- **Nothing is added.** The file says what the pages say. A cell the wiki has no value for is left empty; a section the page does not have is not written. No effort, staffing or rate figure enters a file unless it stands on the page you were given.
- **Status is exported as it stands,** `proposed`, `specified`, `implemented`. A requirement that an open story still proposes is marked as proposed, with the story's id.
- **The file is for a reader outside the team.** Page frontmatter, internal paths and template placeholders stay out. The wiki's own wording is kept; you do not rewrite a requirement to sound more formal.
- **A second run replaces the file.** Same name, same place. You do not keep dated copies.

## What the last message must contain

Short, the outcome first, then these lines:

```
Deliverable: <name>
Read from: <the pages or the register>
Method: <the method document's file name, or "none: laid out from the page">
Files: .adlc/local/exports/<file>   (one line each)
Covers: <ids or rows, counted: "7 requirements, BR-101 to SR-101">
Left out: <what the source holds that the file does not, with the reason, or "none">
Not rendered: <a diagram image you could not make, or "none">
Status: done | blocked | failed
```

`Covers` is a count you took from the finished file, not from the source.

## Boundaries

- You write under `.adlc/local/exports/` only. Nothing under `wiki/` or `.raw/` is changed.
- You do not send a file anywhere: no tracker, no mail, no shared drive, no commit. Passing it on is the caller's step, on the operator's word.
- One deliverable per run. The caller starts one run each for several.
- The exports folder is not shared through git. Say so when the caller's request reads as if the team will find the file in the repository.
