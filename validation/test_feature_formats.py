"""Static checks for the distributed review templates. Run from the kit root."""
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FEATURE = ROOT / "templates/runtime/.agents/skills/implement-feature"
TEMPLATES = FEATURE / "references/task-templates"


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8")


def headings(body):
    return re.findall(r"^## (.+)$", body, re.M)


def contract(body):
    start = "<!-- PLAN-CONTRACT-START -->\n"
    end = "<!-- PLAN-CONTRACT-END -->"
    assert body.startswith(start) and body.count(start) == body.count(end) == 1
    return body[len(start):].split(end, 1)


class ReviewTemplates(unittest.TestCase):
    def test_intent(self):
        body = template("intent.md")
        self.assertEqual(headings(body), ["Problem", "Proposed outcome", "Affected users and systems",
                                         "Constraints", "Open questions"])
        self.assertIn("Source", body)
        self.assertIn("Draft for review", body)

    def test_spec(self):
        body = template("spec.md")
        self.assertIn("Approved intent revision", body)
        self.assertEqual(headings(body), ["Concerns and decisions", "Requirements and design",
                                         "Acceptance criteria"])
        self.assertIn("AC-01", body)

    def test_plans(self):
        for name in ("plan-quick.md", "plan.md"):
            with self.subTest(name=name):
                plan, journal = contract(template(name))
                self.assertEqual(headings(plan), ["Files that change", "Order of work", "Risks", "Proof"])
                for field in ("Revision 1", "SL-01", "AC-01", "Approval scope", "independent review"):
                    self.assertIn(field, plan)
                self.assertIn("## Part B", journal)
                self.assertIn("### Visual verification", journal)

    def test_journal_is_outside_approval(self):
        for name in ("plan-quick.md", "plan.md"):
            original = template(name)
            def identity(body):
                return hashlib.sha256(contract(body)[0].encode()).digest()
            self.assertEqual(identity(original), identity(original + "\nNew checkpoint\n"))
            self.assertNotEqual(identity(original), identity(original.replace("SL-01", "SL-02")))

    def test_mode_and_resume_contract(self):
        state = json.loads(template("state.json"))
        self.assertEqual(state["schema_version"], 2)
        self.assertEqual(state["stage"], "plan")
        self.assertLessEqual(len(template("state.json").splitlines()), 30)
        self.assertFalse({"monitoring", "stages", "history", "checks"} & set(state))
        skill = (FEATURE / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(skill.count("One plan confirmation (Stop 1)"), 2)
        self.assertIn("Confirm intent before writing spec", skill)
        self.assertIn("existing file layout", skill)


if __name__ == "__main__":
    unittest.main()
