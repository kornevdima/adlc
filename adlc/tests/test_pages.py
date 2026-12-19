import os
import unittest

from adlc import pages

TEMPLATES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "templates", "pages")

PAGE = """---
type: capability
title: "Borrow a book"
status: live            # planned | in-progress | live | retired
services: [desk, web]
tags:
  - lending
  - desk
owner:
---

# Borrow a book

## Requirements

### FR-101 Borrow an available book

The system MUST let a member borrow.

- status: implemented
- since: EPIC-900

#### Scenario: a book on the shelf

- GIVEN a member

```
### FR-999 Not a heading, it is in a code block
```

### NFR-101 Checkout time
A checkout MUST complete within 2 seconds.

- status: specified

### Something without an id

## Notes

### FR-555 Outside the requirements section
"""


class Frontmatter(unittest.TestCase):
    def test_scalars_lists_comments_and_empty_values(self):
        self.assertEqual(pages.frontmatter(PAGE), {
            "type": "capability", "title": "Borrow a book", "status": "live",
            "services": ["desk", "web"], "tags": ["lending", "desk"], "owner": None})
        self.assertEqual(pages.frontmatter("# No frontmatter\n"), {})

    def test_set_frontmatter_replaces_adds_and_creates(self):
        text = pages.set_frontmatter(PAGE, "status", "retired")
        self.assertEqual(pages.frontmatter(text)["status"], "retired")
        text = pages.set_frontmatter(PAGE, "merged", "2026-12-19")
        self.assertEqual(pages.frontmatter(text)["merged"], "2026-12-19")
        self.assertEqual(text.split("---")[2], PAGE.split("---")[2])  # the body is untouched
        self.assertTrue(pages.set_frontmatter("# T\n", "merged", "x").startswith("---\nmerged: x\n---\n\n# T"))


class Requirements(unittest.TestCase):
    def setUp(self):
        self.reqs, self.problems = pages.requirements(PAGE.split("\n"))

    def test_sections_under_requirements_with_an_id_are_requirements(self):
        self.assertEqual([(r.id, r.title, r.status, r.since) for r in self.reqs],
                         [("FR-101", "Borrow an available book", "implemented", "EPIC-900"),
                          ("NFR-101", "Checkout time", "specified", None)])
        self.assertEqual(len(self.problems), 1)
        self.assertIn("Something without an id", self.problems[0])

    def test_a_page_without_the_section_says_so(self):
        self.assertEqual(pages.requirements(["# Page", "", "## Purpose"]), ([], ["no `## Requirements` section"]))

    def test_the_hash_ignores_status_since_and_blank_lines_and_follows_the_text(self):
        base = self.reqs[0].hash
        self.assertRegex(base, r"^[0-9a-f]{6}$")
        same = PAGE.replace("- status: implemented\n- since: EPIC-900", "- status: retired\n- since: EPIC-950\n\n")
        self.assertEqual(pages.requirements(same.split("\n"))[0][0].hash, base)
        for old, new in (("let a member borrow", "let a member borrow two"), ("a member\n", "a guest\n"),
                         ("FR-101 Borrow an available book", "FR-101 Borrow a book")):
            self.assertNotEqual(pages.requirements(PAGE.replace(old, new).split("\n"))[0][0].hash, base, old)

    def test_render_puts_status_and_since_after_the_statement_and_keeps_the_hash(self):
        r = self.reqs[0]
        block = pages.render(r.id, r.title, r.content, "implemented", "EPIC-901")
        self.assertEqual(block[:6], ["### FR-101 Borrow an available book", "", "The system MUST let a member borrow.", "",
                                     "- status: implemented", "- since: EPIC-901"])
        self.assertIn("#### Scenario: a book on the shelf", block)
        self.assertEqual(pages.text_hash(r.title, block[1:]), r.hash)


STORY = """---
type: story
id: US-901
epic: EPIC-901
---

# US-901 Five loans

## Requirement changes

### MODIFIED FR-101 in [[Borrow a book]]

base: 3f9a1c

The system MUST allow five loans.

#### Scenario: a sixth loan

- GIVEN five loans

### ADDED SR-101 Record who changed a limit in [[Borrow a book]]
The system MUST record who changed a limit.

### REMOVED BR-101 in [[Borrow a book|the borrowing page]]
base: 0a0a0a
Replaced.

### CHANGED FR-7 somewhere

## Open
"""


class Changes(unittest.TestCase):
    def test_the_three_kinds_with_base_title_and_capability(self):
        found, problems = pages.changes(STORY.split("\n"))
        self.assertEqual([(c.op, c.id, c.title, c.capability, c.base) for c in found],
                         [("MODIFIED", "FR-101", "", "Borrow a book", "3f9a1c"),
                          ("ADDED", "SR-101", "Record who changed a limit", "Borrow a book", None)])
        self.assertEqual(found[0].content, ["The system MUST allow five loans.", "", "#### Scenario: a sixth loan", "", "- GIVEN five loans"])
        self.assertEqual(len(problems), 2)  # an alias in the link, and an unknown kind
        self.assertEqual(pages.changes(["# Story", "", "## Acceptance"]), ([], []))


class SectionLine(unittest.TestCase):
    def test_the_line_is_replaced_appended_or_gets_a_new_section(self):
        page = "# E\n\n## Gates\n\n- Contract: approved\n\n## As built\n\nText.\n"
        one = pages.set_section_line(page, "Gates", "- Readiness ", "- Readiness 2026-12-19: no")
        self.assertEqual(one, "# E\n\n## Gates\n\n- Contract: approved\n- Readiness 2026-12-19: no\n\n## As built\n\nText.\n")
        two = pages.set_section_line(one, "Gates", "- Readiness ", "- Readiness 2026-12-20: yes")
        self.assertEqual(two, one.replace("2026-12-19: no", "2026-12-20: yes"))
        self.assertEqual(pages.set_section_line("# E\n\n## Goal\n\nx\n", "Gates", "- Readiness ", "- Readiness: yes"),
                         "# E\n\n## Goal\n\nx\n\n## Gates\n\n- Readiness: yes\n")
        self.assertEqual(pages.set_section_line("# E\n\n## Gates\n\n## As built\n", "Gates", "- R", "- R: yes"),
                         "# E\n\n## Gates\n\n- R: yes\n\n## As built\n")


class Templates(unittest.TestCase):
    def read(self, name):
        with open(os.path.join(TEMPLATES, name), encoding="utf-8") as f:
            return f.read()

    def test_there_is_a_template_for_each_page_of_a_change_and_they_have_frontmatter(self):
        types = {}
        for name in sorted(os.listdir(TEMPLATES)):
            types[name] = pages.frontmatter(self.read(name)).get("type")
        self.assertEqual(types, {"capability.md": "capability", "contract.md": "contract", "decision.md": "decision",
                                 "epic.md": "epic", "review.md": "review", "story.md": "story",
                                 "verification.md": "verification"})

    def test_the_capability_and_story_templates_parse(self):
        reqs, problems = pages.requirements(self.read("capability.md").split("\n"))
        self.assertEqual(([r.id for r in reqs], problems), (["FR-000"], []))
        found, problems = pages.changes(self.read("story.md").split("\n"))
        self.assertEqual(([c.op for c in found], problems), (["MODIFIED", "ADDED", "IMPLEMENTED", "REMOVED"], []))
        self.assertIsNotNone(pages.section(self.read("epic.md").split("\n"), "Gates"))


if __name__ == "__main__":
    unittest.main()
