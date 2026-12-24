"""Static checks for the engineering-only capability contract."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "templates/runtime/.agents/workflow/execution.md"
VISUAL = ROOT / "templates/runtime/.agents/skills/enhance-ui/references/visual-assurance.md"


class CapabilityBoundary(unittest.TestCase):
    def test_no_infrastructure_route(self):
        text = CORE.read_text()
        self.assertIn("## Engineering capabilities and evidence", text)
        self.assertNotIn("## Resource-aware execution", text)
        self.assertNotIn("| Browser-functional |", text)
        self.assertIn("does not make those lifecycle or routing decisions", text)
        self.assertIn("does not prescribe an infrastructure execution route", text)

    def test_engineering_capabilities(self):
        text = CORE.read_text()
        for part in ("backend label never waives", "unknown impact is not nonvisual",
                     "Prefer deterministic assertions", "actual rendered observation",
                     "missing capability or required proof blocks"):
            self.assertIn(part, text)

    def test_visual_floor_and_budget(self):
        visual = VISUAL.read_text()
        for part in ("Capture AND view", "Evaluate all four contextual levels",
                     "Every required affected consumer", "never builder",
                     "no sample may stand in for required proof",
                     "Never crop, compress or sample away required"):
            self.assertIn(part, visual)
        self.assertIn("enforcement stay outside the engineering workflow", CORE.read_text())
        self.assertIn("Never bypass gates", CORE.read_text())

    def test_static_entry_points_unchanged(self):
        for name in ("documentation", "explain-code"):
            body = (ROOT / f"templates/runtime/.agents/skills/{name}/SKILL.md").read_text()
            self.assertNotIn("resource-aware-execution-v221", body)
            self.assertNotIn("new VM", body)


if __name__ == "__main__":
    unittest.main()
