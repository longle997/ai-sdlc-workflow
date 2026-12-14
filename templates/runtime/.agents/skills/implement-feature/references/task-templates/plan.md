# Implementation plan — <task ID and title>

<!-- PLAN-CONTRACT-START -->
## Part A — Design contract

Revision: 1  
Based on: intent.md r<revision> and spec.md r<revision>

### 1. Implementation summary
<Smallest complete approach, affected roots, key trade-offs and intended outcome.>

### 2. Proposed architecture and contracts
<Show affected component/module boundaries, state/data ownership, reuse, consumers, contracts and compatibility. Use a meaningful diagram when it helps; include applicable schema/API/UI design summaries. Label proposed vs observed.>

### UI design (U1–U3 only)
<Level and intent reference; existing UI pattern or U2 layout proposal/U3 exact accepted image+spec identity or explicit approved exception; affected/excluded consumers, design/interaction choices, responsive/accessibility strategy. Selection separate from Stop 1. Material decisions visible here; exact detail in Appendix A.>

### 3. Impact analysis
| Root / component | Change | Impact / risk |
|---|---|---|
| <actual root/component> | <change> | <impact> |

<Highlight exclusions and material dependency, security, migration/rollout and compatibility effects.>

### 4. Technical decisions
| ID | Proposed choice | Reason / material alternative |
|---|---|---|
| TD-01 | <choice> | <reason/trade-off> |

### 5. Implementation tasks
| Slice ID | AC IDs | Change / root | Dependency | Planned executor | Verification |
|---|---|---|---|---|---|
| SL-01 | AC-01 | <change> | none | <role> | <check> |

<Distinguish implementation order from merge/rollout order. Planned roles are not observed dispatches.>

### 6. Testing and independent review strategy
<Describe test-first seam or explicitly authorized exception, proof protection, AC coverage, integration/regression checks and independent review. U1–U3 include actual browser routes/states/viewports, UI ACs, consumer scope, independent visual review and applicable design comparison/final acceptance. State material limitations.>

### 7. Risks, mitigations and approval items
| Risk / decision | Mitigation / recommended choice | Owner / blocker |
|---|---|---|
| <risk> | <mitigation> | <owner> |

<Make material allowed/excluded scope, branch/worktree strategy, local check authority and delivery limitations visible. Identify exactly what needs Stop 1 approval. No privileged or external operation is authorized here.>

<details>
<summary>Appendix A — Detailed implementation contract and supporting evidence</summary>

### Source, policy and engineering basis
- Current source snapshot, affected actual root/path/symbol evidence and reuse:
- Authoritative inputs and exact applicable rule/skill/provider/knowledge/policy identities; concerns/owners:
- Applicable engineering practice IDs, sources and rationale; material alternatives not already covered:
- Selected business domain/rule/invariant IDs, guide/authority revisions or content identities, applicability, cross-domain dependencies, AC/slice/check references and unresolved conflicts/owner disposition (if applicable):

### UI evidence plan (if applicable)
<Exact baseline/concept identities, design specification/proposal, consumer and viewport/state/interaction/accessibility matrix, screenshot/check seams, tool/artifact bounds, provider/generation grant references, exception/limitations and final acceptance requirement. No duplicate AC list.>

### Exact implementation scope and verification
| Slice ID | Exact allowed root/path and change | Owner / scope | Check seam / expected result |
|---|---|---|---|
| SL-01 | <actual paths> | <scope> | <expected> |

- Allowed roots/paths, excluded files, branch strategy and dependencies:
- Detailed interfaces, data ownership, consumers and compatibility:
- Exact configured test/build/lint commands, cwd, expected output, frozen test/fixture scope and control assurance:
- Map every AC to slices/checks; authorized test-first exception if applicable:
- Security, migration/rollback, rollout dependencies, independent reviewer and delivery constraints:

<No invented paths or commands; unresolved required evidence blocks approval. Keep material scope, risks, decisions and exceptions visible in Part A; appendix contains exact supporting detail and is included in the approved contract.>

</details>
<!-- PLAN-CONTRACT-END -->

## Part B — Execution journal (not part of approved design contract)

Append actual evidence, do not rewrite history. Reference this section from state.json. Do not fill unexecuted checks with invented results. Keep the latest checkpoint summary in state.json, not inside Part A.

<details>
<summary>Execution progress, evidence, review and delivery history</summary>

### Slice checkpoints

| Entry ID | Slice / AC | Root snapshot | Actual changes / command and result | Status / limitation |
|---|---|---|---|---|

### Acceptance and regression evidence

| Evidence ID | AC / check | Expected | Actual command/cwd/result | Snapshot | Status |
|---|---|---|---|---|---|

### Visual verification (if applicable)
Record actual route/consumer, viewport/state, browser screenshot/check reference, snapshot, UX AC, design comparison, mismatch disposition, coverage and final visual acceptance receipt reference where required. No mockup substituted for runtime evidence.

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
