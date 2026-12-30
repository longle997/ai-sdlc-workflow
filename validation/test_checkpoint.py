"""Exercise the optional resume helper on current and old disposable task folders."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REF = Path(__file__).resolve().parents[1] / "templates/runtime/.agents/skills/implement-feature/references"
CLI = REF / "state.py"
FIELDS = {"task_id", "purpose", "effective_mode", "current_stage", "status", "documents",
          "planning_status", "implementation_started", "implementation_authorized", "tests_status",
          "dependencies", "blockers", "next_action", "notes"}


class Checkpoint(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.state = self.home / "state.json"
        self.plan = self.home / "plan.md"

    def call(self, *args, fail=False):
        proc = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)], cwd=self.home,
                              capture_output=True, text=True)
        if fail:
            self.assertNotEqual(proc.returncode, 0)
            self.assertNotIn("Traceback", proc.stderr)
            return
        self.assertEqual(proc.returncode, 0, proc.stderr)
        s = json.loads(proc.stdout)
        self.assertEqual(set(s), FIELDS)
        return s

    def test_init_and_update(self):
        s = self.call("init", "T-1", "--mode", "quick")
        self.assertEqual(s["documents"], {"plan": "plan.md"})
        self.assertFalse(s["implementation_authorized"])
        self.assertEqual(s["planning_status"], "pending")
        self.call("update", "--patch", '{"planning_status":"approved","next_action":"Wait for implementation grant"}')
        self.assertFalse(self.call("resume")["implementation_authorized"])
        self.assertLessEqual(len(self.state.read_text().splitlines()), 30)
        self.assertEqual({p.name for p in self.home.iterdir()}, {"state.json"})

    def test_extended(self):
        s = self.call("init", "T-2", "--mode", "extended")
        self.assertEqual(s["current_stage"], "intent")
        self.assertEqual(s["documents"], {"intent": "intent.md", "spec": "spec.md", "plan": "plan.md"})

    def test_changed_plan_is_current_and_never_blocks(self):
        self.call("init", "T-3")
        self.plan.write_text("GET /api/old")
        before = self.state.read_bytes()
        self.plan.write_text("GET /api/product-onboarding/old")
        self.call("resume")
        self.assertEqual(before, self.state.read_bytes())
        self.assertEqual(self.plan.read_text(), "GET /api/product-onboarding/old")

    def test_old_large_format_can_be_read_and_simplified(self):
        self.plan.write_text("current plan")
        original = dict(schema_version=1, task_id="T-4", task_name="date import", effective_mode="standard",
                        current_stage="implementation", status="blocked", stages={"plan": {"status": "approved"}},
                        dependencies=["TP-1", {"ticket_id": "TP-2", "obsolete": "ignored"}], blockers=["Need test data"], next_action="Prepare fixture",
                        **{"history":[{"event":"old"}], "approvals":[{"decision":"approved"}],
                           "checks":[{"status":"PASS"}]})
        self.state.write_text(json.dumps(original))
        before = self.state.read_bytes()
        s = self.call("resume")
        self.assertEqual(before, self.state.read_bytes())
        self.assertEqual(s["purpose"], "date import")
        self.assertEqual(s["dependencies"], ["TP-1", "TP-2"])
        self.assertEqual(s["blockers"], ["Need test data"])
        self.assertEqual(s["planning_status"], "approved")
        self.assertTrue(s["implementation_started"])
        self.assertFalse(s["implementation_authorized"])
        self.call("migrate")
        self.assertEqual(set(json.loads(self.state.read_text())), FIELDS)
        self.call("update", "--patch", '{"next_action":"Resume fixture"}')
        self.assertEqual(set(json.loads(self.state.read_text())), FIELDS)
        self.assertEqual(self.plan.read_text(), "current plan")
        self.assertEqual({p.name for p in self.home.iterdir()}, {"state.json", "plan.md"})

    def test_previous_compact_format_preserves_pending_operation(self):
        self.state.write_text(json.dumps(dict(schema_version=2, task_id="T-5", mode="extended",
                                            stage="delivery", status="in_progress", pending="push-to-feature",
                                            next_action="Verify remote branch")))
        s = self.call("migrate")
        self.assertEqual(s["effective_mode"], "extended")
        self.assertIn("push-to-feature", s["notes"])
        self.assertIn("Check the actual outcome", s["notes"])
        self.assertEqual(s["next_action"], "Verify remote branch")

    def test_missing_or_malformed(self):
        self.call("resume")
        self.assertFalse(self.state.exists())
        self.state.write_text("bad old checkpoint")
        self.assertIn("current documents", self.call("resume")["notes"])
        self.assertEqual(self.state.read_text(), "bad old checkpoint")
        self.call("migrate")
        self.assertEqual(set(json.loads(self.state.read_text())), FIELDS)

    def test_resume_hint_cannot_infer_authorization(self):
        self.state.write_text(json.dumps(dict(mode="standard", stage="review", status="in_progress",
                                             approvals=[{"decision": "approved"}])))
        self.assertFalse(self.call("resume")["implementation_authorized"])

    def test_reject_unrequested_fields_and_symlink(self):
        self.call("init", "T")
        self.call("update", "--patch", '{"history": []}', fail=True)
        self.state.unlink()
        target = self.home / "unrelated"
        target.write_text("do not modify")
        self.state.symlink_to(target)
        self.call("migrate", fail=True)
        self.assertEqual(target.read_text(), "do not modify")
