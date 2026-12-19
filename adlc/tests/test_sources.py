"""Sources, an older vault as a source, and the discovery workflow walked to its end.
The older vault is the 1.3-layout fixture `evals/_fixtures/ba-checkout`."""
import json
import os
import shutil
import tempfile
import unittest

from adlc import schema
from adlc.tests.helpers import TODAY, VaultCase

OLD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                   "evals", "_fixtures", "ba-checkout")
WHO = "the product owner"
CAPABILITY = """---
type: capability
title: "{title}"
status: planned
---

# {title}

## Purpose

A shopper pays for a basket.

## Plan and status

Planned.

## Requirements

{requirements}"""
REQ = "### {id} {title}\n\nThe system MUST {text}.\n\n- status: specified\n\n"


def capability(title, *reqs):
    return CAPABILITY.format(title=title, requirements="".join(REQ.format(id=i, title=t, text=x) for i, t, x in reqs))


class Sources(VaultCase):
    def setUp(self):
        super().setUp()
        self.write(".raw/statement of work.md", "# Statement of work\n\nA single page checkout.\n")
        self.write(".raw/notes/workshop.md", "# Workshop\n")
        self.write(".raw/.DS_Store", "x")

    def test_status_says_what_is_new_and_pending_exits_1(self):
        code, data = self.json("sources", "status")
        self.assertEqual((code, data["pending"]), (0, [".raw/notes/workshop.md", ".raw/statement of work.md"]))
        self.assertEqual(self.adlc("sources", "status", "--pending")[0], 1)

    def test_record_writes_the_manifest_and_the_page_and_a_changed_file_is_pending_again(self):
        self.write("wiki/sources/statement-of-work.md", "---\ntype: source\ntitle: \"Statement of work\"\n---\n\n# Statement of work\n")
        code, data = self.json("sources", "record", ".raw/statement of work.md", "--page", "statement-of-work")
        self.assertEqual((code, data["page"]), (0, "sources/statement-of-work.md"))
        with open(self.path(".adlc", "local", "manifest.json")) as f:
            manifest = json.load(f)
        self.assertEqual(schema.check(manifest, "manifest"), [])
        self.assertEqual(manifest["sources"][".raw/statement of work.md"],
                         {"hash": data["hash"], "page": "sources/statement-of-work.md", "ingested": TODAY})
        page = open(self.path("wiki/sources/statement-of-work.md")).read()
        self.assertIn(f'source_file: ".raw/statement of work.md"\nsource_hash: {data["hash"]}\n---', page)
        states = {s["file"]: s["state"] for s in self.json("sources", "status")[1]["sources"]}
        self.assertEqual(states, {".raw/notes/workshop.md": "new", ".raw/statement of work.md": "ingested"})
        self.write(".raw/statement of work.md", "# Statement of work\n\nChanged.\n")
        self.assertEqual(self.json("sources", "status")[1]["pending"], [".raw/notes/workshop.md", ".raw/statement of work.md"])
        os.remove(self.path(".raw", "statement of work.md"))
        states = {s["file"]: s["state"] for s in self.json("sources", "status")[1]["sources"]}
        self.assertEqual(states[".raw/statement of work.md"], "gone")

    def test_record_refuses_a_file_outside_raw_and_a_page_outside_sources(self):
        self.write("wiki/sources/sow.md", "# SOW\n")
        self.write("wiki/product/prd.md", "# PRD\n")
        for argv in ((".raw/missing.md", "--page", "sow"), ("wiki/product/prd.md", "--page", "sow"),
                     (".raw/notes/workshop.md", "--page", "product/prd"), (".raw/notes/workshop.md", "--page", "nope")):
            self.assertEqual(self.adlc("sources", "record", *argv)[0], 2, argv)

    def test_a_second_operator_rebuilds_the_manifest_from_the_source_pages(self):
        self.write("wiki/sources/sow.md", "---\ntype: source\ncreated: 2026-12-01\n---\n\n# SOW\n")
        self.write("wiki/sources/a-web-page.md", "---\ntype: source\nurl: \"https://example.org/x\"\n---\n\n# Web\n")
        self.ok("sources", "record", ".raw/statement of work.md", "--page", "sow")
        os.remove(self.path(".adlc", "local", "manifest.json"))
        self.assertEqual(len(self.json("sources", "status")[1]["pending"]), 2)
        code, data = self.json("sources", "rebuild")
        self.assertEqual((data["recorded"], data["skipped"]), (1, ["sources/a-web-page.md"]))
        self.assertEqual(self.json("sources", "status")[1]["pending"], [".raw/notes/workshop.md"])


