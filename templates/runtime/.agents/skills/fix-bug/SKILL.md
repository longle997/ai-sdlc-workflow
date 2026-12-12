---
name: fix-bug
description: Investigate actual defects, propose and verify a scoped repair with approved debugging and testing providers.
---
# fix-bug

Run only on explicit invocation. Resolve canonical skill paths from workflow home, not native wrapper cwd. Read [execution](../../workflow/execution.md), [monitoring](../../workflow/execution-monitoring.md), [governance](../../workflow/governance.md), and use [providers](../../workflow/providers.md) at each specialist step. Main owns approvals, reconciliation and monitoring. Read [verification](../../workflow/verification.md) before proof planning/build/review. Read [development tools](../../workflow/development-tools.md) before investigation and [project knowledge](../../workflow/project-knowledge.md) before design/audit. No runtime installs or scope expansion.

`fix-bug <issue or symptom>`; no extra mode. Resume existing authorized note only after reconciliation.
- **B1 establish:** use `debug` within safe read-only diagnosis or separately approved local reproduction. Compare expected/actual against authoritative evidence; identify narrow source path, cause hypothesis and disconfirming checks. Classify REPRODUCED / EVIDENCED_NOT_REPRODUCED / UNVERIFIED. No speculative patch or source/test edits. If new behavior, propose feature; insufficient causal evidence blocks repair.
- **B2 propose:** smallest supported repair, affected paths, causal evidence, risks, regression seam/checks and branch strategy, approval Stop 1. Risk determines depth. No unauthorized test writes or provider automatic transition.
- **B3a repair:** `test-first`, actual defect RED for correct reason then freeze selected proof; minimal approved fix, same GREEN. If reproduction unavailable, agree direct alternative regression evidence or mark gap. Preserve correct behavior; no unrelated refactor, disabling validation or weakening tests. Use scoped inline or native worker.
- **B3b verify:** `verify`, `review`, `review-response`; actual regression and relevant wider checks, integrated contracts, frozen proof and independent snapshot review. Repairs within approval only, bounded rounds, renewed Stop 1 if material change.
- **B4 report:** expected/actual, reproduction, cause confidence, changed files, before/after, checks/review, executor/provider, risk. VERIFIED_FIX only credible cause and direct passing regression evidence plus required checks and independent review; disclose absent original reproduction. PARTIAL for incomplete material verification; UNVERIFIED when cause/effect not established. Build/lint alone not proof. Stop 2 exact delivery then Stop 3 if requested. No automatic merge/deploy.
