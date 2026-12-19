import json
import os
import unittest

from adlc import pages, schema
from adlc.tests.helpers import TODAY, FixtureCase

BORROW = "wiki/capabilities/Borrow a book.md"
US901 = "wiki/changes/EPIC-901/US-901/US-901.md"
US902 = "wiki/changes/EPIC-901/US-902/US-902.md"


class Index(FixtureCase):
    def test_build_lists_every_requirement_with_its_page_and_section(self):
        code, data = self.json("index", "build")
        self.assertEqual((code, data["problems"]), (0, []))
        self.assertEqual(data["counts"], {"requirements": 7, "stories": 3, "bugs": 0, "epics": 2, "decisions": 2, "approvals": 0, "tests": 0})
        with open(self.path(".adlc", "local", "index.json")) as f:
            index = json.load(f)
        self.assertEqual(schema.check(index, "index"), [])
        self.assertEqual(index["registers"]["requirements"],
                         ["BR-101", "FR-101", "FR-201", "FR-202", "FR-301", "NFR-101", "SR-101"])
        self.assertEqual({k: index["ids"]["FR-202"][k] for k in ("kind", "page", "section", "status", "capability")},
                         {"kind": "requirement", "page": "capabilities/Return a book.md", "section": "FR-202 Fine for a late return",
                          "status": "implemented", "capability": "Return a book"})
        self.assertEqual([c["title"] for c in index["capabilities"]], ["Borrow a book", "Renew a loan", "Return a book"])
        for ident, entry in index["ids"].items():
            self.assertTrue(os.path.isfile(self.path("wiki", entry["page"])), ident)

    def test_resolve_finds_a_requirement_a_story_an_epic_and_a_decision(self):
        code, data = self.json("index", "resolve", "FR-101")
        self.assertEqual((code, data["page"], data["section"], data["base"]),
                         (0, "capabilities/Borrow a book.md", "FR-101 Borrow an available book", "e11e86"))
        code, data = self.json("index", "resolve", "US-901")
        self.assertEqual((data["kind"], data["page"], data["epic"], data["status"], data["records"]),
                         ("story", "changes/EPIC-901/US-901/US-901.md", "EPIC-901", "in-progress", ["contract.md"]))
        self.assertEqual(self.json("index", "resolve", "US-900")[1]["archived"], True)
        self.assertEqual(self.json("index", "resolve", "EPIC-901")[1]["title"], "Raise the loan limit")
        self.assertEqual(self.json("index", "resolve", "DEC-0007")[1]["page"], "decisions/DEC-0007 A loan is renewed once.md")
        self.assertIn("wiki/capabilities/Borrow a book.md#FR-101 Borrow an available book", self.ok("index", "resolve", "FR-101"))
        self.assertEqual(self.json("index", "resolve", "FR-999"), (1, {"id": "FR-999", "found": False}))

    def test_a_requirement_an_open_story_adds_resolves_to_the_story_as_proposed(self):
        code, data = self.json("index", "resolve", "SR-101")
        self.assertEqual((data["status"], data["page"], data["story"]), ("proposed", "changes/EPIC-901/US-901/US-901.md", "US-901"))

    def test_the_index_is_never_stale(self):
        self.edit(BORROW, "### NFR-101 Checkout time", "### NFR-101 Checkout speed")
        self.assertEqual(self.json("index", "resolve", "NFR-101")[1]["section"], "NFR-101 Checkout speed")

    def test_registers(self):
        code, data = self.json("index", "register", "requirements", "--status", "specified")
        self.assertEqual([r["id"] for r in data["rows"]], ["FR-301", "NFR-101"])
        self.assertEqual([r["id"] for r in self.json("index", "register", "stories")[1]["rows"]], ["US-900", "US-901", "US-902"])
        self.assertIn("2 in the decisions register", self.ok("index", "register", "decisions"))
        self.assertEqual(self.adlc("index", "register", "wishes")[0], 2)

    def test_the_board_matches_the_stories_statuses(self):
        code, data = self.json("index", "board")
        self.assertEqual([e["id"] for e in data["epics"]], ["EPIC-901"])
        self.assertEqual({s: [c["id"] for c in cards] for s, cards in data["epics"][0]["columns"].items()},
                         {"planned": ["US-902"], "in-progress": ["US-901"]})
        self.assertEqual(list(data["epics"][0]["columns"]), ["planned", "in-progress"])
        self.edit(US902, "status: planned", "status: blocked")
        self.assertEqual(list(self.json("index", "board")[1]["epics"][0]["columns"]), ["in-progress", "blocked"])
        code, data = self.json("index", "board", "--all")
        self.assertEqual([(e["id"], e["archived"]) for e in data["epics"]], [("EPIC-900", True), ("EPIC-901", False)])
        self.assertIn("  in-progress  US-901 Let a member hold up to five loans", self.ok("index", "board"))

    def test_next_id_counts_pages_and_open_deltas(self):
        self.assertEqual(self.ok("index", "next", "FR"), "FR-302\n")
        self.assertEqual(self.ok("index", "next", "SR"), "SR-102\n")  # SR-101 exists only as US-901's delta
        self.assertEqual(self.ok("index", "next", "US"), "US-903\n")
        self.assertEqual(self.ok("index", "next", "DEC"), "DEC-0008\n")
        self.assertEqual(self.ok("index", "next", "BUG"), "BUG-001\n")
        self.assertEqual(self.adlc("index", "next", "fr")[0], 2)

    def test_build_reports_what_does_not_parse_and_still_writes_the_index(self):
        self.edit(BORROW, "### NFR-101 Checkout time", "### FR-201 Checkout time")
        self.edit(US902, "epic: EPIC-901", "epic: EPIC-900")
        os.makedirs(self.path("wiki", "changes", "EPIC-902", "US-910"))
        self.write("wiki/capabilities/Join the library.md", "# Join the library\n\n## Purpose\n\nText.\n")
        code, data = self.json("index", "build")
        self.assertEqual(code, 1)
        problems = "\n".join(data["problems"])
        for text in ("FR-201 is on two pages", "frontmatter says epic EPIC-900, the folder is EPIC-901",
                     "changes/EPIC-902/: no epic page EPIC-902.md", "changes/EPIC-902/US-910/: no story page US-910.md",
                     "capabilities/Join the library.md: no `## Requirements` section"):
            self.assertIn(text, problems)
        self.assertTrue(os.path.isfile(self.path(".adlc", "local", "index.json")))

    def test_two_open_stories_adding_the_same_id_is_a_problem(self):
        self.edit(US902, "## Open", "### ADDED SR-101 Another rule in [[Borrow a book]]\n\nThe system MUST do something else.\n\n## Open")
        code, data = self.json("index", "build")
        self.assertEqual(data["problems"], ["SR-101 is added by two open stories: US-901 and US-902"])


