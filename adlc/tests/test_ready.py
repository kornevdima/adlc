import json
import os
import unittest

from adlc import schema
from adlc.tests.helpers import TODAY, VaultCase


class Ready(VaultCase):
    def fields(self, data, blocks=None):
        return [g["field"] for g in data["gaps"] if blocks is None or g["blocks"] is blocks]

    def test_an_empty_profile_is_a_no_that_names_each_gap(self):
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual((code, data["verdict"], data["starts"]), (1, "no", False))
        self.assertEqual(self.fields(data, True),
                         ["phase", "autonomy", "risk.tier", "discovery.owner", "access.local", "workspace.ports",
                          "review.contract", "review.commit", "stop.conditions", "stop.how", "stop.tell", "services"])
        for gap in data["gaps"]:
            self.assertTrue(gap["why"] and gap["owner"])
        with open(self.path(".adlc", "local", "readiness", f"{TODAY}-EPIC-901.json")) as f:
            record = json.load(f)
        self.assertEqual(schema.check(record, "readiness"), [])
        self.assertEqual(record["verdict"], "no")

    def test_a_gate_command_that_was_never_run_is_a_no(self):
        self.fill()
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual((code, data["verdict"]), (1, "no"))
        self.assertEqual(self.fields(data, True), ["services.desk.gates.unit.verified"])
        self.assertEqual(data["gaps"][0]["why"], "the command was never run")

    def test_a_full_profile_with_verified_gates_is_a_yes(self):
        self.fill()
        self.ok("profile", "verify-gates")
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual((code, data["verdict"], data["gaps"], data["starts"]), (0, "yes", [], True))
        self.assertEqual(data["line"], f"Readiness {TODAY}: yes")

    def test_a_gap_that_does_not_block_is_a_yes_if_and_starts_only_when_accepted(self):
        self.fill()
        self.ok("profile", "verify-gates")
        self.ok("profile", "set", "--unset", "discovery.baseline")
        self.ok("profile", "set", "access.staging", '{"write": "none"}')
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual((code, data["verdict"], data["accepted_by"], data["starts"]), (1, "yes-if", None, False))
        self.assertEqual(self.fields(data, False), ["discovery.baseline", "access.staging.read"])
        code, data = self.json("ready", "--epic", "EPIC-901", "--accept", "the head librarian")
        self.assertEqual((code, data["accepted_by"], data["accepted_on"], data["starts"]),
                         (0, "the head librarian", TODAY, True))
        self.assertEqual(data["line"], f"Readiness {TODAY}: yes-if, 2 gap(s), accepted by the head librarian")

    def test_a_no_cannot_be_accepted(self):
        code, out, _ = self.adlc("ready", "--epic", "EPIC-901", "--accept", "anyone")
        self.assertEqual(code, 1)
        self.assertIn("a `no` is not accepted", out)
        with open(self.path(".adlc", "local", "readiness", f"{TODAY}-EPIC-901.json")) as f:
            self.assertIsNone(json.load(f)["accepted_by"])

    def test_service_gaps_missing_folder_layers_and_a_layer_without_its_command(self):
        self.fill()
        self.ok("profile", "set",
                "services.loans", '{"path": "services/loans", "layers": ["unit", "e2e"], "gates": {"unit": {"run": "true"}}}',
                "services.cards", '{"path": "services/cards"}')
        os.makedirs(self.path("services", "cards"))
        self.ok("profile", "verify-gates", "--service", "desk")
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual(self.fields(data, True),
                         ["services.cards.layers", "services.cards.gates", "services.loans.path",
                          "services.loans.gates.e2e", "services.loans.gates.unit.verified"])

    def test_only_the_services_the_epic_touches_are_checked_and_an_unknown_one_blocks(self):
        self.fill()
        self.ok("profile", "set", "services.loans", '{"path": "services/loans"}')
        self.ok("profile", "verify-gates", "--service", "desk")
        code, data = self.json("ready", "--epic", "EPIC-901", "--services", "desk")
        self.assertEqual((code, data["verdict"], data["services"]), (0, "yes", ["desk"]))
        code, data = self.json("ready", "--epic", "EPIC-901", "--services", "desk,returns")
        self.assertEqual((data["verdict"], self.fields(data, True)), ("no", ["services.returns"]))

    def test_a_gate_run_long_ago_is_an_open_gap(self):
        self.fill()
        self.ok("profile", "verify-gates")
        os.environ["ADLC_TODAY"] = "2027-06-01"
        code, data = self.json("ready", "--epic", "EPIC-901")
        self.assertEqual(data["verdict"], "yes-if")
        self.assertEqual(data["gaps"][0]["why"], f"last run 164 days ago, on {TODAY}")

    def test_bad_input(self):
        self.assertEqual(self.adlc("ready", "--epic", "../x")[0], 2)
        self.assertEqual(self.adlc("ready")[0], 2)
        self.write(".adlc/profile.json", json.dumps({"schema": "adlc.profile/1", "project": "library", "phase": "soon"}))
        code, _, err = self.adlc("ready", "--epic", "EPIC-901")
        self.assertEqual(code, 2)
        self.assertIn("does not validate", err)


if __name__ == "__main__":
    unittest.main()
