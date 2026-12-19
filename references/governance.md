# Governance forms

The forms the `govern` skill fills. Each one goes into a section of one decision record under `wiki/decisions/`; no form is a page or a file of its own. A ruling covers one tool for one purpose. The list of rulings is not kept by hand: `adlc index register approvals` prints it from the records.

## The record's frontmatter

A governance record is a decision record with four more lines:

```yaml
scope: governance
tool: Shelfmark
use_case: Print the overdue letters
expires: 2027-06-01
```

- `tool` is the tool's or the vendor's name, spelled the same in every record, because `--tool` matches on it.
- `use_case` is the one purpose, in a few words a newcomer understands.
- `expires` is the date the ruling is reviewed by. Nothing happens by itself on that date: the session-start hook names the record, and the register marks it `soon` inside the warning window (60 days, or the profile's `governance.warn_days`) and `expired` after it.

The status values are the decision record's own: `proposed`, `accepted`, `superseded`, `rejected`. Only the operator sets `accepted`.

## Intake

Goes into **Context**. Leave a line as an open question when the sources do not settle it; never fill it with a guess.

```markdown
- Use: <one sentence, the job being done>
- Tool or vendor: <name>
- Asked by, and who owns the use: <roles>
- Data it touches: <for example members' contact details, or none>
- Risk: low | medium | high, with the reason (the profile's risk tier is the starting point)
- Already in use: no | yes, since <when>, with no ruling
- Alternatives known so far: <list, or none yet>
- Decision wanted by: <date>
```

## Compliance scope

Goes into **Context**, under the intake. It is written for this tool and this purpose and is never copied from another record, even one for the same tool.

```markdown
- Class of the data: public | internal | confidential | regulated
- Kinds of data: <personal, health, payment, credentials, none>
- Where it may be stored, and for how long: <stated, or an open question>
- Does the vendor process the data, and where: <from the vendor's terms, cited>
- Controls required before use: <for example a signed data processing agreement, single sign-on, an audit log>
```

What this section requires of the product becomes requirements in discovery; say so in the record's Consequences.

## Vendor review

Goes into **Context** when the question is whether the vendor is sound. Score each line from 1 to 5 with one sentence of evidence and its source. A line with no evidence is an open question, not a middle score.

| Dimension | Weight |
|---|---|
| Finances and funding | 20% |
| Adoption and customer base | 15% |
| Roadmap and release cadence | 15% |
| Support and service terms | 15% |
| Getting the data out, and the cost of leaving | 20% |
| Security and compliance | 15% |

Under the table, state the weighted score out of 100, the vendor's state (`active`, `at risk`, `acquired`, `closing`), how the project would leave, and what would force a review before the `expires` date: an acquisition, an end-of-life notice, a change of terms or price, a new purpose.

## Buy or build

Goes into **Alternatives considered**. Always include doing nothing and anything the project already has.

| Option | First year | Three years | Time to first use | Main risk | Cost of leaving |
|---|---|---|---|---|---|
| Do nothing | | | | the gap stays | |
| Use what we have: `<tool>` | | | | | |
| Buy `<vendor>` | | | | | |
| Build it | | | | | |

- A cost covers the licence, setting it up, connecting it, running it and leaving it.
- Every figure has a source beside it. A figure with none is labelled an estimate.
- Present the table before the recommendation. The recommendation is one paragraph that refers to the numbers; the operator chooses.
- When the choice changes a service's design, name the architecture decision it needs in the Consequences. Do not write that decision here.

## Migration checklist

Goes into **Consequences** of the record that supersedes a ruling after a vendor event.

```markdown
- [ ] The uses and the rulings affected: <ids from `adlc index register approvals --tool "<vendor>"`>
- [ ] Our data exported and checked
- [ ] Replacements compared (buy or build, above)
- [ ] A new ruling for the replacement. The old ruling does not carry over
- [ ] A compliance scope for the replacement
- [ ] The cutover plan and its last possible date
- [ ] The old subscription ended
```

## Rules section

Every governance record ends with rules an agent can follow, for example:

```markdown
- Overdue letters MUST be printed through Shelfmark and no other service.
- Members' phone numbers MUST NOT be sent to Shelfmark.
```
