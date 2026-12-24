<!-- PLAN-CONTRACT-START -->
# Plan: [Feature]

Based on — [Request and authority, plus approved intent and spec revisions and identities for Extended] · Revision 1

[Standard: outcome, required behavior, affected areas, exclusions and B/U assessment. Extended: point to the approved scope.]

## Files that change

- [Root/path] — [Create, edit or remove and why. Include tests.]

## Order of work

1. SL-01 — [First independently checkable change, dependencies and AC IDs.]
2. SL-02 — [Next dependent change and AC IDs, if needed.]

## Risks

[Most likely failure, mitigation and decision. Include significant alternatives, policy conflicts, migration or shared UI impact. Name the owner of any blocker.]

## Proof

- AC-01 — [Standard: observable requirement. Extended: cite the spec ID.] → [Working directory, command or manual check and expected result.]
- [Relevant regression, integration and rendered checks, test-first and frozen-proof approach, independent review and approved exceptions.]

**Approval scope** — [Allowed and excluded paths, local operations, branch or worktree, policy, knowledge and provider references. External actions require their own grants.]

<!-- Inside this contract, include applicable design identity, must match / flexible / must preserve, consumer coverage,
representative-first rollout for large changes and separate function, visual fit and consistency checks.
Replace prompts and remove authoring comments. Keep both marker lines. Put actual results in Part B. -->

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
