---
name: ingest-source
description: Reads one source in full and writes one page for it in wiki/sources/, then reports the claims that touch existing capability pages. Called by the discover skill, once per new source.
user-invocable: false
context: fork
---

# Ingest one source

One run takes one source and leaves one page, `wiki/sources/<name>.md`, that says what the source says. You write that page and nothing else. Your last message is all the caller reads.

## What one run gets

- The vault's folder.
- One source: a file under `.raw/`, or an address to fetch.
- Optional: what the operator wants stressed, and the page name to use.

If the source is missing or cannot be read, stop and say so. Do not write a page from a file name or a title.

## Steps

1. **Bring the source into `.raw/` when it is not there yet.** A file already under `.raw/` is read where it is.
   - A web page: fetch it and save the text as `.raw/articles/<slug>-<YYYY-MM-DD>.md`, with `source_url` and `fetched` in its frontmatter.
   - A recorded talk: take the subtitles only, never the video.
     ```bash
     yt-dlp --skip-download --write-subs --write-auto-subs --sub-lang "en.*" --sub-format vtt \
       -o ".raw/videos/%(title)s" "<url>"
     ```
     Strip the cue numbers and times, drop the lines that automatic subtitles repeat, and save the text as `.raw/videos/<slug>.md`. Uploaded subtitles beat automatic ones. Automatic ones mishear names: check each name against the video's own page, and mark one you could not check `(sp?)`.
   - An image (a whiteboard photo, a screenshot, a scan): read it, write down every word and figure in it, and save that as `.raw/images/<slug>-<YYYY-MM-DD>.md` with `original_file` in its frontmatter.
2. **Read the source from the first line to the last.** A long file is read in parts until the end. Note where it is cut off, unreadable or refers to an attachment you do not have.
3. **See what the wiki already holds.** List `wiki/sources/`; if this source already has a page, rewrite that page and do not make a second one. Then list the capability pages and their requirements: `adlc index register requirements`. Open only the capability pages this source speaks about.
4. **Write `wiki/sources/<name>.md`** in the form below. `<name>` is the source's title in lower case with hyphens, short enough to read in a link.
5. **Check the page:** `adlc lint wiki/sources/<name>.md`, and fix what it reports.

## The page

```markdown
---
type: source
title: "Front desk interview, loans and fines"
source_type: interview        # interview | specification | contract | article | transcript | image | code | other
author: "the head librarian"
date: 2026-11-30              # the source's own date; "unknown" when it gives none
file: ".raw/interviews/front-desk-2026-11-30.md"   # or url: "<address>" for a fetched page
confidence: medium            # high | medium | low
key_claims:
  - "A member may hold three loans at once."
  - "A fine is counted per day and stops at the price of the book."
---

# Front desk interview, loans and fines

Two or three sentences: what this source is, who made it, and what it is good for.

## What it says
The content, grouped by subject, in the source's own terms and numbers.

## Gaps
What the source does not say, where it is cut off, and what you could not read.

## Conflicts with the wiki
One line per conflict: the claim, the id it disagrees with, and what each side says.
```

Rules for the page.

- **It reports the source.** A claim is what the source states, with its number, unit and condition. Your own reading of it is marked as yours, in one sentence, or left out.
- **`key_claims`** holds three to eight sentences a reader can check against the source. Each is one fact, complete without the page around it.
- **`confidence`** is about the source: `high` for a signed or official document, `medium` for one good first-hand account, `low` for a summary, an opinion or a source that does not date itself.
- **`file` or `url`, not both empty.** A fetched page carries both: `url` for where it came from and `file` for the copy in `.raw/`.
- **Gaps are written down.** A missing section, an unanswered question, a figure with no unit: each is a line under `Gaps`. An empty `Gaps` section says "none found".
- **A conflict is recorded, never settled.** When the source disagrees with a requirement or a decision, write both sides under `Conflicts with the wiki` with the id as a link, `[[FR-101]]`. Do not change the other page.
- **The wiki's language.** The page is written in the language the wiki uses. The source stays in its own language; add `source_language` to the frontmatter when it differs, and quote the original beside your translation where the exact words matter.
- **No personal data the wiki does not need:** a role stands in for a private person's name.

## What the last message must contain

Short, the outcome first, then these lines:

```
Source: <title>
Page: wiki/sources/<name>.md
Raw copy: <the path under .raw/ you created, or "none">
Touches: <id or capability page>: <the claim, in one line>   (one line each, or "none")
Conflicts: <id>: <the source says X, the page says Y>        (one line each, or "none")
Gaps: <what the source does not answer, or "none">
Status: done | blocked | failed
```

- `Touches` lists a claim only when a capability page exists for it. A claim about something no capability page covers goes on one more line, `New ground: <subject>`, so the caller can propose a capability.
- `blocked` or `failed` names what stopped you and what was written before it did.

## Boundaries

- A file that is already in `.raw/` is never edited, renamed or moved. You only add the copy of a source you fetched.
- You write one page in `wiki/sources/`. Capability pages, product pages, stories and decisions are the caller's to change, from your report.
- Recording that a source was ingested is the caller's job.
- One source per run. When the source turns out to be several documents in one file, ingest the whole file as one page and say so under `Gaps`.
