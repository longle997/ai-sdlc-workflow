# Quick — a narrow, complete feature

## Operating contract

Use only for a clearly understood, low-risk change that follows an existing pattern. Keep the plan and evidence compact, not the engineering standards. The main agent owns the whole task. Read `../../../workflow/shared.md` and the applicable practice references before their activities; their safety, testing, review, and delivery rules remain mandatory. Do not load Standard or Extended unless the developer approves escalation. Apply [task-record.md](task-record.md): confirm task folder and record-write grant, maintain the four canonical files, keep documents compact and update state at every required checkpoint.

Throughout: distinguish observed facts, inferred behavior and unknowns. Cite real repository aliases, paths and symbols when describing the implementation. Never claim that a stage completed merely because instructions were read.

## Q1 — Confirm the smallest safe scope (read-only)

Apply development-tools.md A/B: retrieve explicitly supplied issue if approved; capture per-root Git baseline; choose fresh approved index or direct source search and verify relevant paths against current source. Record tool evidence or fallback in existing stage output.

**Objective:** establish the requested behavior and confirm Quick is appropriate.

**First activity — brainstorming:** run [brainstorming.md](brainstorming.md) after minimal intake; use a compact decision round or confirm the already clear understanding. The procedure below supplies source facts and scope; integrate it into the same interview, not a second questionnaire. Obtain shared-understanding confirmation before Q2. This does not replace Stop 1.

**Read:** the request or approved ticket, home and target AGENTS.md, applicable rules, relevant existing implementation and tests, and the `context-and-design.md`, `discovery-and-coverage.md` and `delegation-and-workspace.md` references under `../../../workflow/practices/`.

**Do:**
- Identify current observable behavior, desired outcome and the reason for change. Find the real entry point, the existing pattern/helper to reuse, affected callers and closest test seam. Inspect Git root, branch/HEAD and dirty changes; do not modify them.
- Determine affected paths and contracts. Do not confuse a visible repository with an approved writable one. Exclude unrelated work explicitly.
- Apply compact Example Mapping: identify accepted behavior rules, a representative example and any meaningful failure/boundary case. Do not add an AC for every input example. Use existing requirements as evidence; do not invent new business decisions.
- Within the brainstorming session, ask only questions whose answers materially change behavior, scope, risk or verification. If the request is a defect rather than new behavior, propose `fix-bug`. If shared contracts, data migrations, authorization, rollout compatibility or unclear behavior create substantial risk, propose Standard/Extended instead and wait; do not silently continue as Quick.

**Persist:** initialize state.json immediately when the folder is confirmed, and write intent.md during Q1; record unresolved decisions and the actual baseline.

**Output (chat and intent.md):** current → desired behavior, relevant code and test references, affected scope, material assumptions/questions, and why Quick fits.

**Exit:** the behavior is clear, the scope is bounded, and no material decision remains unresolved. Otherwise stop at the relevant question or escalation proposal.

## Q2 — Compact implementation plan (Stop 1)

**Quality inputs:** Apply selected records from the [project knowledge protocol](../../../workflow/project-knowledge.md). Add practice IDs, actual code/stack rationale, relevant structural boundaries and verification to the plan; use proportionate detail. Reject unnecessary patterns/dependencies. No new scope without approval.

**Objective:** secure permission for a small complete change, with verification decided before edits.

**Read:** context-and-design, test-first, delegation-and-workspace and review-and-improvement practices before planning their respective activities.

**Do:** choose the simplest local pattern that satisfies the whole requirement; include necessary validation and affected consumers. Do not add speculative abstractions, dependencies, configuration or unrelated cleanup. Define a test-first seam or a precise alternative for non-testable/mechanical changes. Decide whether a bounded specialist builder is worthwhile; keep small investigations inline, never substitute self-review for independent review. Record exact target root and paths (mark uncertain paths as such, resolve before edits), branch strategy and safe checks.

**Required output — compact spec.md and plan.md:** use the templates in task-record.md. Keep ACs canonical in spec.md, reference IDs from plan.md; the following is an outline for the combined chat summary, not an extra file:

```markdown
### Quick plan — <task / revision>
- Current → desired: ...
- Relevant source: <root:path:symbol>
- AC-01: <observable result> (basis: <request/decision/contract>)
  - Example/check: <input → expected result; meaningful boundary if applicable>
- Change: <root, allowed paths, operation, existing pattern to reuse>
- Verification: <actual configured check/test command and expected evidence; or exception>
- Risks / exclusions / dependencies: ...
- Branch and local execution scope: ...
- Delegation / independent review: ...
```

