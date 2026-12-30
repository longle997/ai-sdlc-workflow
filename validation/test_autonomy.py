"""Synthetic trusted-host fixtures. No network, provider or implicit approval."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "templates/runtime/.agents/workflow"))
import autonomy as contract


def example():
    p = dict(mode="autonomous", actor="builder", policy_ref="owner/1", risks=["low"],
             branch_prefix="feature/", max_retries=2, expires="2099-01-01T00:00:00Z",
             actions=list(contract.ACTIONS))
    g = dict(project="Example", actor="builder", policy_ref="owner/1", task="example/app#12",
             repository="example/app", configuration="cfg1", workflow_pin="pin1", base="main",
             branch="feature/T-12", base_revision="base1", risk="low", ui="U0", paths=["src/date.py"],
             approval_ref="approval1", acs=["AC-01"], checks=["unit"],
             actions=list(contract.ACTIONS))
    f = dict(g, human_gates_met=True, doctor_ref="drill1", approved=True, approved_sections=["intent", "spec", "plan"], current=True,
             eligible=True, dependencies_ready=True, doctor_ready=True, budget_ok=True, ordinary_change=True,
             branch_safe=True, reconciled=True, no_pending_write=True, running_allowed=True,
             claim_ref="claim1", owner="builder", stage="verification", active_verified=True,
             retries=0, action_ref="action1", snapshot="tree1", delivery_scope_verified=True,
             tracker_scope_verified=True, tracker_action_ref="tracker1", event="work", event_ref="run1",
             proof=dict(snapshot="tree1", reviewer="reviewer", independent=True, unresolved=[],
                        results={k: dict(status="PASS", ref="evidence/"+k)
                                 for k in ("unit", "AC-01", "independent_review", "diff_review")}))
    return p, g, f


class Gates(unittest.TestCase):
    def setUp(self):
        self.p, self.g, self.f = example()

    def gate(self, action="commit"):
        return contract.gate(self.p, self.g, self.f, action)

    def test_document_only_change_does_not_block_grant(self):
        # Old host inputs may contain different doc markers; only trusted
        # authorized scope and real proof matter to this gate.
        self.g.update(plan="old-plan", brief="old-brief")
        self.f.update(plan="edited-plan", brief="edited-brief")
        self.assertEqual(self.gate()["decision"], "eligible")
        self.f["acs"] = ["AC-02"]
        with self.assertRaises(ValueError):
            self.gate()

    def test_interactive_and_expired(self):
        for policy in [contract.DISABLED, dict(self.p, expires="2020-01-01T00:00:00Z"),
                       dict(self.p, actions=["merge"]), dict(self.p, mode="auto")]:
            with self.assertRaises(ValueError):
                contract.gate(policy, self.g, self.f, "commit")

    def test_binding_and_lost_authority(self):
        for key in contract.BIND + ("approved", "human_gates_met", "dependencies_ready", "active_verified", "doctor_ready",
                                    "ordinary_change", "no_pending_write", "current", "running_allowed",
                                    "budget_ok", "owner", "branch_safe", "reconciled", "approved_sections"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                contract.gate(self.p, self.g, dict(self.f, **{key: False}), "commit")

    def test_path_risk_and_action(self):
        for path in ("../src/date.py", "/secret", ".github/workflows/push.yml", "auth/a.py", "src/**"):
            with self.assertRaises(ValueError):
                contract.gate(self.p, dict(self.g, paths=[path]), dict(self.f, paths=[path]), "commit")
        for change in (dict(risk="high"), dict(paths=["src/b.py"]), dict(ui="U3"), dict(stage="ready")):
            with self.assertRaises(ValueError):
                contract.gate(self.p, self.g, dict(self.f, **change), "commit")
        self.g["actions"] = ["build"]
        with self.assertRaises(ValueError):
            self.gate()

    def test_snapshot_and_independence(self):
        self.assertEqual(self.gate()["evidence"]["AC-01"], "evidence/AC-01")
        for change in (dict(snapshot="old"), dict(reviewer="builder"), dict(unresolved=["R1"]),
                       dict(independent=False), dict(results={})):
            with self.assertRaises(ValueError):
                contract.gate(self.p, self.g, dict(self.f, proof=dict(self.f["proof"], **change)), "commit")
        self.f["proof"]["results"]["unit"]["status"] = "FAIL"
        with self.assertRaises(ValueError):
            self.gate()

    def test_visual(self):
        self.f["ui"] = self.g["ui"] = "U1"
        with self.assertRaises(ValueError):
            self.gate()
        for key in ("function", "visual_fit", "consistency", "affected_screens", "responsive",
                    "viewed_screenshots", "visual_review"):
            self.f["proof"]["results"][key] = dict(status="PASS", ref=key)
        self.gate()

    def test_repair_resume_and_limits(self):
        self.f.update(retries=1, repairable=True, failure_ref="ci/error")
        self.gate("repair")
        self.f.update(retries=2)
        with self.assertRaises(ValueError):
            self.gate("repair")
        self.f.update(event="resume")
        self.gate("resume")

    def test_completion(self):
        self.f.update(stage="in_review", event="merged")
        with self.assertRaises(ValueError):
            self.gate("finish")
        for key in ("pr", "required_ci", "merged", "delivery_verified"):
            self.f["proof"]["results"][key] = dict(status="PASS", ref=key)
        self.gate("finish")

    def test_claim_and_delivery_order(self):
        self.f.update(stage="ready", event="ready", unclaimed=True)
        self.gate("claim")
        self.gate("activate")
        self.f.update(stage="in_progress", event="work")
        self.gate("build")
        self.f.update(stage="verification")
        with self.assertRaises(KeyError):
            self.gate("push")
        self.f.update(prior_receipt="commit-1")
        self.gate("push")
