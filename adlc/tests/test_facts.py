import json
import os
import unittest

from adlc import schema
from adlc.tests.helpers import TODAY, VaultCase

ADD = ("facts", "add", "--subject", "testing", "--fact", "The e2e suite needs PORT=4110.",
       "--reason", "A run without it recreated shared containers.")


class Facts(VaultCase):
    def setUp(self):
        super().setUp()
        self.write("services/desk/e2e.config.ts", "".join(f"line {n}\n" for n in range(1, 21)))
        self.write("wiki/capabilities/Borrow a book.md", "# Borrow a book\n\n## FR-101 Borrow an available book\n\nText.\n")

    def lines(self):
        with open(self.path(".adlc", "local", "facts.jsonl")) as f:
            return [json.loads(line) for line in f]

    def rewrite(self, rows):
        self.write(".adlc/local/facts.jsonl", "".join(json.dumps(r) + "\n" for r in rows))

    def test_add_stores_one_line_with_a_re_check_date_90_days_on(self):
        code, data = self.json(*ADD, "--cite", "file:services/desk/e2e.config.ts:12-18")
        self.assertEqual(code, 0)
        fact = self.lines()[0]
        self.assertEqual(fact, data["fact"])
        self.assertEqual(schema.check(fact, "fact"), [])
        self.assertEqual((fact["id"], fact["stored"], fact["recheck"], fact["scope"]),
                         ("f-0001", TODAY, "2027-03-19", "vault"))
        self.assertEqual(fact["citations"], [{"type": "file", "path": "services/desk/e2e.config.ts", "lines": [12, 18]}])
        self.ok(*ADD, "--cite", "page:Borrow a book#FR-101 Borrow an available book", "--cite", "session:2026-12-19-a",
                "--scope", "service:desk")
        self.assertEqual([f["id"] for f in self.lines()], ["f-0001", "f-0002"])

    def test_the_re_check_period_comes_from_the_profile(self):
        self.ok("profile", "set", "facts.recheck_days", "30")
        self.ok(*ADD, "--cite", "session:s1")
        self.assertEqual(self.lines()[0]["recheck"], "2027-01-18")

    def test_add_refuses_a_fact_without_a_citation_or_with_one_that_does_not_resolve(self):
        for extra, text in (((), "needs a citation"),
                            (("--cite", "file:services/desk/missing.ts"), "no file services/desk/missing.ts"),
                            (("--cite", "file:services/desk/e2e.config.ts:12-40"), "has 20 lines"),
                            (("--cite", "file:../outside.txt"), "no file ../outside.txt"),
                            (("--cite", "page:Return a book"), "no wiki page Return a book"),
                            (("--cite", "page:Borrow a book#FR-999"), "no section 'FR-999'"),
                            (("--cite", "url:example"), "bad citation type"),
                            (("--cite", "session:s1", "--scope", "team"), "scope must match")):
            code, _, err = self.adlc(*ADD, *extra)
            self.assertEqual(code, 2, extra)
            self.assertIn(text, err)
        self.assertFalse(os.path.exists(self.path(".adlc", "local", "facts.jsonl")))

    def test_check_lists_a_broken_citation_a_missing_one_and_a_date_in_the_past(self):
        self.ok(*ADD, "--cite", "file:services/desk/e2e.config.ts:12-18")
        self.ok(*ADD, "--cite", "page:capabilities/Borrow a book")
        self.ok(*ADD, "--cite", "session:s1")
        self.assertEqual(self.json("facts", "check"), (0, {"facts": 3, "findings": [], "bad_lines": []}))
        self.write("services/desk/e2e.config.ts", "line 1\n")  # the cited lines are gone
        rows = self.lines()
        rows[2]["citations"] = []
        rows[1]["recheck"] = "2026-12-18"
        self.rewrite(rows)
        code, data = self.json("facts", "check")
        self.assertEqual(code, 1)
        self.assertEqual({r["id"]: r["findings"] for r in data["findings"]},
                         {"f-0001": ["services/desk/e2e.config.ts has 1 lines, the citation names 12-18"],
                          "f-0002": ["re-check was due on 2026-12-18"], "f-0003": ["no citation"]})

    def test_confirm_gives_a_new_date_and_reading_does_not(self):
        self.ok(*ADD, "--cite", "session:s1")
        os.environ["ADLC_TODAY"] = "2027-03-01"
        self.ok("facts", "list")
        self.ok("facts", "check")
        self.assertEqual(self.lines()[0]["recheck"], "2027-03-19")
        self.ok("facts", "confirm", "f-0001")
        fact = self.lines()[0]
        self.assertEqual((fact["confirmed"], fact["recheck"], fact["stored"]), ("2027-03-01", "2027-05-30", TODAY))
        self.assertEqual(self.adlc("facts", "confirm", "f-0009")[0], 2)

    def test_confirm_refuses_a_fact_whose_citation_no_longer_holds(self):
        self.ok(*ADD, "--cite", "file:services/desk/e2e.config.ts:12-18")
        self.write("services/desk/e2e.config.ts", "line 1\n")
        code, _, err = self.adlc("facts", "confirm", "f-0001")
        self.assertEqual(code, 2)
        self.assertIn("its citation does not hold", err)

    def test_expire_drops_by_id_or_everything_past_its_date(self):
        for _ in range(3):
            self.ok(*ADD, "--cite", "session:s1")
        code, data = self.json("facts", "expire", "f-0002")
        self.assertEqual(([f["id"] for f in data["expired"]], data["kept"]), (["f-0002"], 2))
        self.assertEqual(self.json("facts", "expire", "--due")[1]["expired"], [])
        os.environ["ADLC_TODAY"] = "2027-03-20"
        self.ok("facts", "expire", "--due")
        self.assertEqual(self.lines(), [])
        for argv in (("facts", "expire"), ("facts", "expire", "f-0001", "--due"), ("facts", "expire", "f-0042")):
            self.assertEqual(self.adlc(*argv)[0], 2, argv)

    def test_a_bad_line_is_reported_and_stops_every_write(self):
        self.ok(*ADD, "--cite", "session:s1")
        with open(self.path(".adlc", "local", "facts.jsonl"), "a") as f:
            f.write("{broken\n" + json.dumps({"schema": "adlc.fact/1", "id": "f-2"}) + "\n")
        code, data = self.json("facts", "check")
        self.assertEqual((code, len(data["bad_lines"])), (1, 2))
        for argv in ((*ADD, "--cite", "session:s2"), ("facts", "confirm", "f-0001"), ("facts", "expire", "f-0001")):
            self.assertEqual(self.adlc(*argv)[0], 2)
        with open(self.path(".adlc", "local", "facts.jsonl")) as f:
            self.assertEqual(len(f.read().splitlines()), 3)

    def test_list_filters_by_subject(self):
        self.ok(*ADD, "--cite", "session:s1")
        self.ok("facts", "add", "--subject", "deploy", "--fact", "x", "--reason", "y", "--cite", "session:s1")
        code, data = self.json("facts", "list", "--subject", "deploy")
        self.assertEqual([f["id"] for f in data["facts"]], ["f-0002"])
        self.assertIn("2 fact(s)", self.ok("facts", "list"))


if __name__ == "__main__":
    unittest.main()
