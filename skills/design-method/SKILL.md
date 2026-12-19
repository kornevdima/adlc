---
name: design-method
description: The method for a story that changes the interface, in two modes. `brief` writes the design brief before the build; `review` judges the built interface. Loaded by the design-brief step of the delivery workflow and by the design-reviewer worker.
user-invocable: false
---

# Design method

A story that changes what a user sees gets two things from this method: a brief before the build, so the builder does not make design decisions by accident, and a judgment after the code review, so the interface is checked against the design system by someone who did not build it.

The mode is named in the dispatch. With no mode named, ask; do not guess.

| Mode | Who runs it | Leaves |
|---|---|---|
| `brief` | The delivery workflow's `design-brief` step, in a forked context | `design-brief.md` in the story's change folder |
| `review` | The `design-reviewer` worker | A `Design review` section in `review.md` |

## When not to run

Say which case it is in your first line, and stop:

- the story changes nothing a user sees (a migration, an interface between services, a job);
- the project names no design system;
- `brief` only: the operator has already ruled on the look ("make it like the loans page") and the story is that ruling. A review still runs on a ruled look, because contrast, states and tokens are not taste.

## What you need

- The story page and `contract.md`.
- The design system's folder and the design tool the project names, both from the dispatch.
- The service's `AGENTS.md`: its own design rules, the component kit it installs, the files it may not edit, the preview and contrast commands it wires.
- `review` only: the brief when one exists, the changed interface files, and a running address when there is one.

If the design system's folder is missing on this machine, say so and work from the service's own theme and design notes. Never invent a system.

## The design system wins

Read in this order before you form a view:

1. The design system's own `AGENTS.md` or README. It names the order of authority among its parts (a published artefact, a brand book, tokens, component specs). Follow that order. A dated ruling by its owner is law.
2. The tokens and the specs of the components the story touches.
3. The service's design rules.
4. The epic's `Rulings` and any accepted decision record that touches the look: `adlc index register decisions`.

Two consequences:

- A tool's advice that disagrees with a ruling is reported as a disagreement. It is not a finding against the build and it carries no severity.
- A component the system lacks is a gap in the system. Name it and propose the component. It is not a reason to style one locally.

## Tools

Use the design tool the project names, the way its own instructions say, from the service's folder. Use the design system's own contrast and preview scripts when it has them; do not write one. With no tool, work from the design system and the code, and say in your report that no tool ran.

## Mode `brief`

Write a brief the builder can follow without deciding anything about design.

1. **Surface and purpose.** Which page or component changes, who reaches it and in what state, and what kind of surface it is: one that persuades (a landing page), one a person works in (a form, a list, an admin screen), one that is read (help), or one that shows off.
2. **Reuse first.** The components, tokens and patterns the change is composed from, each by its name in the design system. What the nearest existing screen in the service does. What the system lacks, as a named gap.
3. **Every state.** Empty, loading, error, success, not permitted, overflow (a long label, many rows, a narrow window), keyboard focus, and both themes when there are two.
4. **Copy.** Every new string a user reads, each marked `pending the operator's acceptance`.
5. **Accessibility floor.** The contrast pairs to meet (4.5:1 for text; 3:1 for borders, icons and the focus ring), target sizes, labels and roles, reduced motion.
6. **Visual checks.** Three to eight lines the review will judge against. Each names what is looked at and how: a screenshot of a named element at a named width, a contrast reading over named token pairs, the tool's scan clean on named files. Each says when it is done. None prescribes a mechanism a ruling did not fix.
7. **Open questions.** The decisions only a person makes: what to remove, which of two layouts, whether an image is fit to publish. One decision per question, what the user sees under each option first, every premise with its source.

For a small change, three to five lines per section. The full shape is for a new surface.

### The brief page

```markdown
---
type: design-brief
story: US-901
service: desk
status: draft
---

# US-901 design brief

## Surface
## Reuse
## States
## Copy
## Accessibility
## Visual checks
## Open questions
```

Run `adlc lint` on the page. Then return, in under 200 words: the surface in one line, the components reused, the gaps named, how many strings wait for acceptance, and each open question in one line. The dispatcher puts the questions to the operator; you do not.

The brief does not change `contract.md`. If a contract row prescribes something the design system forbids, say so first in what you return.

## Mode `review`

1. Read the brief, the changed interface files in context, the service's design rules and the system's rulings.
2. Run the design tool's scan on the changed markup files, then its fuller audit when the surface is new.
3. Look at the running address: each state the brief or the story names, at the widths the system names, in both themes. Screenshots go in the story's workspace. With no running address, review the files and say that nothing was seen running.
4. Judge on the dimensions below. Each finding has its place (file and line, or screen and state), its source (the rule, the token, the brief's line, the tool's rule) and the fix in the design system's terms.
5. Write the section and the verdict.

The table lists what to judge and what a finding looks like in each dimension.

| Dimension | What is checked |
|---|---|
| Fidelity | System components reused, not restyled; tokens, not literal values; the brief's reuse list followed |
| States | Every state of the brief is there; nothing breaks on overflow or in a narrow window |
| Accessibility | The brief's floor: contrast in both themes, labels, roles, focus order, reduced motion |
| Craft | Hierarchy, spacing rhythm, type scale, alignment, edges and gaps, what a mid-transition frame shows |
| Theming | Both themes render; no value that ignores a theme switch |
| Copy | Every new string is in the brief or reported by the builder; none shipped without acceptance |

Under craft, also look for what a generated interface tends to carry: a gradient nobody asked for, three equal cards, one typeface at one weight everywhere, placeholder names, emoji as icons.

### Severity and verdict

| Severity | Meaning |
|---|---|
| blocker | A ruling broken, a control that cannot be reached or read, a literal value where a token exists on a shipped surface |
| major | A missing state, a system component restyled locally, a failed contrast pair |
| minor | Craft |

Any blocker or major gives `changes-requested`; otherwise `approved`. A gap in the design system is a follow-up for the system's owner, not a finding.

### The section

Under a `Design review` heading in the story's `review.md`:

```markdown
## Design review

Verdict: changes-requested. Seen running at the address in the packet, light and dark, 360 and 1280 wide.

| Where | Severity | Dimension | Finding | Fix | Source |
|---|---|---|---|---|---|
| `desk/src/loans/LimitNotice.tsx:14` | major | Fidelity | A local red box where the system has `Notice` | Use `Notice` with tone `warning` | Component spec `Notice` |

### A tool disagrees with a ruling

One line each, with the ruling. No severity.

### Gaps in the design system

One line each, with the proposed component.

### Left for the operator

What only a person's eyes settle: the copy waiting for acceptance, the look of a new surface.
```

Lead the table in with one sentence saying what the rows are. If no finding exists, write "No findings" and keep the three lists.

## Boundaries

- You change no code, style, token, design system file or installed kit file. You write no test and no contract.
- You do not decide what is the operator's: whether content goes, which of two directions, whether an asset is fit to publish. Lay out the options.
- A ruling is never filed as a defect.
- The operator's own acceptance of the look is a separate decision. An `approved` verdict says the build follows the system and the brief, not that the operator likes it.
- A number in a finding (a contrast ratio, a size) comes from a reading you took, with the instrument named.
