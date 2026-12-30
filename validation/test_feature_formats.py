"""Static regression checks for concise review templates and approval policy."""
import json
import re
import unittest
from pathlib import Path
from test_checkpoint import FIELDS

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "templates/runtime/.agents"
FEATURE = RUNTIME / "skills/implement-feature"
TEMPLATES = FEATURE / "references/task-templates"
GOVERNANCE = RUNTIME / "workflow/governance.md"


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8")


def headings(body):
    return re.findall(r"^## (.+)$", body, re.M)


class ReviewTemplates(unittest.TestCase):
    def test_intent(self):
        body = template("intent.md")
        self.assertEqual(headings(body), ["Problem", "Proposed outcome", "Affected users and systems",
                                         "Constraints", "Open questions"])
        self.assertIn("Source", body)
        self.assertIn("Draft for review", body)

    def test_spec(self):
        body = template("spec.md")
        self.assertIn("Link to approved intent.md", body)
        self.assertEqual(headings(body), ["Concerns and decisions", "Requirements and design",
                                         "Acceptance criteria"])
        self.assertIn("AC-01", body)

    def test_plans(self):
        for name in ("plan-quick.md", "plan.md"):
            with self.subTest(name=name):
                body = template(name)
                self.assertEqual(headings(body), ["Files that change", "Order of work", "Risks", "Proof",
                                                 "Results (when work runs)"])
                for field in ("SL-01", "AC-01", "Approval scope", "independent review"):
                    self.assertIn(field, body)

    def test_no_template_bookkeeping(self):
        for path in TEMPLATES.glob("*"):
            with self.subTest(path=path):
                self.assertIsNone(re.search(r"sha-?256|digest|revision|invalidat|plan-contract|dependency hash",
                                            path.read_text(), re.I))

    def test_mode_and_resume_contract(self):
        state = json.loads(template("state.json"))
        self.assertEqual(set(state), FIELDS)
        self.assertEqual(state["current_stage"], "plan")
        self.assertLessEqual(len(template("state.json").splitlines()), 30)
        skill = (FEATURE / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(skill.count("One plan confirmation (Stop 1)"), 2)
        self.assertIn("Confirm intent before writing spec", skill)

    def test_ordered_rules_and_permission_separation(self):
        s = GOVERNANCE.read_text()
        block = s.split("## Proportional work and ordered approval rules")[1].split("## Opt-in")[0]
        self.assertLess(block.index("1. **Approval given in advance wins"),
                        block.index("2. **Small edits"))
        self.assertLess(block.index("2. **Small edits"), block.index("3. **Ask again"))
        for needle in ("stop at the first applicable rule", "six plans", "/api/product-onboarding/",
                       "acceptance criterion", "response field's type", "cannot block work by itself",
                       "never automatically marks dependent tickets stale",
                       "separate approval for each commit, push, PR/MR", "merge and deploy",
                       "Advance approval for documentation edits cannot authorize"):
            self.assertIn(needle, block)

    def test_shared_rule_references(self):
        for skill in ("implement-feature", "fix-bug", "refactor-code", "enhance-ui",
                      "documentation", "on-boarding"):
            with self.subTest(skill=skill):
                body = (RUNTIME / "skills" / skill / "SKILL.md").read_text()
                self.assertIn("#proportional-work-and-ordered-approval-rules", body)
        for name in ("execution-monitoring", "verification", "project-knowledge"):
            self.assertIn("#proportional-work-and-ordered-approval-rules",
                          (RUNTIME / "workflow" / (name + ".md")).read_text())

    def test_actual_safety_floors_unchanged(self):
        for word in ("Stop 1", "Stop 2", "Stop 3", "independent review", "No application code/test/config edits"):
            self.assertIn(word, GOVERNANCE.read_text())
        verify = (RUNTIME / "workflow/verification.md").read_text()
        self.assertIn("Do not skip, delete, quarantine", verify)
        self.assertIn("Missing independence or required check blocks readiness", verify)