class Delta(FixtureCase):
    def reqs(self):
        return {r.id: r for r in pages.requirements(self.read(BORROW).split("\n"))[0]}

    def test_check_passes_and_notes_two_stories_on_one_requirement(self):
        code, data = self.json("delta", "check", "--all")
        self.assertEqual(code, 0)
        self.assertEqual([(s["story"], s["state"]) for s in data["stories"]], [("US-901", "ready"), ("US-902", "ready")])
        self.assertEqual(data["shared"], {"FR-101": ["US-901", "US-902"]})
        self.assertEqual(self.json("delta", "check", "US-901")[1]["stories"][0]["changes"],
                         [{"op": "MODIFIED", "id": "FR-101", "capability": "Borrow a book", "base": "e11e86"},
                          {"op": "ADDED", "id": "SR-101", "capability": "Borrow a book", "base": None},
                          {"op": "REMOVED", "id": "BR-101", "capability": "Borrow a book", "base": "2daebf"}])

    def test_merge_adds_modifies_and_removes_and_the_page_shows_only_the_current_text(self):
        before = self.read(BORROW)
        code, data = self.json("delta", "merge", "US-901")
        self.assertEqual((code, data["state"], data["pages"]), (0, "merged", ["capabilities/Borrow a book.md"]))
        after = self.read(BORROW)
        reqs = self.reqs()
        self.assertEqual(list(reqs), ["FR-101", "NFR-101", "SR-101"])
        self.assertIn("up to five loans at once", after)
        self.assertIn("#### Scenario: a sixth loan", after)
        self.assertNotIn("Three loans at once", after)
        self.assertNotIn("MODIFIED", after)
        self.assertEqual((reqs["FR-101"].status, reqs["FR-101"].since, reqs["FR-101"].title),
                         ("implemented", "EPIC-901", "Borrow an available book"))
        self.assertEqual((reqs["SR-101"].status, reqs["SR-101"].since), ("implemented", "EPIC-901"))
        self.assertEqual(reqs["NFR-101"].status, "specified")
        # everything outside the Requirements section, and the untouched requirement, is as it was
        self.assertEqual(after.split("## Requirements")[0], before.split("## Requirements")[0])
        self.assertIn(before[before.index("### NFR-101"):].strip(), after)
        self.assertNotIn("\n\n\n", after)
        self.assertEqual(pages.frontmatter(self.read(US901))["merged"], TODAY)
        self.assertEqual(self.read("wiki/capabilities/Return a book.md").count("FR-20"), 2)
        self.assertEqual(self.json("index", "resolve", "SR-101")[1]["page"], "capabilities/Borrow a book.md")
        self.assertEqual(self.json("index", "resolve", "BR-101")[0], 1)

    def test_a_second_story_written_against_the_old_text_stops_with_the_reason(self):
        self.ok("delta", "merge", "US-901")
        page = self.read(BORROW)
        code, data = self.json("delta", "merge", "US-902")
        self.assertEqual((code, data["state"], data["pages"]), (1, "stops", []))
        self.assertEqual(len(data["problems"]), 1)
        self.assertIn("MODIFIED FR-101: the requirement has moved. The delta was written against e11e86", data["problems"][0])
        self.assertIn(f"the page is now {self.reqs()['FR-101'].hash}", data["problems"][0])
        self.assertEqual(self.read(BORROW), page)
        self.assertNotIn("merged", pages.frontmatter(self.read(US902)))
        self.assertEqual(self.json("delta", "check", "--all")[0], 1)

    def test_the_stopped_story_merges_once_its_delta_is_rewritten_on_the_new_base(self):
        self.ok("delta", "merge", "US-901")
        new = self.json("index", "resolve", "FR-101")[1]["base"]
        self.edit(US902, "base: e11e86", f"base: {new}")
        self.ok("delta", "merge", "US-902")
        self.assertIn("MUST name the overdue loan when it refuses", self.read(BORROW))
        self.assertEqual(self.json("delta", "check", "--all")[1]["stories"], [])

    def test_merging_twice_changes_nothing(self):
        self.ok("delta", "merge", "US-901")
        page = self.read(BORROW)
        code, out, _ = self.adlc("delta", "merge", "US-901")
        self.assertEqual(code, 0)
        self.assertIn(f"already merged on {TODAY}", out)
        self.assertEqual(self.read(BORROW), page)
        self.assertEqual(self.json("delta", "check", "US-901")[1]["stories"][0]["state"], "merged")

    def test_a_merge_that_would_stop_writes_nothing_even_when_other_changes_are_fine(self):
        self.edit(BORROW, "A member MUST NOT hold more than three loans at once.", "A member MUST NOT hold more than four loans at once.")
        page = self.read(BORROW)
        code, data = self.json("delta", "merge", "US-901")
        self.assertEqual(code, 1)
        self.assertIn("REMOVED BR-101: the requirement has moved", data["problems"][0])
        self.assertEqual(self.read(BORROW), page)

    def test_a_change_of_status_alone_does_not_move_the_base(self):
        self.edit(BORROW, "- status: implemented\n- since: EPIC-900\n\n#### Scenario: a book on the shelf",
                  "- status: verified\n- since: EPIC-900\n\n#### Scenario: a book on the shelf")
        self.assertEqual(self.json("delta", "check", "US-901")[0], 0)

    def test_check_names_each_thing_that_is_wrong_with_a_delta(self):
        self.edit(US901, "### ADDED SR-101 Record who changed a loan limit in [[Borrow a book]]",
                  "### ADDED FR-201 in [[Borrow a book]]")
        self.edit(US901, "base: 2daebf\n", "")
        self.edit(US901, "## Open", "### MODIFIED FR-301 in [[Borrow a book]]\n\nbase: aaaaaa\n\nText.\n\n"
                  "### REMOVED FR-777 in [[Lend a tool]]\n\n### MODIFIED US-900 in [[Borrow a book]]\n\nbase: aaaaaa\n\nText.\n\n"
                  "### MODIFIED FR-101 in [[Borrow a book]]\n\nbase: e11e86\n\n## Open")
        code, data = self.json("delta", "check", "US-901")
        problems = "\n".join(data["stories"][0]["problems"])
        self.assertEqual(code, 1)
        for text in ("ADDED FR-201: FR-201 already exists on [[Return a book]]",
                     "ADDED FR-201: an added requirement needs a title",
                     "REMOVED BR-101: no `base:` line; the requirement's hash is 2daebf",
                     "MODIFIED FR-301: FR-301 is not on [[Borrow a book]]; it is on [[Renew a loan]]",
                     "REMOVED FR-777: no capability page [[Lend a tool]]",
                     "MODIFIED US-900: a requirement id is FR, NFR, SR or BR",
                     "MODIFIED FR-101: the story changes FR-101 twice",
                     "MODIFIED FR-101: no requirement text"):
            self.assertIn(text, problems)

    def test_a_story_that_builds_a_requirement_as_written_marks_it_implemented(self):
        renew = "wiki/capabilities/Renew a loan.md"
        base = self.json("index", "resolve", "FR-301")[1]["base"]
        self.edit(US902, "## Open", f"### IMPLEMENTED FR-301 in [[Renew a loan]]\n\nbase: {base}\n\n## Open")
        self.edit(US902, "base: e11e86", f"base: {self.json('index', 'resolve', 'FR-101')[1]['base']}")
        before = self.read(renew)
        self.ok("delta", "merge", "US-902")
        after = self.read(renew)
        self.assertEqual(after, before.replace("- status: specified", "- status: implemented\n- since: EPIC-901"))
        entry = self.json("index", "resolve", "FR-301")[1]
        self.assertEqual((entry["status"], entry["since"], entry["base"]), ("implemented", "EPIC-901", base))

    def test_implemented_stops_on_a_moved_base_and_takes_no_text(self):
        self.edit(US902, "## Open", "### IMPLEMENTED FR-301 in [[Renew a loan]]\n\nbase: aaaaaa\n\nThe system MUST do more.\n\n## Open")
        problems = "\n".join(self.json("delta", "check", "US-902")[1]["stories"][0]["problems"])
        self.assertIn("IMPLEMENTED FR-301: the requirement has moved", problems)
        self.assertIn("IMPLEMENTED FR-301: a requirement built as it is written takes no text", problems)

    def test_bad_input(self):
        for argv in (("delta", "check"), ("delta", "check", "US-901", "--all"), ("delta", "merge", "US-999"),
                     ("delta", "merge", "US-900")):
            self.assertEqual(self.adlc(*argv)[0], 2, argv)
        self.assertIn("archived with its epic", self.adlc("delta", "merge", "US-900")[2])

    def test_an_added_requirement_lands_before_the_next_section_of_the_page(self):
        self.edit("wiki/capabilities/Renew a loan.md", "- status: specified\n", "- status: specified\n\n## Contracts\n\nNone yet.\n")
        self.edit(US902, "## Open", "### ADDED FR-302 Renew at the desk in [[Renew a loan]]\n\nThe system MUST let a librarian renew a loan.\n\n## Open")
        self.edit(US902, "### MODIFIED FR-101 in [[Borrow a book]]", "### MODIFIED FR-101 Borrow a book that is in in [[Borrow a book]]")
        self.ok("delta", "merge", "US-902")
        page = self.read("wiki/capabilities/Renew a loan.md")
        self.assertLess(page.index("### FR-302 Renew at the desk"), page.index("## Contracts"))
        self.assertLess(page.index("### FR-301"), page.index("### FR-302"))
        self.assertTrue(page.endswith("## Contracts\n\nNone yet.\n"))
        self.assertIn("### FR-101 Borrow a book that is in\n", self.read(BORROW))  # a title in the delta renames it


