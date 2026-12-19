import unittest

from adlc import expr

CTX = {"story": {"scope": "unmeasured", "ui": True, "services": ["desk"], "risk": "high"},
       "profile": {"design": None, "review": {"contract": "operator"}, "services": {"desk": {}}},
       "service": {"name": "desk", "layers": ["unit"], "runnable": False},
       "steps": {"review": {"verdict": "approved", "plan_impact": [False, True]}, "capabilities-draft": {"n": 3}}}


class Evaluate(unittest.TestCase):
    def test_the_conditions_the_shipped_workflows_use(self):
        for text, want in (("story.scope == 'unmeasured'", True), ("story.scope != 'unmeasured'", False),
                           ("story.ui and profile.design", False), ("story.ui or profile.design", True),
                           ("'e2e' in service.layers", False), ("'unit' in service.layers", True),
                           ("'e2e' not in service.layers", True), ("service.runnable", False), ("not service.runnable", True),
                           ("true in steps.review.plan_impact", True), ("story.risk == 'high'", True),
                           ("profile.services", True), ("'desk' in profile.services", True),
                           ("steps.capabilities-draft.n == 3", True), ("inputs.broad", False),
                           ("not (story.ui and profile.design) and story.scope == \"unmeasured\"", True),
                           ("story.missing.deeper == null", True), ("'x' in story.missing", False)):
            self.assertEqual(bool(expr.evaluate(text, CTX)), want, text)
        self.assertEqual(expr.evaluate("steps.review.verdict", CTX), "approved")

    def test_a_condition_that_does_not_parse_is_an_error(self):
        for text in ("story.scope ==", "a b", "a = b", "(a", "a and", "== 'x'", "a in", "'unclosed"):
            with self.assertRaises(expr.ExprError, msg=text):
                expr.check(text)

    def test_fill_replaces_paths_and_refuses_a_hole(self):
        self.assertEqual(expr.fill("adlc x --service {{service.name}} {{ profile.review.contract }}", CTX),
                         "adlc x --service desk operator")
        self.assertEqual(expr.fill("no templates", CTX), "no templates")
        for text in ("{{inputs.story}}", "{{service.layers}}", "{{profile.design}}"):
            with self.assertRaises(expr.ExprError, msg=text):
                expr.fill(text, CTX)


if __name__ == "__main__":
    unittest.main()
