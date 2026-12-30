# v2.25 — Lightweight resume and scoped approvals

## Package checks

Base: GitHub main at `6a115754d863aabf0d6869f102fad2bab50aa573` (v2.24, including the subsequent onboarding and minimal-code updates). Source changes are confined to this kit.

- `python3 -B -m unittest discover -s validation`: 36 passed.
- `python3 -B -m unittest discover -s setup/guardrails`: 13 passed.
- `git diff --check`: passed.
- Blank task checkpoint: valid JSON, exactly the specified 14 fields, 16 lines. The helper's output uses one field per line. Old records may be read without a write; optional authorized conversion discards obsolete bookkeeping and preserves useful resume hints without granting implementation permission.
- Reviewed the task templates, governance, workflow/verification, project knowledge, provider maintenance, setup and affected skills. The requested search terms no longer describe live task-document bookkeeping. Remaining occurrences concern provider/skill pins and maintenance, independent setup approvals, actual source/CI/visual references, the frozen-test comparator, historical release reports, or regression assertions checking that obsolete metadata is absent. These unrelated engineering controls and historical records were intentionally retained.

## Proportional edit dry runs

Disposable six-ticket fixture, with linked dependencies and existing checkpoints, using the explicit decisions in governance. The test applies the policy outcome, checks the actual before/after files and resume helper, and introduces no runtime classifier.

| Request | Expected decision | Observed fixture result |
| --- | --- | --- |
| Advance approval for all endpoint URL changes | Rule 1: edit six plans, no questions; one short summary | Exactly six plan files changed, only the URL prefix; no state/dependency changes or additional files; all six resumed normally. |
| Same authorization, plus a separate AC change | Rule 1 for URLs, rule 3 for AC: ask "Do you approve changing AC-01 to return 201 instead of 200?" | Six URL edits applied; acceptance criterion unchanged pending that decision. |
| No advance approval for response field type | Rule 3: ask "Do you approve changing the id response field from integer to string?" | Proposed type change not applied; no files changed. |

Separate implementation, record write and delivery actions remain governed by their own authority. The fixtures have no implementation grant, and no code, commit, push, tracker write, merge or deployment is performed inside them. The autonomous gate tests still check actor, scope, action, actual code and evidence consistency, including lost authority; changed task text alone no longer prevents a valid grant from being used.

## Limits and downstream sync

These are offline, deterministic checks and a policy rehearsal, not a live agent interaction, end-to-end installation, measurement of token savings or host enforcement certification. Run the scenarios in setup/validation.md on the actual agent host before relying on autonomous execution.

The optional state helper CLI is intentionally simpler (status/resume/init/update/migrate); integrations using the prior commands or fields must adapt. Older autonomous coordinators that pin v2.24 or expect its plan metadata need their own compatible host-side update and a fresh setup/Doctor check before switching unattended runs to v2.25. This release does not change Agent Handoff or any downstream project.

Re-sync canonical runtime files from the accepted commit; regenerate configured native entries and update installed version/commit references. Preserve authorized project-specific configuration, provider bindings, custom instructions and existing task documents. Only convert old checkpoints when useful and authorized.