if __name__ == "__main__":
    unittest.main()


RULING = """---
type: decision
id: {id}
status: {status}
decided_by: "the head librarian"
decided_on: 2026-06-01
scope: governance
tool: {tool}
use_case: {use}
expires: {expires}
---

# {id} {title}

## Decision

Approved for this purpose.
"""


class Approvals(FixtureCase):
    def ruling(self, ident, title, tool="Shelfmark", use="Print the overdue letters", expires="2027-06-01", status="accepted"):
        self.write(f"wiki/decisions/{ident} {title}.md",
                   RULING.format(id=ident, title=title, tool=tool, use=use, expires=expires, status=status))

    def test_a_governance_record_is_in_the_approvals_register_with_its_tool_use_and_date(self):
        self.ruling("DEC-0008", "Shelfmark prints the overdue letters")
        code, data = self.json("index", "build")
        self.assertEqual((code, data["problems"], data["counts"]["approvals"], data["counts"]["decisions"]), (0, [], 1, 3))
        with open(self.path(".adlc", "local", "index.json")) as f:
            index = json.load(f)
        self.assertEqual(schema.check(index, "index"), [])
        self.assertEqual({k: index["ids"]["DEC-0008"].get(k) for k in ("scope", "tool", "use_case", "expires")},
                         {"scope": "governance", "tool": "Shelfmark", "use_case": "Print the overdue letters", "expires": "2027-06-01"})
        self.assertNotIn("scope", index["ids"]["DEC-0001"])
        code, data = self.json("index", "register", "approvals")
        self.assertEqual(([r["id"] for r in data["rows"]], data["due"], data["warn_days"]), (["DEC-0008"], [], 60))
        self.assertIn("Shelfmark: Print the overdue letters", self.ok("index", "register", "approvals"))

    def test_an_accepted_ruling_is_due_when_its_date_is_near_or_past_and_a_proposed_one_is_not(self):
        self.ruling("DEC-0008", "Shelfmark prints the overdue letters", expires="2026-12-01")
        self.ruling("DEC-0009", "Shelfmark sends the reminders", use="Send the reminders", expires="2027-02-01")
        self.ruling("DEC-0010", "Shelfmark keeps the member list", use="Keep the member list", expires="2026-12-01", status="proposed")
        self.ruling("DEC-0011", "Cardex scans the cards", tool="Cardex", use="Scan the cards", expires="2027-12-01")
        rows = {r["id"]: r.get("due") for r in self.json("index", "register", "approvals")[1]["rows"]}
        self.assertEqual(rows, {"DEC-0008": "expired", "DEC-0009": "soon", "DEC-0010": None, "DEC-0011": None})
        self.ok("profile", "set", "governance.warn_days", "30")
        code, data = self.json("index", "register", "approvals")
        self.assertEqual((data["due"], data["warn_days"]), (["DEC-0008"], 30))

    def test_one_tool_for_two_purposes_is_two_records_and_the_tool_filter_lists_both(self):
        self.ruling("DEC-0008", "Shelfmark prints the overdue letters")
        self.ruling("DEC-0009", "Shelfmark sends the reminders", use="Send the reminders")
        self.ruling("DEC-0010", "Cardex scans the cards", tool="Cardex", use="Scan the cards")
        code, data = self.json("index", "register", "approvals", "--tool", "shelfmark")
        self.assertEqual([(r["id"], r["use_case"]) for r in data["rows"]],
                         [("DEC-0008", "Print the overdue letters"), ("DEC-0009", "Send the reminders")])
        self.assertEqual(self.adlc("index", "register", "decisions", "--tool", "Shelfmark")[0], 2)

    def test_a_governance_record_without_a_tool_or_with_a_bad_date_is_a_problem(self):
        self.ruling("DEC-0008", "A ruling with holes", tool="", expires="next spring")
        code, data = self.json("index", "build")
        self.assertEqual(code, 1)
        self.assertEqual(len([p for p in data["problems"] if "DEC-0008" in p]), 2, data["problems"])


