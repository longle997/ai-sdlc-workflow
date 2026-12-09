# Implementation plan — <task ID and title>

<!-- PLAN-CONTRACT-START -->
## Approved design contract (draft until Stop 1)

- Revision: 1
- Based on intent.md r<revision> and spec.md r<revision>
- Current source and affected root/path/symbol evidence:
- Proposed design and why it is the smallest complete approach:
- Alternatives and trade-offs (if material):
- Applicable engineering practice IDs / sources / rationale:
- Authoritative inputs and exact applicable rule/skill/policy identities; concerns/owners:
- Approved proof commands and expected output; frozen test/fixture scope and control assurance:
- Component/module boundaries, state/data ownership and reuse:
- Contracts, consumers, dependencies and compatibility:
- Allowed roots/paths, excluded files and branch strategy:
- Risks, security, migration/rollback and rollout dependencies:
- Verification strategy and exact configured commands, including test-first seam or exception:
- Independent review strategy and delivery constraints:

| Slice ID | AC IDs | Root/path and change | Dependencies | Owner and allowed paths | Test seam / expected result |
|---|---|---|---|---|---|
| SL-01 | AC-01 | <actual path / change> | none | <owner/scope> | <check> |

Map every AC to slices and verification. Distinguish implementation order from merge/rollout order. No privileged or external operation is authorized here.
<!-- PLAN-CONTRACT-END -->

## Execution journal (not part of approved design contract)

Append actual evidence, do not rewrite history. Reference this section from state.json. Do not fill unexecuted checks with invented results.

### Slice checkpoints

| Entry ID | Slice / AC | Root snapshot | Actual changes / command and result | Status / limitation |
|---|---|---|---|---|

### Acceptance and regression evidence

| Evidence ID | AC / check | Expected | Actual command/cwd/result | Snapshot | Status |
|---|---|---|---|---|---|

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
