---
name: close
description: Close a session: reconcile what was done with the wiki, store what was learned as facts with citations, empty the workspace and leave nothing running. Use at the end of a session, before a break, or when asked to wrap up or save.
---

# Close: end a session cleanly

## Steps

1. **Where every run stands.** `adlc run list`, then `adlc run status` for each open one. A run that will not continue is aborted by the operator's word: `adlc run abort --by "<their name>" --why "<reason>"`.
2. **Nothing left running.** List what this session and its workers started and stop it, by process id or by the compose project you started. Never stop what you did not start.
3. **The wiki says what is true.** For each story touched: its page's status and open points match the run. `adlc index build` reports what does not parse; `adlc lint` reports writing, history and broken links by id; `adlc delta check --all` reports a story whose changes no longer fit. Fix what is yours; list the rest.
4. **What was learned.** A fact the next session would otherwise learn by failing is stored, with where it comes from: `adlc facts add --subject <subject> --fact "<the fact>" --reason "<why it matters>" --cite file:<path>:<from>-<to>` (or `page:<page>#<section>`, or `session:<reference>` for the operator's own words). Then `adlc facts check`: confirm a fact that held in use (`adlc facts confirm <id>`), expire one that did not (`adlc facts expire <id>`). Only the dispatcher stores facts.
5. **What should bind the team.** A fact that is really a rule is offered to the operator as a line for `AGENTS.md` or for a page. They decide; left alone it stays local and expires.
6. **The operator's corrections.** Each thing they corrected this session is one line at the end of `.adlc/local/reflection/corrections.md`: the date, what happened, their words as typed, and a session reference. The file stays on this machine, and no committed page quotes it. When the same correction is in the file twice, offer it to the operator as a line for `AGENTS.md` (step 5).
7. **The workspace.** `adlc work size`; empty what is finished: `adlc work clean <story>`.
8. **The log.** One entry at the top of `wiki/meta/log.md`: the date, what was done, what was checked, what is not done.
9. **Reports for the plugin.** A defect of the plugin itself goes in `wiki/meta/adlc-upstream.md`, in the form `${CLAUDE_PLUGIN_ROOT}/references/adlc-upstream.md` gives. Compare the entries that are not yet shipped or declined with `${CLAUDE_PLUGIN_ROOT}/references/upstream-shipped.md` and mark the ones a release closed. An entry the operator ratified is exported and checked as that reference says; it leaves the vault only on their word.
10. **Usage,** when the operator wants it: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/close/scripts/usage_report.py" .`

## Report

What was done, in plain words with each id after its words; what was checked and how; what is not done and who has it; what is still running, or none.
