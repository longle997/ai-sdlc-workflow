"""Static integration checks; do not claim live host token savings."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "templates/runtime/.agents"
CORE = RUNTIME / "workflow/execution.md"
VISUAL = RUNTIME / "skills/enhance-ui/references/visual-assurance.md"


class ResourcePolicyTest(unittest.TestCase):
    def test_routes_and_safety(self):
        text = CORE.read_text()
        for required in ("| Static |", "| Terminal |", "| Browser-functional |", "| Visual |",
                         "Unknown is not nonvisual", "No unauthorized host/model switch",
                         "Independent reviewer must still directly inspect", "no automatic"):
            self.assertIn(required.lower(), text.lower())

    def test_visual_evidence_floor(self):
        text = VISUAL.read_text()
        for required in ("#resource-aware-execution-v221", "Capture AND view",
                         "Evaluate all four contextual levels", "Every required affected consumer",
                         "never builder", "no sample may stand in for required proof"):
            self.assertIn(required, text)

    def test_wired_to_normal_workflows(self):
        for name in ("implement-feature", "refactor-code", "fix-bug", "enhance-ui"):
            self.assertIn("../../workflow/execution.md", (RUNTIME / "skills" / name / "SKILL.md").read_text())
        for name in ("documentation", "explain-code"):
            self.assertIn("execution.md#resource-aware-execution-v221",
                          (RUNTIME / "skills" / name / "SKILL.md").read_text())

    def test_resume_and_cost(self):
        text = CORE.read_text()
        for required in ("cannot be safely observed/enforced", "next safe checkpoint",
                         "No automatic budget increase", "resetting a task-wide budget on resume",
                         "cannot guarantee billing cutoffs", "Never bypass gates"):
            self.assertIn(required, text)


if __name__ == "__main__":
    unittest.main()
