"""Optional local resume checkpoint helper. It grants no permission and never compares documents."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import sys
import tempfile

TEMPLATE = Path(__file__).parent / "task-templates/state.json"
STATE = Path("state.json")


def template():
    return json.loads(TEMPLATE.read_text(encoding="utf-8"))


def strings(value):
    if isinstance(value, dict):
        value = list(value)
    if not isinstance(value, list):
        value = [value] if value else []
    return [item for item in value if isinstance(item, str) and item.strip()]


def dependencies(value):
    if isinstance(value, list):
        value = [next((item[k] for k in ("task_id", "ticket_id", "id", "link", "url")
                       if isinstance(item.get(k), str)), "") if isinstance(item, dict)
                 else item for item in value]
    return strings(value)


def text(value, default=""):
    return value if isinstance(value, str) else default


def relative(value):
    return (isinstance(value, str) and bool(value) and
            bool(PurePosixPath(value).parts) and not PurePosixPath(value).is_absolute() and "\\" not in value and
            ":" not in value and ".." not in PurePosixPath(value).parts)


def checkpoint(raw):
    """Project useful old and current facts into the same small shape.

    The caller still reads current documents and verifies actual permission and
    progress. Stored flags, including legacy approval entries, grant nothing.
    """
    s = template()
    mode = raw.get("effective_mode") or raw.get("mode") or "standard"
    if mode not in ("quick", "standard", "extended"):
        mode = "standard"
    stage = text(raw.get("current_stage") or raw.get("stage"), "plan")
    docs = raw.get("documents")
    if isinstance(docs, dict):
        docs = {k: v for k, v in docs.items() if isinstance(k, str) and relative(v)}
    else:
        docs = {}
    for name in ("intent", "spec", "plan"):
        if Path(name + ".md").is_file():
            docs[name] = name + ".md"
    if not docs:
        docs = {"plan": "plan.md"}
        if mode == "extended":
            docs.update(intent="intent.md", spec="spec.md")
    old_stages = raw.get("stages")
    plan = old_stages.get("plan", {}) if isinstance(old_stages, dict) else {}
    plan = plan if isinstance(plan, dict) else {}
    notes = text(raw.get("notes"))
    if raw.get("pending"):
        operation = text(raw["pending"], "inspect the previous operation")
        notes = (notes + " Uncertain previous external operation: " +
                 operation + ". Check the actual outcome before retrying.").strip()
    if raw.get("progress") and not raw.get("next_action"):
        notes = (notes + " Reconcile completed work with the current plan.").strip()
    old_stage = raw.get("current_stage") or raw.get("stage")
    s.update(
        task_id=raw.get("task_id") if isinstance(raw.get("task_id"), str) else Path.cwd().name,
        purpose=text(raw.get("purpose") or raw.get("task_name") or raw.get("goal")),
        effective_mode=mode, current_stage=stage,
        status=text(raw.get("status"), "unknown"), documents=docs,
        planning_status=text(raw.get("planning_status") or plan.get("status"), "unknown"),
        # A prior stage is only a hint; implementation permission is never
        # inferred from stage, legacy approval metadata or completed tests.
        implementation_started=(raw.get("implementation_started") is True or
                                raw.get("implementation_started") is None and
                                (old_stage in ("implementation", "review", "delivery", "issue_update") or
                                 old_stage == "complete" and raw.get("status") in ("delivered", "completed_local"))),
        implementation_authorized=raw.get("implementation_authorized") is True,
        tests_status=text(raw.get("tests_status"), "unknown"),
        dependencies=dependencies(raw.get("dependencies")),
        blockers=strings(raw.get("blockers") or raw.get("blocker")),
        next_action=text(raw.get("next_action"), "Inspect current documents and resume"),
        notes=notes,
    )
    return s


def read():
    if STATE.is_symlink():
        raise ValueError("Use a regular state.json in the authorized task folder")
    if not STATE.exists():
        return {}, None
    data = STATE.read_bytes()
    try:
        raw = json.loads(data.decode("utf-8"))
        if isinstance(raw, dict):
            return raw, data
    except (ValueError, UnicodeError):
        pass
    return {"notes": "Reconcile the checkpoint from current documents and observed work."}, data


def save(state, before):
    # Detect an actual concurrent edit. Keep no permanent lock, backup or
    # separate status file, and do not inspect unrelated documents.
    fd, name = tempfile.mkstemp(dir=".", prefix=".state-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            # One field per line keeps the common checkpoint short.
            out.write("{\n" + ",\n".join("  " + json.dumps(k) + ": " +
                      json.dumps(v, ensure_ascii=False) for k, v in state.items()) + "\n}\n")
            out.flush()
            os.fsync(out.fileno())
        if STATE.is_symlink() or (STATE.read_bytes() if STATE.exists() else None) != before:
            raise ValueError("Another writer changed state.json; preserve their work and reconcile")
        os.replace(name, STATE)
    finally:
        Path(name).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("status", "resume", "init", "update", "migrate"))
    parser.add_argument("task_id", nargs="?")
    parser.add_argument("--mode", choices=("quick", "standard", "extended"), default="standard")
    parser.add_argument("--patch", help="JSON object containing only changed checkpoint fields")
    a = parser.parse_args()
    raw, before = read()
    state = checkpoint(raw)
    if a.command == "init":
        if before is not None or not a.task_id:
            raise ValueError("Choose a new authorized task folder and ID, or resume the existing task")
        state = template()
        state.update(task_id=a.task_id, effective_mode=a.mode)
        if a.mode == "extended":
            state.update(current_stage="intent", next_action="Prepare intent",
                         documents={"intent": "intent.md", "spec": "spec.md", "plan": "plan.md"})
    if a.command == "update":
        patch = json.loads(a.patch or "{}")
        if not isinstance(patch, dict) or not set(patch) <= set(template()):
            raise ValueError("Update only the checkpoint fields in the template")
        state.update(patch)
        state = checkpoint(state)
    if a.command in ("init", "update", "migrate"):
        save(state, before)
    print(json.dumps(state, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        sys.exit(str(exc))
