"""Static integration tests for preferred optional source investigation."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "templates/runtime/.agents"
DEV = RUNTIME / "workflow/development-tools.md"


class GraphInvestigation(unittest.TestCase):
    def test_optional_tool_not_registry(self):
        setup = (ROOT / "setup/tools.md").read_text()
        self.assertIn("existing `source-discovery` tool capability", setup)
        self.assertIn("No vendor-wide skill install", setup)
        self.assertIn("Stop 0", setup)
        self.assertNotIn("source-discovery", json.loads((RUNTIME / "providers.json").read_text())["candidates"])

    def test_query_and_fallback(self):
        text = DEV.read_text()
        for clause in ("Direct search is appropriate", "unless explicit project policy requires",
                       "no-match is not proof of absence", "verify all graph edges",
                       "HEAD match alone is insufficient", "actual current Git",
                       "Avoid loading full graph JSON", "do not automatically rebuild"):
            self.assertIn(clause, text)

    def test_privacy_and_persistence(self):
        setup = (ROOT / "setup/tools.md").read_text()
        for clause in ("code-only AST extraction", "explicitly approved source paths/types",
                       "exclude secrets/credentials", "documents, PDFs and images",
                       "dirty/untracked content identity", "ephemeral hosts verify durable access",
                       "Do not commit graph artifacts"):
            self.assertIn(clause, setup)
        self.assertIn("no semantic backend or hooks", DEV.read_text())

    def test_read_only_and_visual_floor(self):
        for name in ("documentation", "explain-code"):
            body = (RUNTIME / "skills" / name / "SKILL.md").read_text()
            self.assertIn("development-tools.md#b-graph-assisted-code-discovery", body)
            self.assertIn("No index generation/refresh", body)
        self.assertIn("actual contextual visual checks remain mandatory", DEV.read_text())
        self.assertIn("development-tools.md#b-graph-assisted-code-discovery",
                      (RUNTIME / "workflow/execution.md").read_text())


if __name__ == "__main__":
    unittest.main()
