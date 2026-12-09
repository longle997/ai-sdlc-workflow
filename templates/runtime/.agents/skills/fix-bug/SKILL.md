---
name: fix-bug
description: Diagnose an existing behavior defect, apply the smallest justified repair and verify regression coverage.
---
# Fix bug

## Execution monitoring (required)

Read [execution-monitoring.md](../../workflow/execution-monitoring.md) at invocation. Announce actual stage, mode and executor; report meaningful stage transitions, real worker dispatch/return, evidence, blockers, approval waits and final outcome using its stage map. This does not change this skill’s scope, read/write permissions, delegation rules or gates. No invented worker/model or live telemetry. If required reference is missing, disclose the setup defect and use only the workflow’s permitted bounded actions; do not claim full compliance.

Run only on explicit user invocation. Read workflow-home `AGENTS.md` and the complete shared reference at `../../workflow/shared.md` relative to this canonical skill directory. If inaccessible, stop and report the blocker. Apply every relevant shared approval, review, verification and delivery rule. If resuming, validate note approvals and current evidence before continuing. Do not add another execution mode; diagnosis depth follows the actual risk.

## Tool-enabled execution

Read `../../workflow/development-tools.md` before investigation. Resolve a supplied issue through the selected approved tracker adapter, capture each Git baseline and choose approved index-assisted discovery for nontrivial code paths when the approved graph is usable. Verify actual source; use direct search when needed. Use only recorded capabilities; never install or expand access during a task. At Stop 2 use Git CLI and the configured GitHub/GitLab adapter for separately approved delivery; at Stop 3 obtain approval for the exact issue tracker comment. Record actual evidence, not assumed tool success.

#### 1. Establish the defect (read-only)

- Read the request/ticket, expected vs actual behavior, steps, environment and sanitized logs. Establish the expected behavior from approved requirements, tests, documentation or a developer decision. A new business rule is a feature; stop and propose `/implement-feature` if the expected behavior is genuinely new or disputed.
- Locate the narrowest relevant code path. Reproduce in an approved safe local/test environment where practical. Capture the actual failure and baseline evidence; do not touch production, real customer data or external systems without separate authority.
- Classify diagnosis: `REPRODUCED` (observed failure), `EVIDENCED_NOT_REPRODUCED` (credible artifacts support defect but local reproduction unavailable), or `UNVERIFIED` (insufficient evidence). These labels refer to the original defect, not fix success.
- Form a specific cause hypothesis, trace actual callers and dependencies, compare expected vs actual values, and seek evidence that would disprove it. Identify likely cause from actual control/data flow. Distinguish observations from hypotheses; correlation alone does not establish cause. If evidence is insufficient for a defensible repair, stop with diagnostic next steps instead of making a speculative patch.

#### 2. Diagnose and approve repair (Stop 1)

For a straightforward local defect, use a brief diagnosis and narrow repair plan. For unclear, intermittent, multi-root, security/data or high-risk defects, investigate more deeply and persist the diagnosis in a task note. Do not introduce a new mode command or lifecycle agent. Ask for decisions where needed.

Present: expected/actual behavior; reproduction evidence and status; identified cause or remaining uncertainty; smallest safe repair; allowed paths; regression test plan; risks and alternatives; any manual prerequisites. Wait for approval before code or test edits. If the approved diagnosis changes materially, return to Stop 1.

#### 3. Regression test and fix

1. Assign the relevant existing builder(s). Follow the shared test-first practice (capture intended behavioral RED, then GREEN or a documented exception). Prefer a regression test that fails because of the specific bug before modifying production code. If the existing suite cannot support it, record why and agree an alternative reproducible check. Do not fabricate a failing test or change existing expectations to hide the failure.
2. Apply the minimal maintainable fix to the supported cause. Avoid unrelated refactors, broad dependency upgrades, suppressing errors and removing validation. Preserve existing correct behavior and contracts.
3. Run the same regression check after the fix, targeted tests and configured required checks. Compare before/after evidence under comparable conditions. For multi-root defects, verify the full affected interaction.
4. Apply shared quality procedure including fresh independent review. For a bug affecting authorization/data/infrastructure, follow the security gate. Reviewers must inspect the cause, fix and regression evidence, not just code style.

#### 4. Report and deliver (Stop 2)

Report separately the reproduction status, cause confidence, fix status, review status and delivery readiness. Use these fix outcomes:

| Outcome | Meaning |
|---|---|
| VERIFIED_FIX | Credible cause and direct passing regression evidence support the intended repair; required checks and independent review passed. Disclose if original reproduction was unavailable. |
| PARTIAL | A bounded repair or improvement exists but material verification, coverage or review remains incomplete. Not ready by default. |
| UNVERIFIED | Cause or intended repair effectiveness lacks adequate evidence, or no justified fix was made. Not ready. |

Do not use VERIFIED_FIX when a required check failed, review is pending, or regression evidence does not directly demonstrate the correction. A successful lint/build alone cannot verify a bug fix. If the original failure was not reproduced, direct alternative regression evidence must exercise the defective behavior and support the cause; otherwise report PARTIAL or UNVERIFIED. Explain what evidence remains missing and the next safe action.

Suggested final bug report:

```text
Expected / actual:
Reproduction: REPRODUCED | EVIDENCED_NOT_REPRODUCED | UNVERIFIED
Cause and evidence:
Minimal fix / changed files:
Regression before / after:
Other checks:
Independent review:
Fix outcome: VERIFIED_FIX | PARTIAL | UNVERIFIED
Delivery readiness / remaining risks:
```

## Targeted quality checks
Use the [engineering quality catalog](../../workflow/practices/engineering-quality/README.md) only for relevant defect paths and repair verification. Identify applicable rule and actual causal evidence before proposing a change. Do not expand bug repair into a general architecture or style cleanup.
