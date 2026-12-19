---
name: writing-method
description: How to write prose a person reads: the writing rules, the catalogue of machine-written patterns, and the check that finds them. Loaded by anything that writes a document, a report or a page for a reader; not something a person runs.
user-invocable: false
---

# Writing method

Write for the reader named in the task. If none is named, write for someone who knows the domain and was not in the room.

## Before you write

1. Read `${CLAUDE_PLUGIN_ROOT}/references/writing-style.md`. It is the rule set: audience, sentences, identifiers, structure, facts, questions, change reports.
2. Know the reader and what they will do with the page. A question pack is answered, a help page is followed, a report is acted on.
3. Collect the facts first, each with its source. What has no source is marked as an assumption or left out.

## The rules that are broken most

- **Lead with the answer.** The first sentence says what the reader came for.
- **An id follows its words, in brackets.** "The loan limit story (US-901)", never the id alone and never a string of codes the reader has to translate. Explain a code where it first appears.
- **A lead-in sentence before every table and list** says what it lists.
- **Totals are numbers.** "3 of 12", not "several".
- **One line for what is assumed or was not verified.**
- **No recap of the request and no closing summary.**
- **A question to a person opens with the outcome the decision changes,** asks one thing, and gives each option's premise its source.
- **Plain characters:** a hyphen or a comma where a dash would go, straight quotes, no emoji.

## Translating

Keep the structure, the ids and the code as they are. Use the project's terms for the target language when it has them (`adlc index glossary <term>`), and keep one term for one thing. Do not translate a product's own names, a command or a file name.

## The pass for machine-written patterns

`adlc lint --only writing <file or folder>` finds the patterns a regular expression can see; `--strict` adds the ones marked for review. The catalogue behind it is `${CLAUDE_PLUGIN_ROOT}/references/ai-tells.md`, which also lists the patterns no script can see: a paragraph that says nothing, three items where there are two, a sentence that sells.

Fix a finding by saying the plain thing, not by swapping one stock word for another. When one sentence is corrected, look for the same pattern in the rest of the document: a correction is a pattern, not a line.

## Before you finish

Read the page once as the reader. Can they act on it without opening the board, a ticket or the code? Then run the check again; it must be clean.
