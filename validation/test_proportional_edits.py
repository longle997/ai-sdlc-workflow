"""Offline rehearsal of the three documented edit decisions, not a live agent test.

Apply the selected policy decisions to disposable records and inspect actual file
effects. No external action or runtime approval classifier is introduced.
"""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

from test_checkpoint import CLI, REF


class ProportionalEdits(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.plans = []
        for i in range(1, 7):
            folder = self.root / f"T-{i}"
            folder.mkdir()
            plan = folder / "plan.md"
            plan.write_text(f"GET /api/endpoint-{i}\nAC-01: Return 200\nResponse: id integer\n")
            state = json.loads((REF / "task-templates/state.json").read_text())
            state.update(task_id=f"T-{i}", planning_status="approved",
                         dependencies=[f"T-{i-1}"] if i > 1 else [])
            (folder / "state.json").write_text(json.dumps(state))
            self.plans.append(plan)
        self.before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def apply_approved_urls(self):
        # Rule 1: the developer explicitly authorized these six URL edits.
        for plan in self.plans:
            plan.write_text(plan.read_text().replace("/api/endpoint-", "/api/product-onboarding/endpoint-"))

    def assert_only_urls_changed(self):
        after = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(set(self.before), set(after))
        self.assertEqual({p for p in after if after[p] != self.before[p]}, set(self.plans))
        for plan in self.plans:
            self.assertEqual(after[plan], self.before[plan].replace(
                b"/api/endpoint-", b"/api/product-onboarding/endpoint-"))
            result = subprocess.run([sys.executable, "-B", str(CLI), "resume"],
                                    cwd=plan.parent, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(json.loads(result.stdout)["implementation_authorized"])
        self.assertEqual({p: p.read_bytes() for p in after}, after)

    def test_preapproved_urls_only(self):
        self.apply_approved_urls()
        self.assert_only_urls_changed()
        # Expected report: "Updated the URL prefix in six plans." No question.

    def test_preapproved_urls_but_unapproved_acceptance_criterion(self):
        self.apply_approved_urls()
        # Rule 3: hold the separate proposal "AC-01: Return 201" pending approval.
        self.assert_only_urls_changed()
        self.assertIn("AC-01: Return 200", self.plans[0].read_text())

    def test_unapproved_response_field_type(self):
        # Rule 3: hold the proposed integer -> string change pending approval.
        self.assertIn("Response: id integer", self.plans[0].read_text())
        self.assertEqual({p: p.read_bytes() for p in self.before}, self.before)
