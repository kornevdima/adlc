"""The reader contract: every question a reader asks has an answer from the command, read
from the files the contract names."""
import json
import os
import re
import subprocess
import unittest

from adlc import cli, schema
from adlc.tests.helpers import TODAY, FixtureCase

CONTRACT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                        "references", "reader-contract.md")
RECORD = "services/desk/wiki/changes/EPIC-901/US-901/review.md"


class Contract(unittest.TestCase):
    def setUp(self):
        with open(CONTRACT, encoding="utf-8") as f:
            self.text = f.read()

    def test_every_schema_the_contract_names_ships_at_that_number(self):
        named = set(re.findall(r"`adlc\.([a-z-]+)/(\d+)`", self.text))
        self.assertEqual({n for n, _ in named}, {"profile", "workflow-override", "index", "run", "workflow", "readiness",
                                                 "fact", "manifest"})
        for name, number in named:
            self.assertEqual(schema.load(name)["$id"], f"adlc.{name}/{number}")

    def test_every_command_the_contract_names_exists(self):
        top = cli.parser()._subparsers._group_actions[0].choices
        commands = set(re.findall(r"`adlc ([a-z]+)(?: ([a-z-]+))?", self.text))
        self.assertGreaterEqual(len(commands), 10)
        for first, second in commands:
            self.assertIn(first, top)
            sub = [a for a in top[first]._actions if isinstance(getattr(a, "choices", None), dict)]
            if sub and second:
                self.assertIn(second, sub[0].choices, f"adlc {first} {second}")


class ReaderQuestions(FixtureCase):
    def setUp(self):
        super().setUp()
        subprocess.run(["git", "init", "-q", self.path("services", "desk")], check=True)
        self.write(RECORD, "# US-901 review\n")

    def index(self):
        self.ok("index", "build")
        with open(self.path(".adlc", "local", "index.json")) as f:
            return json.load(f)

    def test_a_link_by_id_registers_the_board_and_the_capabilities_come_from_the_index_file(self):
        index = self.index()
        self.assertEqual(index["schema"], "adlc.index/1")
        entry = index["ids"]["FR-101"]
        self.assertTrue(os.path.isfile(self.path("wiki", entry["page"])))
        self.assertIn(f"### {entry['section']}\n", self.read("wiki/" + entry["page"]))
        self.assertEqual(self.json("index", "resolve", "FR-101")[1]["section"], entry["section"])
        self.assertEqual([r["id"] for r in self.json("index", "register", "stories")[1]["rows"]], index["registers"]["stories"])
        board = {s: [c["id"] for c in cards] for s, cards in self.json("index", "board")[1]["epics"][0]["columns"].items()}
        from_file = {}
        for sid in index["registers"]["stories"]:
            e = index["ids"][sid]
            if e["epic"] == "EPIC-901" and not e.get("archived"):
                from_file.setdefault(e["status"], []).append(sid)
        self.assertEqual(board, from_file)
        self.assertEqual([c["title"] for c in self.json("index", "capabilities")[1]["capabilities"]],
                         [c["title"] for c in index["capabilities"]])

    def test_an_epic_opens_as_one_thing_with_every_services_records(self):
        index = self.index()
        self.assertEqual(index["ids"]["US-901"]["service_records"], {"desk": [RECORD]})
        self.assertTrue(os.path.isfile(self.path(RECORD)))  # relative to the vault root, not to wiki/
        code, data = self.json("index", "change", "EPIC-901")
        self.assertEqual((data["page"], [s["id"] for s in data["stories"]]), ("wiki/changes/EPIC-901/EPIC-901.md", ["US-901", "US-902"]))
        first = data["stories"][0]
        self.assertEqual((first["records"], first["service_records"]),
                         (["wiki/changes/EPIC-901/US-901/contract.md"], {"desk": [RECORD]}))
        self.assertEqual(data["stories"][1]["service_records"], {})
        out = self.ok("index", "change", "EPIC-901")
        self.assertIn(f"    desk: {RECORD}", out)
        archived = self.json("index", "change", "EPIC-900")[1]
        self.assertEqual((archived["archived"], len(archived["stories"][0]["records"])), (True, 3))
        self.assertEqual(self.adlc("index", "change", "US-901")[0], 2)

    def test_run_state_and_the_readiness_verdict_are_read_from_their_files(self):
        self.assertEqual(self.json("ready", "--epic", "EPIC-901", "--last"), (1, {"epic": "EPIC-901", "found": False}))
        self.ok("profile", "verify-gates")
        self.ok("ready", "--epic", "EPIC-901")
        self.ok("profile", "set", "services.desk.gates.unit.run", "false")  # the profile moved on; the record did not
        code, data = self.json("ready", "--epic", "EPIC-901", "--last")
        self.assertEqual((code, data["verdict"], data["date"], data["starts"]), (0, "yes", TODAY, True))
        with open(self.path(data["file"])) as f:
            self.assertEqual(schema.check(json.load(f), "readiness"), [])
        self.assertEqual(self.adlc("ready", "--epic", "EPIC-901", "--last", "--accept", "x")[0], 2)
        self.ok("profile", "set", "services.desk.gates.unit.run", "sh check.sh")
        self.ok("profile", "verify-gates")
        self.ok("run", "start", "--epic", "EPIC-901", "--story", "US-901")
        code, status = self.json("run", "status")
        with open(self.path(".adlc", "local", "runs", status["run"], "state.json")) as f:
            state = json.load(f)
        self.assertEqual((state["schema"], state["status"], state["at"]), ("adlc.run/1", status["status"], status["at"]))
        self.assertEqual(self.json("run", "list")[1]["runs"][0]["run"], status["run"])

    def test_a_fact_past_its_date_and_the_ingested_sources(self):
        self.ok("facts", "add", "--subject", "testing", "--fact", "x", "--reason", "y", "--cite", "session:s1")
        fact = self.json("facts", "list")[1]["facts"][0]
        self.assertEqual((fact["schema"], fact["recheck"]), ("adlc.fact/1", "2027-03-19"))
        os.environ["ADLC_TODAY"] = "2027-04-01"
        self.assertEqual(self.json("facts", "check")[1]["findings"][0]["findings"], ["re-check was due on 2027-03-19"])
        self.write(".raw/brief.md", "# Brief\n")
        self.assertEqual(self.json("sources", "status")[1]["sources"], [{"file": ".raw/brief.md", "state": "new", "page": None}])


if __name__ == "__main__":
    unittest.main()
