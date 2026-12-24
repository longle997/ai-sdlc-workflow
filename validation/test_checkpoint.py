"""Exercise the CLI against disposable task folders, including interrupted writes."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REF = Path(__file__).resolve().parents[1] / "templates/runtime/.agents/skills/implement-feature/references"
CLI = REF / "state.py"


class Checkpoint(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.state = self.home / "state.json"
        self.plan = self.home / "plan.md"
        self.rev = 0

    def call(self, *args, fail=False):
        before = self.state.read_bytes() if self.state.exists() else None
        proc = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)], cwd=self.home,
                              capture_output=True, text=True)
        if fail:
            self.assertNotEqual(proc.returncode, 0, args)
            self.assertNotIn("Traceback", proc.stderr)
            self.assertEqual(before, self.state.read_bytes() if self.state.exists() else None)
            return
        self.assertEqual(proc.returncode, 0, proc.stderr)
        s = json.loads(proc.stdout)
        self.rev = s.get("revision", 0)
        return s

    def event(self, *cmd, fail=False):
        marker = "CP-" + str(self.rev)
        with self.plan.open("a") as f:
            f.write("\nEvidence A-1\n<!-- " + marker + " -->\n")
        return self.call(*cmd, "--revision", self.rev, "--receipt", "A-1", "--checkpoint", marker,
                         "--next", "Verify", fail=fail)

    def begin(self, mode="quick"):
        self.call("init", "T-1", "--mode", mode)
        self.plan.write_bytes((REF / "task-templates/plan-quick.md").read_bytes())
        self.event("advance")

    def test_lifecycle(self):
        self.begin()
        self.event("start", "SL-01")
        self.event("complete", "SL-01")
        self.event("review")
        self.assertEqual(self.event("retry", "SL-01")["retries"], 1)
        self.event("complete", "SL-01")
        self.event("review")
        self.event("delivery")
        self.event("pending", "pr-1")
        self.call("resume", fail=True)
        self.call("settle", "pr-2", "--revision", self.rev, fail=True)
        self.event("settle", "pr-1")
        self.event("issue_update")
        self.assertEqual(self.event("finish")["status"], "delivered")
        self.assertLessEqual(len(self.state.read_text().splitlines()), 30)
        self.call("block", "late", "--revision", self.rev, fail=True)

    def test_extended_approvals_and_drift(self):
        self.call("init", "T", "--mode", "extended")
        for i, name in enumerate(("intent", "spec")):
            (self.home / (name + ".md")).write_text(name)
            self.call("advance", "--receipt", "grant", "--revision", i, "--next", "Draft")
        self.call("resume")
        (self.home / "intent.md").write_text("changed")
        self.call("resume", fail=True)

    def test_legacy_readonly(self):
        self.state.write_text('{"schema_version":1,"record_revision":3,"history":[1]}')
        self.assertTrue(self.call("resume")["legacy_read_only"])
        self.call("init", "T", fail=True)
        self.call("block", "test", "--revision", 3, fail=True)

    def test_contention_and_stale(self):
        self.begin()
        self.call("block", "X", "--revision", 0, fail=True)
        (self.home / ".state.lock").touch()
        self.call("block", "X", "--revision", 1, fail=True)

    def test_crash_window(self):
        self.begin()
        self.plan.write_bytes(self.plan.read_bytes() + b"\nEvidence\n<!-- CP-02 -->\n")
        self.call("resume", fail=True)
        self.call("checkpoint", "--checkpoint", "CP-02", "--revision", 1, "--next", "Continue")
        self.call("resume")
        self.plan.write_text(self.plan.read_text().replace("SL-01", "SL-02"))
        self.call("resume", fail=True)

    def test_missing_and_duplicate(self):
        self.begin()
        self.call("complete", "SL-01", "--revision", 1, "--checkpoint", "CP-0", "--next", "bad", fail=True)
        self.event("start", "SL-99", fail=True)

    def test_unfinished_slice(self):
        self.begin()
        self.event("start", "SL-01")
        self.event("review", fail=True)

    def test_stale_receipt_and_bad_marker(self):
        self.begin()
        self.call("checkpoint", "--checkpoint", "CP-0", "--revision", 1, "--next", "bad", fail=True)
        self.call("checkpoint", "--checkpoint", "CP-2", "--revision", 1, "--next", "bad", fail=True)

    def test_wait_and_block(self):
        self.call("init", "T")
        self.call("wait", "approve", "--revision", 0)
        self.plan.write_bytes((REF / "task-templates/plan.md").read_bytes())
        self.event("advance")
        self.call("block", "no tool", "--revision", 2)
        self.call("continue", "--revision", 3, "--next", "work", fail=True)
        self.call("continue", "--revision", 3, "--next", "work", "--receipt", "reconciled")
        self.event("start", "SL-01")
        self.event("complete", "SL-01")
        self.event("review", fail=True)

    def test_corrupt(self):
        for bad in ('{"revision": 1, "revision": 2}', '{"schema_version": 99}', 'invalid'):
            self.state.write_text(bad)
            self.call("status", fail=True)