class OldVault(VaultCase):
    def test_the_inventory_lists_every_page_with_an_id_by_kind(self):
        code, data = self.json("sources", "vault", OLD)
        self.assertEqual(data["counts"], {"requirement": 3, "story": 2})
        self.assertEqual([(p["id"], p["kind"], p["title"]) for p in data["pages"]][:3],
                         [("FR-101", "requirement", "Single page checkout"), ("FR-102", "requirement", "Guest checkout"),
                          ("NFR-201", "requirement", "Checkout loads in under 2 seconds")])
        self.assertEqual(len(self.json("sources", "vault", OLD, "--kind", "story")[1]["pages"]), 2)
        self.assertEqual(self.adlc("sources", "vault", self.root)[0], 2)
        self.assertEqual(self.adlc("sources", "vault", self.path("nowhere"))[0], 2)

    def test_missing_names_each_requirement_id_not_carried_over_until_it_is_written_or_dropped(self):
        code, data = self.json("sources", "vault", OLD, "--missing")
        self.assertEqual((code, data["missing"]), (1, ["FR-101", "FR-102", "NFR-201"]))
        self.write("wiki/capabilities/Pay for a basket.md", capability("Pay for a basket", ("FR-101", "Single page checkout", "show one page")))
        self.assertEqual(self.json("sources", "vault", OLD, "--missing")[1]["missing"], ["FR-102", "NFR-201"])
        self.ok("sources", "drop", "NFR-201", "--why", "the target moved to the platform team", "--by", WHO)
        code, data = self.json("sources", "vault", OLD, "--missing")
        self.assertEqual((code, data["missing"], data["dropped"]), (1, ["FR-102"], ["NFR-201"]))
        self.assertEqual(self.adlc("sources", "drop", "US-301", "--why", "x", "--by", WHO)[0], 2)