class Glossary(FixtureCase):
    def test_the_terms_of_a_domain_page_are_in_the_index_with_their_domain_and_page(self):
        code, data = self.json("index", "build")
        self.assertEqual((code, data["problems"]), (0, []))
        with open(self.path(".adlc", "local", "index.json")) as f:
            index = json.load(f)
        self.assertEqual(schema.check(index, "index"), [])
        self.assertEqual([t["term"] for t in index["terms"]], ["Fine", "Loan", "Loan limit", "Renewal"])
        self.assertEqual({k: index["terms"][2][k] for k in ("definition", "domain", "page")},
                         {"definition": "how many loans a member may hold at once.", "domain": "Lending", "page": "product/Lending.md"})

    def test_the_glossary_prints_the_families_the_tree_the_terms_and_every_id(self):
        code, data = self.json("index", "glossary")
        self.assertEqual(code, 0)
        self.assertEqual([f["prefix"] for f in data["families"]], ["BR", "DEC", "EPIC", "FR", "NFR", "SR", "US"])
        lending = data["domains"][0]
        self.assertEqual((lending["name"], [c["title"] for c in lending["capabilities"]], len(lending["terms"])),
                         ("Lending", ["Borrow a book", "Renew a loan", "Return a book"], 4))
        self.assertEqual(lending["capabilities"][1]["requirements"], [{"id": "FR-301", "title": "Renew a loan once"}])
        self.assertEqual(len(data["ids"]), 14)
        out = self.ok("index", "glossary")
        self.assertIn("    FR: a functional requirement: something a user can do", out)
        self.assertIn("    Renewal: a loan's due date moved later, once, at the member's request.", out)

    def test_one_term_or_one_id_is_looked_up_and_an_unknown_name_exits_1(self):
        code, data = self.json("index", "glossary", "loan LIMIT")
        self.assertEqual((code, data["term"], data["domain"]), (0, "Loan limit", "Lending"))
        code, data = self.json("index", "glossary", "DEC-0007")
        self.assertEqual((code, data["kind"], data["where"]), (0, "decision", "decisions/DEC-0007 A loan is renewed once.md"))
        self.assertEqual(self.json("index", "glossary", "Shelf"), (1, {"name": "Shelf", "found": False}))

    def test_a_term_defined_twice_with_other_words_and_a_line_that_is_no_term_are_problems(self):
        self.write("wiki/product/Catalogue.md", "---\ntype: product\n---\n\n# Catalogue\n\n## Terms\n\n"
                   "- **Loan**: a book that is out.\n- **Copy**: one physical book.\n- a line with no definition\n"
                   "- **Fine**: what a member owes for a late return, counted per day.\n\n"
                   "## Terms in translation\n\n| Term | Ukrainian |\n|---|---|\n| Copy | примірник |\n")
        code, data = self.json("index", "build")
        self.assertEqual(code, 1)
        self.assertEqual(sorted(data["problems"]),
                         ["product/Catalogue.md: line 11: a term is written `- **Term**: its definition`",
                          "the term Loan is defined twice with different text: product/Catalogue.md and product/Lending.md"])
        code, data = self.json("index", "glossary", "copy")
        self.assertEqual((data["domain"], data["translations"]), ("Catalogue", {"Ukrainian": "примірник"}))
        self.assertIn("Copy (Ukrainian: примірник): one physical book.", self.ok("index", "glossary"))

    def test_the_glossary_page_is_written_under_the_local_folder_only_on_request(self):
        self.ok("index", "glossary")
        self.assertFalse(os.path.exists(self.path(".adlc", "local", "exports", "glossary.md")))
        self.assertIn("wrote .adlc/local/exports/glossary.md", self.ok("index", "glossary", "--out"))
        with open(self.path(".adlc", "local", "exports", "glossary.md"), encoding="utf-8") as f:
            page = f.read()
        self.assertIn("### Lending", page)
        self.assertIn("- Loan: a book a member holds, from checkout at the desk to its return.", page)
        self.assertFalse(os.path.exists(self.path("wiki", "glossary.md")))
