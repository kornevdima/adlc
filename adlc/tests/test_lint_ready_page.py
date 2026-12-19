import unittest

from adlc.tests.helpers import TODAY, FixtureCase

BORROW = "wiki/capabilities/Borrow a book.md"
EPIC = "wiki/changes/EPIC-901/EPIC-901.md"


class Lint(FixtureCase):
    def test_a_blocking_question_on_a_story_is_found_only_when_asked_for(self):
        page = "wiki/changes/EPIC-901/US-902/US-902.md"
        self.edit(page, "## Open\n", "## Open\n\n- Blocking: is the reason shown to the member or only to the desk? Answer: the head librarian.\n")
        self.assertEqual(self.json("lint", self.path(page))[1]["findings"], [])
        code, data = self.json("lint", "--only", "questions", self.path("wiki/changes"))
        self.assertEqual((code, [(f["check"], f["file"]) for f in data["findings"]]), (1, [("questions", page)]))
        self.assertIn("a blocking question is open: - Blocking: is the reason shown", data["findings"][0]["text"])

    def test_the_fixture_is_clean(self):
        code, data = self.json("lint")
        self.assertEqual((code, data["findings"], data["pages"]), (0, [], 16))

    def test_each_check_reports_its_finding_with_file_and_line(self):
        self.edit(BORROW, "A member takes a book home.", "A member takes a book home — for three weeks.")
        self.edit(BORROW, "## Plan and status\n", "## Plan and status\n\n**Update 2026-12-01:** the limit was three.\n")
        self.edit(EPIC, "- [[US-902]]", "- [[US-902]]\n- [[US-950]] and [[FR-101|the borrowing rule]] and `[[US-951]]`")
        code, data = self.json("lint")
        self.assertEqual(code, 1)
        self.assertEqual(data["counts"], {"writing": 1, "history": 1, "links": 1})
        by = {f["check"]: f for f in data["findings"]}
        self.assertEqual((by["writing"]["file"], by["writing"]["line"]), (BORROW, 13))
        self.assertEqual((by["history"]["file"], by["history"]["line"]), (BORROW, 17))
        self.assertEqual(by["links"]["text"], "[[US-950]] is not in the index: no page or section has that id")
        code, data = self.json("lint", "--only", "links")
        self.assertEqual(data["counts"], {"links": 1})
        self.assertEqual(self.adlc("lint", self.path("wiki", "decisions"))[0], 0)
        self.assertIn(f"{EPIC}:17: [links]", self.adlc("lint", self.path(EPIC))[1])

    def test_a_link_to_a_requirement_an_open_story_adds_resolves_and_one_to_a_removed_requirement_does_not(self):
        self.assertEqual(self.json("lint", "--only", "links")[0], 0)  # [[SR-101]] in the contract is US-901's delta
        self.edit(EPIC, "- [[US-902]]", "- [[US-902]], which follows the old [[BR-101]]")
        self.ok("delta", "merge", "US-901")
        code, data = self.json("lint", "--only", "links")
        self.assertEqual([f["text"][:10] for f in data["findings"]], ["[[BR-101]]"])

    def test_history_is_allowed_where_history_lives(self):
        self.write("wiki/changes/archive/EPIC-900/notes.md", "# Notes\n\n**Update 2026-11-09:** the fine was flat (was 2 a day). See [[US-777]].\n")
        self.write("wiki/decisions/DEC-0008 Fines are capped.md", "---\ntype: decision\nid: DEC-0008\n---\n\n# DEC-0008 Fines are capped\n\nThis supersedes [[DEC-0001]].\n")
        self.assertEqual(self.json("lint", "--only", "history", "--only", "links")[1]["findings"], [])

    def test_bad_input(self):
        self.assertEqual(self.adlc("lint", self.path("wiki", "nope"))[0], 2)
        self.assertEqual(self.adlc("lint", "--only", "spelling")[0], 2)


class ReadyOnTheEpicPage(FixtureCase):
    def test_the_verdict_is_the_one_readiness_line_of_the_gates_section(self):
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual((code, data["verdict"], data["epic_page"]), (1, "no", EPIC))
        self.assertIn(f"- Readiness {TODAY}: no, 1 gap(s), 1 blocking\n\n## As built", self.read(EPIC))
        self.ok("profile", "verify-gates")
        self.ok("ready", "--epic", "EPIC-901")
        page = self.read(EPIC)
        self.assertEqual(page.count("- Readiness "), 1)
        self.assertIn(f"- Contract [[US-901]]: approved by the head librarian on 2026-12-16\n- Readiness {TODAY}: yes\n", page)
        self.assertEqual(self.json("lint")[0], 0)

    def test_an_epic_with_no_page_only_gets_the_file(self):
        code, data = self.json("ready", "--epic", "EPIC-950")
        self.assertIsNone(data["epic_page"])


if __name__ == "__main__":
    unittest.main()