Add ACs as necessary, not to meet a quota. Do not promise checks that are not configured. Persist all three current document revisions and state.json before the gate. Present the exact intent, spec and plan contract and ask for combined Stop 1 approval; wait for explicit confirmation. No test edits, source edits, branch creation, staging or delivery before applicable authority. If the plan changes materially, return to the affected approval.

**Exit:** approved scope, accepted ACs and checks are sufficient and feasible; permissions and limitations are understood. A required check that cannot run remains a delivery limitation, not a pass.

## Q3 — Implement one bounded change

**Objective:** deliver the accepted behavior with the smallest complete safe implementation.

**Read:** approved plan and local guidance; context-and-design, test-first and delegation-and-workspace practices. Give any builder the shared brief with AC IDs, allowed paths, canonical references and test seam.

**Do:**
1. Recheck Git baseline and conflicts before editing. Preserve user changes. Use the approved branch strategy only.
2. Where authorized and appropriate, create/update the observable test first, run it, and record its actual failure for the intended reason (RED). A passing characterization test or broken environment is not RED. Otherwise record why test-first is unsuitable and the alternative verification.
3. Implement the minimum complete behavior. Rerun the same test (GREEN); refactor only if needed and rerun affected checks. Do not weaken tests, remove safeguards or broaden scope to fix unrelated failures.
4. Inspect the resulting diff for scope, unrelated formatting, public contract effects and test coverage; run configured targeted checks. Reuse fresh evidence rather than repeating unchanged tests. If a worker was used, reconcile its real diff/results; a worker report is not itself proof.

**Persist:** checkpoint the slice and actual evidence in the plan journal and state before/after implementation and verification.

**Output:** changed files and purpose, AC-to-test mapping, actual commands/results, RED/GREEN or exception, limitations and any contract impact.

**Exit:** accepted implementation is present, required targeted verification has either real results or an explicit blocker, and no unauthorized change is included. Stop if scope expands or a material blocker prevents safe progress.

## Q4 — Independent review, verification and delivery (Stop 2)

**Quality review:** Independently inspect the actual diff against selected practice IDs and accepted design; record evidence and deviations, and separate unrelated findings from approved work.

Apply development-tools.md D/E: propose per-root Git and provider actions, verify actual remote results only after Stop 2, and request separate Stop 3 approval for exact issue tracker comment. Do not create an extra delivery artifact solely for these tools.

**Read:** review-and-improvement and test-first practices, shared quality and delivery procedure; delegation-and-workspace if contracts span areas.

**Do:** capture current review identity of the actual task diff, including relevant staged, unstaged and untracked content; dispatch a fresh independent reviewer with the ACs, changed paths, evidence and identity. Reviewer checks behavior, regressions, simplicity, security and tests; main agent verifies the result and snapshot. Repair findings within approved scope using the shared bounded review/test-fix loop; recheck and re-review affected changes. If independence cannot be established, label review pending. Assess security, documentation and integration applicability; perform required checks or report them unverified. Use the shared security sign-off rule for significant risk. Do not call an unrelated green build proof of the AC.

**Required final report (compact):**

| AC | Expected behavior | Actual check/evidence | Status |
|---|---|---|---|
| AC-01 | ... | command/result or direct verified observation | PASS / FAIL / UNVERIFIED |

Also report per-root change scope, RED/GREEN or exception, required check status (PASS/FAIL/NOT RUN/NOT APPLICABLE/UNVERIFIED), independent reviewer findings and snapshot freshness, security/docs impact, remaining limitations, and proposed delivery actions. Use READY FOR APPROVAL only when shared readiness conditions hold; otherwise report BLOCKED or NOT VERIFIED with next action.

Persist final AC evidence, review, delivery decisions and next action in the journal and state at each gate and after authorized actions.

**Exit:** no unresolved material findings, all required evidence and review current for readiness, or an honest blocked handoff. Wait at Stop 2 for exact delivery authority; Stop 3 for any external issue update. Never merge or deploy. If no delivery is requested, leave changes local.

## Visible execution progress
Follow the shared [monitoring protocol](../../../workflow/execution-monitoring.md) for Q1–Q4, including the actual executor and slice/worker status. Persist the fine-grained progress at authorized task-record checkpoints; do not change the approved plan contract or advance a gate merely to update status. Combine adjacent brief events without hiding approval or delegation boundaries.

## Lifecycle quality overlay (v2.4)
The [shared lifecycle selector](../../../workflow/lifecycle/README.md) applies within the existing stage IDs and gates: before intent/spec, resolve artifact authority, policy and owners; before plan approval include exact policy basis, proof commands and test protection; during each approved slice capture proof identity and reconcile actual diff; before review verify proof integrity and material drift disposition; before Stop 2 report local and remote/release status separately. Record in existing task artifacts only. No new mandatory tools or approvals except owner decisions required by actual policy and fresh approval for material scope changes.
