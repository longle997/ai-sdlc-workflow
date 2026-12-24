<!-- PLAN-CONTRACT-START -->
# Quick plan: [Feature]

Request — [Source] · Revision 1

[One sentence on the outcome and boundaries. Include compact B/U evidence and the applicable rule.]

## Files that change

- [Root/path] — [Change and affected test.]

## Order of work

1. SL-01 — [Smallest change and AC ID.]

## Risks

[Main risk and mitigation or no known material risk. Escalate if scope exceeds Quick.]

## Proof

- AC-01 — [Observable outcome] → [Working directory, targeted check and expected result.]

**Approval scope** — [Local edits and checks, exclusions, branch strategy, policy and provider references, test-first and frozen proof, independent review and exceptions.]

<!-- Include applicable rule and design references, must match / flexible / must preserve, shared consumers and
function, visual fit and consistency checks. Remove prompts and authoring comments. Keep both marker lines. -->

<!-- PLAN-CONTRACT-END -->

## Part B — Execution journal (not part of approved design contract)

Append compact evidence and decision receipts once. End each checkpoint with a unique marker as described in task-record.md section 5. Preserve history. Reference this section from state.json. Do not fill unexecuted checks with invented results. Keep the latest checkpoint summary in state.json, not inside Part A.

<details>
<summary>Execution progress, evidence, review and delivery history</summary>

### Slice checkpoints

| Entry ID | Slice / AC | Root snapshot | Actual changes / command and result | Status / limitation |
|---|---|---|---|---|

### Acceptance and regression evidence

| Evidence ID | AC / check | Expected | Actual command/cwd/result | Snapshot | Status |
|---|---|---|---|---|---|

### Visual verification (if applicable)
Record actual route/consumer, viewport/state, comparable before/after screenshot/check references, snapshot, UX AC, expected/actual L1–L4 contextual findings, separate F/V/C outcomes, mismatch disposition, coverage and final visual acceptance receipt reference where required. No mockup substituted for runtime evidence.

### Independent review and disposition

Record reviewer dispatch evidence, snapshot identity, findings, disposition, subsequent verification and fresh review as applicable.

### Decisions, blockers and invalidations

Record material changes, old/new revisions, invalidated approvals and next action. Do not put secrets or raw sensitive logs here.

### Delivery and issue updates

Record approved action identity, actual result, commit/PR/MR links and status per root; never record planned actions as successful. Later local receipts are not automatically included in the commit they describe.

### Monitoring observations (use existing journal entries)
For material slice/worker transitions, include actual executor kind, role, observed dispatch/return status, safe observation reference and reconciliation outcome in the existing checkpoint/review entries. Model only when observed. No duplicated status ledger, secret logs, or change to the contract region.

### Lifecycle evidence (existing journal)
Record proof capture/verification identities and actual commands, scope drift classification and disposition, policy changes and affected revisions, review pass/severity and CI/remote review status when observed. Distinguish local readiness, PR creation, merge and deployment; no inferred production state. Incident feedback/eval candidate only when supplied/requested. Do not modify the contract region for journal-only entries.

</details>
