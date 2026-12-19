import json
import os
import re
import unittest

from adlc import schema

SPEC = os.path.join(os.path.dirname(schema.SCHEMA_DIR), "wiki", "questions",
                    "ADLC v3 spec - the adlc folder, schemas and command.md")


def spec_examples():
    """The JSON examples of the folder specification, keyed by the schema each names."""
    with open(SPEC, encoding="utf-8") as f:
        text = f.read()
    found = {}
    for block in re.findall(r"```json\n(.*?)```", text, re.S):
        if not block.lstrip().startswith("{"):
            continue  # a fragment of a file, not a whole one
        data = json.loads(block)
        found[data["schema"].split("/")[0].split(".")[1]] = data
    return found


class Validator(unittest.TestCase):
    def errors(self, value, sch):
        return [f"{p} {m}" for p, m in schema.validate(value, sch)]

    def test_types_do_not_take_a_boolean_for_a_number(self):
        self.assertEqual(self.errors(True, {"type": "integer"}), ["(root) must be integer"])
        self.assertEqual(self.errors(3, {"type": "integer"}), [])
        self.assertEqual(self.errors(None, {"type": ["string", "null"]}), [])

    def test_required_unknown_and_nested_paths(self):
        sch = {"type": "object", "required": ["a"], "additionalProperties": False,
               "properties": {"a": {"type": "object", "properties": {"n": {"type": "integer", "minimum": 1}}},
                              "l": {"type": "array", "items": {"enum": ["x", "y"]}}}}
        self.assertEqual(self.errors({"b": 1}, sch), ["a is required", "b is not a known field"])
        self.assertEqual(self.errors({"a": {"n": 0}, "l": ["x", "z"]}, sch),
                         ["a.n must be at least 1", 'l[1] must be one of "x", "y"'])

    def test_pattern_properties_ref_any_of_and_if_then(self):
        sch = {"type": "object", "additionalProperties": False,
               "patternProperties": {"^[a-z]+$": {"$ref": "#/$defs/item"}},
               "$defs": {"item": {"type": "object", "required": ["type"],
                                  "allOf": [{"if": {"required": ["type"], "properties": {"type": {"const": "gate"}}},
                                             "then": {"required": ["who"]}}],
                                  "properties": {"when": {"anyOf": [{"type": "null"}, {"type": "string", "format": "date"}]}}}}}
        self.assertEqual(self.errors({"ok": {"type": "script"}}, sch), [])
        self.assertEqual(self.errors({"ok": {"type": "gate"}, "Bad": {}}, sch),
                         ["ok.who is required", "Bad is not a known field"])
        self.assertEqual(self.errors({"ok": {"type": "x", "when": "2026-02-30"}}, sch), ["ok.when must be a date"])
        self.assertEqual(self.errors({"ok": {"type": "x", "when": None}}, sch), [])

    def test_a_keyword_the_validator_does_not_know_is_an_error_not_a_skipped_check(self):
        with self.assertRaises(ValueError):
            schema.validate({}, {"type": "object", "minProperties": 1})


class ShippedSchemas(unittest.TestCase):
    def test_every_schema_loads_and_uses_only_supported_keywords(self):
        def walk(node):
            if isinstance(node, dict):
                for key, value in node.items():
                    if key in ("properties", "patternProperties", "$defs"):
                        for sub in value.values():
                            self.assertFalse(set(sub) - schema.KNOWN, sub)
                            walk(sub)
                    elif isinstance(value, (dict, list)):
                        walk(value)
            elif isinstance(node, list):
                for item in node:
                    walk(item)
        for name in schema.NAMES:
            sch = schema.load(name)
            self.assertEqual(sch["$id"], f"adlc.{name}/1")
            self.assertFalse(set(sch) - schema.KNOWN)
            walk(sch)

    def test_the_specification_examples_fit_their_schemas(self):
        examples = spec_examples()
        self.assertEqual(sorted(examples), ["fact", "index", "profile", "readiness", "run"])
        for name, data in examples.items():
            if name == "profile":  # the example names a placeholder service
                data["services"] = {"web": data["services"].pop("<service>")}
            self.assertEqual(schema.check(data, name), [], name)

    def test_the_workflow_example_of_the_workflows_specification_fits(self):
        wf = {"schema": "adlc.workflow/1", "id": "delivery", "version": "1.0.0",
              "description": "One story from contract to commit",
              "applies": {"phase": ["design", "iteration"], "autonomy": ["delegated", "rewired", "orchestrated"]},
              "inputs": {"epic": {"type": "string", "required": True}, "story": {"type": "string", "required": True}},
              "steps": [
                  {"id": "open", "type": "script", "run": "adlc run record open --story {{inputs.story}}"},
                  {"id": "census", "type": "worker", "worker": "census", "if": "story.scope == 'unmeasured'", "produces": ["census.md"]},
                  {"id": "contract-gate", "type": "gate", "who": "{{profile.review.contract}}", "options": ["approve", "reject"], "on_reject": "retry"},
                  {"id": "build", "type": "fan-out", "over": "story.services",
                   "steps": [{"id": "build-one", "type": "worker", "worker": "builder"}]}]}
        self.assertEqual(schema.check(wf, "workflow"), [])
        wf["steps"][2].pop("who")
        wf["steps"][3]["steps"][0]["skill"] = "x"
        wf["steps"].append({"id": "x", "type": "loop"})
        errors = [f"{p} {m}" for p, m in schema.check(wf, "workflow")]
        self.assertIn("steps[2].who is required", errors)
        self.assertIn("steps[3].steps[0].skill is not a known field", errors)
        self.assertTrue(any(e.startswith("steps[4].type must be one of") for e in errors))

    def test_fact_citations_are_checked_by_type(self):
        fact = {"schema": "adlc.fact/1", "id": "f-0001", "subject": "testing", "fact": "x", "reason": "y",
                "citations": [{"type": "file", "path": "a.ts", "lines": [3, 9]}, {"type": "page", "page": "Borrow a book"},
                              {"type": "session", "ref": "s1"}],
                "stored": "2026-12-19", "recheck": "2027-03-19", "scope": "service:desk"}
        self.assertEqual(schema.check(fact, "fact"), [])
        fact["citations"] = [{"type": "file"}, {"type": "page", "page": "P", "lines": [1, 2]}, {"type": "url", "href": "x"}]
        errors = [f"{p} {m}" for p, m in schema.check(fact, "fact")]
        self.assertIn("citations[0].path is required", errors)
        self.assertIn("citations[1].lines is not a known field", errors)
        self.assertTrue(any(e.startswith("citations[2].type must be one of") for e in errors))


if __name__ == "__main__":
    unittest.main()