class Discovery(VaultCase):
    """The discovery workflow, with the test standing in for the skills."""

    def setUp(self):
        super().setUp()
        self._old = tempfile.TemporaryDirectory()
        self.old = os.path.join(os.path.realpath(self._old.name), "old vault")  # a space in the path, on purpose
        shutil.copytree(OLD, self.old)
        self.addCleanup(self._old.cleanup)
        self.write(".raw/brief.md", "# Brief\n")
        self.ok("profile", "set", "phase", "discovery", "autonomy", "delegated")

    def step(self, *argv):
        code, out, err = self.adlc("run", *argv, "--json")
        return code, json.loads(out)

    def keys(self, data):
        return [d["key"] for d in data["ready"]]

    def to_draft(self):
        code, _, err = self.adlc("run", "start", "--input", f"old_vault={self.old}")
        self.assertEqual(code, 0, err)
        self.step("exec", "baseline")
        self.write("wiki/sources/brief.md", "---\ntype: source\n---\n\n# Brief\n")
        self.ok("sources", "record", ".raw/brief.md", "--page", "brief")
        self.step("record", "ingest")
        self.step("exec", "sources-recorded")
        self.write("wiki/product/prd.md", "---\ntype: product\n---\n\n# Shop\n\n## Purpose\n\nA shopper pays.\n")
        self.step("record", "product")
        return self.step("record", "capabilities-draft", "--set", 'capabilities=["Pay for a basket", "Check out as a guest"]')

    def write_capabilities(self):
        self.write("wiki/capabilities/Pay for a basket.md", capability(
            "Pay for a basket", ("FR-101", "Single page checkout", "take payment on one page"),
            ("NFR-201", "Checkout loads in under 2 seconds", "show the page within 2 seconds")))
        self.write("wiki/capabilities/Check out as a guest.md", capability(
            "Check out as a guest", ("FR-102", "Guest checkout", "let a shopper pay without an account")))

    def test_discovery_ends_with_an_approved_list_pages_that_keep_their_ids_and_a_clean_index(self):
        code, data = self.to_draft()
        self.assertEqual(self.keys(data), ["capabilities-untouched"])
        code, data = self.step("exec", "capabilities-untouched")
        self.assertEqual((data["status"], self.keys(data)), ("paused", ["capabilities-gate"]))
        code, data = self.step("gate", "capabilities-gate", "approve", "--by", WHO)
        self.assertEqual(self.keys(data), ["capability-page[Pay for a basket]", "capability-page[Check out as a guest]"])
        self.assertEqual(data["ready"][0]["produces"], ["wiki/capabilities/Pay for a basket.md"])
        self.assertEqual(self.step("record", "capability-page[1]")[1]["recorded"], False)  # the page is not there yet
        self.write_capabilities()
        self.step("record", "capability-page[1]")
        code, data = self.step("record", "capability-page[2]")
        self.assertEqual(self.keys(data), ["capabilities-match"])
        self.assertEqual(self.keys(self.step("exec", "capabilities-match")[1]), ["ids-kept"])
        code, data = self.step("exec", "ids-kept")
        self.assertEqual(self.keys(data), ["backlog"])  # no service is described: the architecture fan-out is skipped
        base = self.json("index", "resolve", "FR-101")[1]["base"]
        self.write("wiki/changes/EPIC-001/EPIC-001.md", "---\ntype: epic\nid: EPIC-001\nstatus: planned\n---\n\n# EPIC-001 Pay on one page\n\n## Stories\n\n- [[US-301]]\n\n## Gates\n")
        self.write("wiki/changes/EPIC-001/US-301/US-301.md", "---\ntype: story\nid: US-301\nepic: EPIC-001\nstatus: planned\n---\n\n"
                   f"# US-301 Pay on one page\n\n## Acceptance\n\n- A shopper pays on one page.\n\n## Requirement changes\n\n### IMPLEMENTED FR-101 in [[Pay for a basket]]\n\nbase: {base}\n")
        self.step("record", "backlog")
        for gate in ("backlog-fits", "index-clean", "links-resolve", "commercial-check"):
            code, data = self.step("exec", gate)
            self.assertEqual((code, data["exit_code"]), (0, 0), gate)
        # a story that carries a blocking question stops the run until the question is answered
        story = self.path("wiki/changes/EPIC-001/US-301/US-301.md")
        with open(story, "a", encoding="utf-8") as f:
            f.write("\n## Open\n\n- Blocking: may a guest pay by invoice? Answer: the shop owner.\n- The page title is not agreed; the designer answers.\n")
        code, data = self.step("exec", "questions-answered")
        self.assertEqual((code, data["status"], data["at"]), (1, "failed", "questions-answered"))
        with open(story, encoding="utf-8") as f:
            text = f.read()
        self.write("wiki/changes/EPIC-001/US-301/US-301.md", text.replace("- Blocking: may a guest pay by invoice? Answer: the shop owner.\n", ""))
        self.step("resume")
        code, data = self.step("exec", "questions-answered")
        self.assertEqual((code, data["exit_code"]), (0, 0))
        self.assertEqual((data["status"], self.keys(data)), ("paused", ["backlog-gate"]))
        code, data = self.step("gate", "backlog-gate", "approve", "--by", WHO)
        self.assertEqual(data["status"], "completed")
        code, built = self.json("index", "build")
        self.assertEqual((code, built["problems"], built["counts"]["requirements"]), (0, [], 3))
        self.assertEqual(self.json("sources", "vault", self.old, "--missing")[1]["missing"], [])
        self.assertEqual(self.json("lint", "--only", "links")[0], 0)

    def test_a_services_architecture_is_put_to_the_operator_and_a_rejection_returns_to_it(self):
        os.makedirs(self.path("services", "till"))
        self.ok("profile", "set", "services.till", '{"path": "services/till", "layers": ["unit"], "gates": {"unit": {"run": "true"}}}')
        self.to_draft()
        self.step("exec", "capabilities-untouched")
        self.step("gate", "capabilities-gate", "approve", "--by", WHO)
        self.write_capabilities()
        self.step("record", "capability-page[1]")
        self.step("record", "capability-page[2]")
        self.step("exec", "capabilities-match")
        code, data = self.step("exec", "ids-kept")
        self.assertEqual(self.keys(data), ["service-architecture[till]"])
        code, data = self.step("record", "service-architecture[till]")
        self.assertEqual((data["status"], self.keys(data)), ("paused", ["architecture-gate"]))
        code, data = self.step("gate", "architecture-gate", "reject", "--by", WHO)
        self.assertEqual((data["status"], self.keys(data)), ("running", ["service-architecture[till]"]))
        self.step("record", "service-architecture[till]")
        code, data = self.step("gate", "architecture-gate", "approve", "--by", WHO)
        self.assertEqual(self.keys(data), ["backlog"])

    def test_a_capability_page_written_before_the_approval_stops_the_run(self):
        self.to_draft()
        self.write_capabilities()
        code, data = self.step("exec", "capabilities-untouched")
        self.assertEqual((code, data["status"], data["at"]), (1, "failed", "capabilities-untouched"))
        tail = "\n".join(self.step("status")[1]["steps"][5].get("why", "").splitlines())
        self.assertIn("fail", tail)
        os.remove(self.path("wiki/capabilities/Pay for a basket.md"))
        os.remove(self.path("wiki/capabilities/Check out as a guest.md"))
        code, data = self.step("resume")
        self.assertEqual(self.keys(self.step("exec", "capabilities-untouched")[1]), ["capabilities-gate"])

    def test_a_page_that_is_not_on_the_approved_list_and_a_lost_id_each_stop_the_run(self):
        self.to_draft()
        self.step("exec", "capabilities-untouched")
        self.step("gate", "capabilities-gate", "approve", "--by", WHO)
        self.write_capabilities()
        self.write("wiki/capabilities/Track an order.md", capability("Track an order", ("FR-103", "Order status", "show the status")))
        self.step("record", "capability-page[1]")
        self.step("record", "capability-page[2]")
        code, data = self.step("exec", "capabilities-match")
        self.assertEqual((data["status"], data["at"]), ("failed", "capabilities-match"))
        os.remove(self.path("wiki/capabilities/Track an order.md"))
        self.write("wiki/capabilities/Check out as a guest.md", capability("Check out as a guest", ("FR-110", "Guest checkout", "let a shopper pay")))
        self.step("resume")
        self.step("exec", "capabilities-match")
        code, data = self.step("exec", "ids-kept")   # FR-102 was renumbered on the way over
        self.assertEqual((data["status"], data["at"]), ("failed", "ids-kept"))
        self.ok("sources", "drop", "FR-102", "--why", "replaced by FR-110", "--by", WHO)
        self.step("resume")
        self.assertEqual(self.keys(self.step("exec", "ids-kept")[1]), ["backlog"])

    def test_a_source_left_unrecorded_sends_the_run_back_to_ingest(self):
        self.ok("run", "start")
        self.step("exec", "baseline")
        self.step("record", "ingest")
        code, data = self.step("exec", "sources-recorded")
        self.assertEqual((data["status"], self.keys(data), data["exit_code"]), ("running", ["ingest"], 1))

    def test_without_an_older_vault_the_ids_gate_is_skipped(self):
        self.ok("run", "start")
        state = self.step("status")[1]
        self.assertEqual(state["inputs"], {})
        self.ok("run", "abort", "--by", WHO)
        self.assertEqual(self.adlc("run", "start", "--input", "old_vault=3")[0], 0)  # a path is text


if __name__ == "__main__":
    unittest.main()
