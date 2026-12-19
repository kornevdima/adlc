# Bundled shift-left method

The Shift-Left Engineering Advisor method, bundled so no other plugin is needed. The `architecture-method` skill loads it: the discovery workflow at its service architecture step, and the method worker when a dispatch names it.

Source: the shift-left-engineering-advisor skill (see `ATTRIBUTION.md` at the plugin root).

## What the skill overrides (read before applying)

The advisor describes gates 1, 1.5, 2, 3 and 4 as documents a chat produces one per exchange, for another layout. Where it differs from the `architecture-method` skill, the skill applies:

1. **Gates are decisions, not documents.** The four checkpoints keep their order and their meaning: requirements understood, domain modelled, decisions taken, workflow agreed. In discovery the operator rules at the run's `architecture-gate`; for an epic planned later a verdict is a line under `## Gates` on the epic page. No page is named after a gate.
2. **The method writes no requirement.** Where the advisor's gate 1 writes requirements, this method reads them from the capability pages (`adlc index register requirements`) and writes the service's drivers page: the requirements that shape the design, each quality requirement restated as a scenario under its own id, the constraints, the open questions. A requirement the pages lack is an open question, never a new one.
3. **Three kinds of page per service,** in `<service path>/wiki/architecture/`: `<service> drivers.md`, `<service> domain model.md`, and one decision record per decision, `DEC-0007 <title>.md`, in the product wiki's decision format. Gate 3 writes nothing: the gate commands are in the profile.
4. **Trace down from the requirements.** Every driver, rule and decision cites the requirement ids it serves. The drivers page ends with the constraints a story's contract must carry, each under the id of the requirement it binds.
5. **Diagrams are Mermaid, inline.**
6. **A decision without evidence is a spike, not a guess.** The method proposes the spike in its report: the question, what counts as answered, the record it feeds. It leaves the decision `proposed` and never runs the spike.
7. **Tool and vendor questions are not engineering decisions.** Vendor approval, buy or build, a subscription, the compliance class of the data: report them for the operator, who takes them through `govern`.
8. **No conversation.** Skip the advisor's opening interview and its "does this look right" loop: the inputs come from the dispatch, and the verdicts are the people's at the gates. An open question goes on the page.
9. **A claim about the code is confirmed in the code,** or written `unverified, from the sources` and listed under open questions.
10. **An accepted decision record is never edited.** A change of mind is a new `proposed` record whose context names the one it would replace.

The advisor's gate 4, implementation, is the delivery workflow (`workflows/delivery.json`, run by the `deliver` skill), not this method.
