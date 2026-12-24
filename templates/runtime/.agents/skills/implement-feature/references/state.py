"""Local feature checkpoint editor. Run in the approved task directory with Python 3.9+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

TEMPLATE = Path(__file__).parent / "task-templates/state.json"
STATE = Path("state.json")
PLAN = Path("plan.md")
STAGES = ("intent", "spec", "plan", "implementation", "review", "delivery", "issue_update", "complete")
TERMINAL = ("completed_local", "delivered", "cancelled")
SLICE = r"SL-[0-9]+"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate key")
    return result


def load(path):
    require(not path.is_symlink() and path.is_file(), "Expected regular " + str(path))
    value = json.loads(path.read_bytes().decode("utf8"), object_pairs_hook=unique)
    require(isinstance(value, dict), "Expected JSON object")
    return value


def digest(data):
    return hashlib.sha256(data).hexdigest()


def label(value):
    return isinstance(value, str) and 0 < len(value) <= 240 and value.strip() == value and value.isprintable()


def validate(s):
    require(type(s["schema_version"]) is int and s["schema_version"] == 2, "Unsupported state version")
    base = set(load(TEMPLATE))
    require(base <= set(s) <= base | {"plan_bytes", "plan_hash", "pending", "documents"}, "Unexpected field set")
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}", s["task_id"]), "Invalid task ID")
    require(s["mode"] in ("quick", "standard", "extended"), "Invalid mode")
    require(s["stage"] in STAGES and (s["mode"] == "extended" or s["stage"] not in STAGES[:2]), "Invalid stage")
    require(s["status"] in TERMINAL + ("in_progress", "awaiting_approval", "blocked", "needs_decision"),
            "Invalid status")
    require((s["stage"] == "complete") == (s["status"] in TERMINAL), "Terminal mismatch")
    for key in ("revision", "retries"):
        require(type(s[key]) is int and s[key] >= 0, "Invalid counter")
    require(s["retries"] <= 3 and label(s["next_action"]), "Invalid retries or next action")
    for key in ("branch", "approval_ref", "checkpoint_ref", "blocker"):
        require(s[key] is None or label(s[key]), "Invalid " + key)
    require((s["status"] == "blocked") == bool(s["blocker"]), "Blocker mismatch")
    p = s["progress"]
    require(set(p) == {"completed", "current"} and isinstance(p["completed"], list), "Invalid progress")
    ids = p["completed"] + ([] if p["current"] is None else [p["current"]])
    require(len(set(ids)) == len(ids) and all(re.fullmatch(SLICE, x) for x in ids), "Invalid slices")
    if p["current"]:
        require(s["stage"] == "implementation", "Unexpected active slice")
    if "pending" in s:
        require(label(s["pending"]) and s["status"] not in TERMINAL, "Invalid pending operation")
    if s["stage"] in STAGES[3:7] or s["status"] in TERMINAL[:2]:
        require(s["approval_ref"] and s["checkpoint_ref"] and "plan_hash" in s, "Missing approval or evidence")
    if "plan_hash" in s or "plan_bytes" in s:
        require(type(s["plan_bytes"]) is int and s["plan_bytes"] > 0 and
                re.fullmatch("[0-9a-f]{64}", s["plan_hash"]), "Invalid journal identity")
    docs = s.get("documents", {})
    require(isinstance(docs, dict) and set(docs) <= {"intent", "spec"}, "Invalid early receipts")
    if s["mode"] == "extended" and s["status"] != "cancelled":
        require(set(docs) == set(STAGES[:min(2, STAGES.index(s["stage"]))]), "Missing prerequisite receipt")
    else:
        require(not docs or s["mode"] == "extended", "Unexpected early receipt")


def verify(s, checkpoint=None):
    for name, receipt in s.get("documents", {}).items():
        path = Path(name + ".md")
        require(not path.is_symlink() and path.is_file() and label(receipt["ref"]) and
                digest(path.read_bytes()) == receipt["hash"], "Reconcile " + name)
    if "plan_hash" not in s and not checkpoint:
        return
    require(PLAN.is_file() and not PLAN.is_symlink(), "Missing regular plan")
    data = PLAN.read_bytes()
    data.decode("utf8")
    length = s.get("plan_bytes", 0)
    if length:
        require(digest(data[:length]) == s["plan_hash"], "Plan or prior journal changed. Reconcile approvals.")
    if not checkpoint:
        require(len(data) == length, "Unindexed journal. Reconcile the outstanding event first.")
        return
    require(re.fullmatch(r"CP-[a-zA-Z0-9_-]+", checkpoint), "Use a stable CP- identifier")
    start, end = b"<!-- PLAN-CONTRACT-START -->", b"<!-- PLAN-CONTRACT-END -->"
    lines = data.splitlines()
    require(lines.count(start) == lines.count(end) == 1 and lines.index(start) < lines.index(end),
            "Invalid plan boundaries")
    marker = b"<!-- " + checkpoint.encode() + b" -->"
    require(lines.count(marker) == 1 and lines.index(marker) > lines.index(end) and
            marker in data[length:].splitlines() and lines[-1:] == [marker],
            "Append evidence and a unique final checkpoint marker in Part B")
    s.update(checkpoint_ref=checkpoint, plan_hash=digest(data), plan_bytes=len(data))


def change(s, a):
    cmd, arg = a.command, a.value
    stage, progress = s["stage"], s["progress"]
    require(s["status"] not in TERMINAL, "Terminal task")
    if a.checkpoint or stage in STAGES[3:]:
        require(PLAN.is_file() and not PLAN.is_symlink(), "Missing regular plan")
    if "pending" in s:
        require(cmd == "settle" and arg == s["pending"], "Reconcile pending operation first")
    elif s["status"] != "in_progress":
        require(cmd in ("continue", "cancel", "block") or (cmd == "advance" and s["status"] == "awaiting_approval"), "Reconcile before continuing")
    if cmd in ("start", "complete", "review", "delivery", "issue_update", "finish", "retry", "pending", "settle"):
        require(a.checkpoint, "Journal evidence required")
    if cmd in ("block", "wait"):
        require(label(arg), "Supply blocker or decision")
        s.update(status="blocked" if cmd == "block" else "awaiting_approval",
                 blocker=arg if cmd == "block" else None, next_action=arg)
    elif cmd == "continue":
        require(s["status"] != "in_progress" and label(a.receipt), "Supply reconciliation reference")
        s.update(status="in_progress", blocker=None)
    elif cmd == "advance":
        require(stage in STAGES[:3] and label(a.receipt), "Supply current approval reference")
        if stage == "plan":
            require(a.checkpoint and a.receipt.encode() in PLAN.read_bytes()[s.get("plan_bytes", 0):],
                    "Include approval receipt in new journal evidence")
            s.update(approval_ref=a.receipt)
        else:
            path = Path(stage + ".md")
            require(not path.is_symlink() and path.is_file() and path.stat().st_size, "Missing document")
            s.setdefault("documents", {})[stage] = dict(hash=digest(path.read_bytes()), ref=a.receipt)
        s["stage"] = STAGES[STAGES.index(stage) + 1]
        s["status"] = "in_progress"
    elif cmd in ("start", "complete"):
        require(stage == "implementation" and re.fullmatch(SLICE, arg) and
                re.search(rb"(?<![\w-])" + arg.encode() + rb"(?![\w-])", PLAN.read_bytes().split(
                    b"<!-- PLAN-CONTRACT-END -->")[0]), "Expected a planned slice")
        if cmd == "start":
            require(not progress["current"] and arg not in progress["completed"], "Already active or done")
            progress["current"] = arg
        else:
            require(progress["current"] == arg, "Different current slice")
            progress["completed"].append(arg)
            progress["current"] = None
    elif cmd == "retry":
        require(stage in ("implementation", "review", "delivery") and s["retries"] < 3,
                "Repair unavailable or exhausted")
        if arg:
            progress["completed"].remove(arg)
            require(not progress["current"], "Another slice is active")
            progress["current"] = arg
        s.update(stage="implementation", retries=s["retries"] + 1)
    elif cmd in ("review", "delivery", "issue_update"):
        require(STAGES.index(stage) + 1 == STAGES.index(cmd) and progress["completed"] and not progress["current"],
                "Complete the preceding stage and reconcile every slice")
        if cmd == "review":
            contract = PLAN.read_bytes().split(b"<!-- PLAN-CONTRACT-END -->")[0].decode()
            planned = set(re.findall(r"\bSL-[0-9]+\b", contract))
            require(planned == set(progress["completed"]), "Unfinished planned slices")
        require((cmd == "review" and s["mode"] != "extended") or label(a.receipt), "Gate receipt required")
        s["stage"] = cmd
    elif cmd == "pending":
        require(stage in STAGES[3:7] and label(arg) and label(a.receipt), "Supply operation identity and grant reference")
        s["pending"] = arg
    elif cmd == "settle":
        require(label(a.receipt) and s.pop("pending") == arg, "Supply verified outcome reference")
    elif cmd == "finish":
        require(stage in ("review", "delivery", "issue_update") and label(a.receipt), "Final proof required")
        s.update(stage="complete", status="completed_local" if stage == "review" else "delivered")
    elif cmd == "cancel":
        require(label(a.receipt), "Cancellation reference required")
        progress["current"] = None
        s.update(stage="complete", status="cancelled", blocker=None)
    elif cmd == "checkpoint":
        require(a.checkpoint, "Checkpoint ID required")
    else:
        raise ValueError("Invalid transition")
    if a.checkpoint:
        require(stage not in ("intent", "spec"), "Plan not yet authorized")
    if a.branch:
        require(not s["branch"] or a.branch == s["branch"], "Branch drift")
        s["branch"] = a.branch
    if cmd not in ("block", "wait"):
        require(label(a.next), "Supply --next")
        s["next_action"] = a.next


def run(a):
    if a.command in ("status", "resume"):
        s = load(STATE)
        if type(s.get("schema_version")) is int and s["schema_version"] == 1:
            return {k: s.get(k) for k in ("schema_version", "record_revision", "task_id", "effective_mode",
                                         "current_stage", "status", "next_action")} | {"legacy_read_only": True}
        validate(s)
        if a.command == "resume":
            verify(s)
            require("pending" not in s, "Query remote outcome before any retry")
        return s
    lock = Path(".state.lock")
    with lock.open("x"):
        pass
    try:
        before = None
        if a.command == "init":
            require(not STATE.exists() and not STATE.is_symlink(), "State exists")
            s = load(TEMPLATE)
            s.update(task_id=a.value, mode=a.mode, branch=a.branch)
            if a.mode == "extended":
                s.update(stage="intent", next_action="Prepare intent")
        else:
            s = load(STATE)
            validate(s)
            before = STATE.read_bytes()
            require(s == json.loads(before) and a.revision == s["revision"], "Stale revision")
            recorded = s.copy()
            if a.checkpoint and a.receipt:
                require(PLAN.is_file() and not PLAN.is_symlink() and label(a.receipt) and
                        a.receipt.encode() in PLAN.read_bytes()[s.get("plan_bytes", 0):],
                        "Reference the receipt in the new journal entry")
            change(s, a)
            verify(recorded, a.checkpoint)
            if a.checkpoint:
                for key in ("plan_hash", "plan_bytes", "checkpoint_ref"):
                    s[key] = recorded[key]
            s["revision"] += 1
        validate(s)
        fd, temp = tempfile.mkstemp(dir=".", prefix=".state-")
        try:
            with os.fdopen(fd, "w", encoding="utf8") as out:
                json.dump(s, out, ensure_ascii=False, indent=2)
                out.write("\n")
                out.flush()
                os.fsync(out.fileno())
            require(not STATE.is_symlink() and (STATE.read_bytes() if STATE.exists() else None) == before,
                    "State changed concurrently")
            os.replace(temp, STATE)
            require(load(STATE) == s, "Readback failed")
        finally:
            Path(temp).unlink(missing_ok=True)
        return s
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["init", "status", "resume", "advance", "wait", "continue", "block",
                                          "start", "complete", "review", "delivery", "issue_update", "retry",
                                          "pending", "settle", "finish", "cancel", "checkpoint"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--mode", choices=("quick", "standard", "extended"), default="standard")
    parser.add_argument("--branch")
    parser.add_argument("--revision", type=int)
    parser.add_argument("--checkpoint")
    parser.add_argument("--receipt")
    parser.add_argument("--next")
    try:
        print(json.dumps(run(parser.parse_args()), ensure_ascii=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        sys.exit("HOLD: " + str(exc))


if __name__ == "__main__":
    main()
