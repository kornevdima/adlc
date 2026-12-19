---
name: ask
description: Answer a question from the project's wiki and code, with where each fact comes from. Use for any question about what the product does, what was decided and why, what is planned, built or open, or where something lives.
---

# Ask: an answer with its sources

## Steps

1. Load `locate` and find what the wiki holds: by id, by register, then by search.
2. Read the pages, not their titles. For "what does it do now", the capability page is the answer. For "why", the decision record and the story that changed it. For "what is planned or in flight", `adlc index board` and the epic page.
3. When the question is about the code, read the code. The wiki says what was intended and recorded; the code says what runs. Where they differ, say both.
4. Answer.

## The answer

- The answer first, in one or two sentences.
- Then the facts behind it, each with its source: a link by id (`[[FR-101]]`), a page, or a file and line.
- What the wiki does not say is stated as "not in the wiki". Do not fill a gap with a likely value.
- A status comes from a command run now (`adlc run status`, `adlc index board`), never from memory or from an older summary.

## Rules

- Reading only. This skill changes no page.
- A closed epic's folder is history. It explains a change; it does not say what is true today.
- A fact you learned that will matter again is offered to the operator as a stored fact, with its citation: see `close`.
