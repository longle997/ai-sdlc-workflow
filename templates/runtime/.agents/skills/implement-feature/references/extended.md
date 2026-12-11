# Extended — full Shift-Left for complex or high-risk features

## Operating contract

Use for significant new capability, uncertainty, architectural changes, security/data risk, cross-system compatibility or nontrivial rollout. Extended separates WHY, WHAT and HOW to avoid spending implementation effort on the wrong problem. Do not collapse its checkpoints into one approval, or use them as permission to deliver. Main agent owns decisions and integrated evidence; existing technical builders and reviewers remain scoped. No additional lifecycle agents or framework needed.

Read `../../../workflow/shared.md` and the applicable canonical practices under `../../../workflow/practices/` in full at their point of use. All shared safety, review, testing and delivery rules apply. Use [task-record.md](task-record.md): confirm one durable task folder, initialize state.json and write intent.md, spec.md and plan.md in stage order; keep all distinct approvals. At every gate show the actual content and record accepted revision and observed approval (or pending), current stage, root snapshot and next action. Do not treat previously accepted notes as authority for changed scope. If requirements or plan materially change, mark affected approvals and evidence stale and return to the earliest affected gate. Recheck live code and Git state on resume. Do not save secrets or raw sensitive logs.

## E0 — Establish task scope and evidence baseline (read-only)

Apply development-tools.md A/B: retrieve explicitly supplied issue if approved; capture per-root Git baseline; choose fresh approved index or direct source search and verify relevant paths against current source. Record tool evidence or fallback in existing stage output.

**Objective:** understand the task boundaries and prepare decision-driven discovery, not design the solution yet.

This is read-only preflight for [brainstorming.md](brainstorming.md); the substantive interview begins in E1. Do not turn E0 into a competing design stage.

**Read:** request or approved ticket, home/target AGENTS.md, applicable project rules, current source and tests, `context-and-design.md`, `discovery-and-coverage.md`, `delegation-and-workspace.md` from the practices directory.

**Execution:**
- Identify existing behavior, primary users/stakeholders, entry points, affected business domains and known constraints. Follow real paths/symbols and contracts to relevant callers/consumers; extend only when evidence justifies it. Label observed, inferred and unknown claims. Avoid selecting a design before agreeing on the problem.
- Map actual Git roots, writable/reference-only/excluded areas, paths, branch/HEAD, existing dirty changes, contract owners and available environments/checks. Identify cross-root dependencies and access limitations. Do not widen permissions or inspect unrelated sensitive code.
- Confirm task is new/changed behavior, not a defect needing `fix-bug`. Identify security, data integrity, compatibility, operational and rollout concerns that make Extended appropriate. Do not expand scope merely to address adjacent issues.
- Confirm task-folder ID, path and permission, initialize state.json only when authorized; otherwise pause. Record source, task identity, mode, root baseline, unresolved decisions and next gate.

**Required output:** evidence map (root/path/symbol and observation), root/scope matrix, key constraints and risk reasons, unresolved discovery topics, approved task folder.

**Exit:** enough source evidence and access to investigate the agreed problem; durable task folder authorized. Pause for missing required access or unresolved scope.

## E1 — Intent: WHY (separate confirmation)

**Objective:** reach agreement on the problem and success outcome before deciding the detailed behavior or implementation.

**First substantive activity — brainstorming:** execute [brainstorming.md](brainstorming.md) with the E0 baseline. Use E1 intent confirmation as the shared-understanding confirmation for this phase (one receipt, not duplicate gates). Continue unresolved specification/design questions in E2/E3 only when their prerequisites are settled.

**Read:** discovery-and-coverage, context-and-design, review-and-improvement practices. Use the baseline from E0.

**Execution:**
- Establish the user/business problem, current experience, desired outcome, affected users and value. Capture constraints, non-goals, expected impact and success signals; distinguish supported facts from assumptions. Do not assume that the ticket's proposed solution is the only answer.
- Apply the canonical brainstorming rounds; record material decisions, precise terms and scenario evidence. Do not manufacture uncertainty or silently accept a proposed default. Preserve the separate E2/E3 approvals.
- If a credible security/compatibility/data concern threatens the intent, surface it now and decide whether it belongs in scope. Do not hide unresolved questions by writing an optimistic intent.

**Required artifact — intent.md:**

```markdown
## Intent r1 — WHY
- Problem and affected user/stakeholder:
- Current behavior and supporting evidence:
- Desired outcome / success signals:
- Scope, constraints and non-goals:
- Accepted material decisions (basis and rationale):
- Remaining questions / risks (explicitly deferred only if nonblocking):
- Approval receipt: see state.json (do not edit document upon approval)
```

Persist intent.md and state before showing the actual intent and decision summary. Ask the developer to confirm this revision; wait. Do not proceed to specification until confirmed. This is neither plan approval nor permission to edit application files.

**Exit:** developer explicitly confirmed the exact intent, outcome and boundaries; record revision and confirmation. If rejected or materially changed, revise and re-confirm.

## E2 — Specification: WHAT (separate confirmation)

**Objective:** define all agreed externally observable behavior and compatibility guarantees, before choosing technical implementation.

**Read:** accepted intent, discovery-and-coverage, test-first and review-and-improvement practices; inspect relevant actual interfaces, tests, policy and data contracts.

**Execution:**
1. Decompose intent into user-visible behavior rules and existing mandatory invariants. Define stable AC IDs with accepted basis (ticket/decision/current contract). State clear observable results; do not encode the chosen implementation into ACs.
2. Use Example Mapping systematically. For each rule identify representative positive, boundary, denial, invalid input, empty/duplicate, failure/recovery, concurrent behavior, data integrity or compatibility examples where relevant. Consider roles, state transitions, error semantics, external dependencies, performance/operational constraints if actually required. Avoid artificial ACs or unnecessary combinatorial tests. Mark unsupported ideas out of scope; investigate credible hazards rather than dismissing them.
3. Define explicit boundaries: actors and authorization, inputs/outputs, observable errors, invariants, behavior that must remain unchanged, compatibility with existing clients/data, relevant constraints. Distinguish required external behavior from internal design decisions to be made in E3.
4. Ask remaining consequential decisions in dependency order; record decisions and basis. Do not make unilateral product/security decisions just to proceed. Where meaningful, use a small flow diagram or example table to reveal ambiguous branches; diagrams must agree with the ACs.
5. Map each AC to intended verification evidence and available test seams, including negative cases and integration checks. No tests/code edits during specification. If evidence cannot be obtained, explicitly identify the gap; do not promise future PASS.

**Required artifact — spec.md:**

```markdown
## Specification r1 — WHAT (based on Intent r1)
- Observable behavior and actors:
- Scope, invariants and preserved behavior:
- Compatibility / access / data / error constraints:
- Accepted decisions and exclusions:
- Unresolved questions and verification gaps:
- Approval receipt: see state.json (do not edit document upon approval)
```

| AC ID | Observable rule | Accepted basis | Verification example IDs / scenarios | Evidence seam |
|---|---|---|---|---|
| AC-01 | ... | ... | EX-01: Given / When / Then | ... |

Provide a compact behavior/permission or state table when multiple roles/states interact. Keep one authoritative AC list. A new example exercising unchanged behavior is not a new AC; a new/changed business rule requires confirmation of affected specification/intent.

Persist spec.md and state before showing the full specification revision and ask for explicit confirmation. Wait. Do not proceed to plan approval or implementation on an unconfirmed specification.

**Exit:** complete accepted AC set with credible verification coverage, explicit exclusions, material questions resolved and exact specification revision confirmed. Record it in state.json.

## E3 — Architecture and implementation plan: HOW (Stop 1)

**Quality inputs:** Apply selected records from the [project knowledge protocol](../../../workflow/project-knowledge.md). Add practice IDs, actual code/stack rationale, relevant structural boundaries and verification to the plan; use proportionate detail. Reject unnecessary patterns/dependencies. No new scope without approval.

**Objective:** translate confirmed behavior into the smallest complete safe architecture and an executable, scoped plan with clear verification and dependency ownership.

**Read:** confirmed intent/spec, local rules/skills and context-and-design, test-first, delegation-and-workspace, review-and-improvement practices.

**Execution:**
- Trace current architecture and identify real reuse opportunities. Compare materially different viable designs, their trade-offs, failure modes and compatibility/cost implications. Recommend one and justify why it satisfies the approved ACs with least necessary complexity. New dependencies, abstractions, persistence changes or architectural layers require actual justification, not anticipated future needs. No unrelated refactoring.
- Describe affected components and data/control flow. Use a small architecture/sequence diagram when interactions are complex; cite real source and label proposed changes. Include concrete root/path/symbol anchors and identify unknown paths that must be resolved before edits.
- Define shared contracts: API request/response and error behavior, authentication/authorization ownership, schema/types/nullability, constraints and migration compatibility, async/event semantics or infra inputs/outputs as applicable. Record owner/consumer, existing → proposed, compatibility assumptions and verification. Specify staged backward-compatible transitions where needed, migration/rollback and safe deployment/merge order separately from implementation order. Never run production migrations or Terraform apply under this plan.
- Create a risk register focused on credible data loss, permissions, security, failure/retry, availability, compatibility and rollout consequences. Give mitigation, validation and residual risk; distinguish mandatory guards from optional improvements. Identify any required dedicated independent security review/human sign-off under shared rules.
- Split the work into small complete behavior slices tied to ACs. Set dependencies, expected changes, allowed write paths, concrete owner, test seam and exact configured checks. Decide when workers may run in parallel (only disjoint paths, settled contracts and supported isolation) or must wait. Use a dependency graph or ordered table; no fixed SQL/BE/FE order by default. Integration verification and independent reviewers must be planned before implementation.
- Define test-first strategy per slice; credible negative/boundary/regression and cross-root contract evidence, required test suites and safe environment. Where genuine RED is unsuitable or impossible, document why and alternative direct evidence. Do not invent commands or test capabilities. Identify unavailable checks and delivery consequences.
- Set per-root Git branch strategy, allowed local actions, existing dirty work isolation, expected MR targets, documentation impact and manual dependencies. Explicitly identify exclusions and privileges that need separate authorization. Check implementation plan covers every approved AC without additional business requirements.

**Required artifact — plan.md contract:**

```markdown
## Plan r1 — HOW (Intent r1 / Spec r1)
### Current architecture and evidence
### Selected design and trade-offs / reuse rationale
### Contracts, invariants, compatibility and rollout
### Risk and mitigation register
### Slices, dependencies, owners and write scope
### Verification strategy, environment and missing checks
### Git / documentation / delivery proposal and exclusions
### Stop 1 approval receipt: see state.json
```

| Slice | ACs | Root / paths / symbols | Intended change | Dependencies | Builder / exclusive scope | Test seam and expected evidence |
|---|---|---|---|---|---|---|
| S1 | AC-01 | ... | ... | none | ... | ... |

| Contract / risk | Owner + consumers | Current → proposed | Compatibility / mitigation | Check / rollout dependency |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

| AC | Slice(s) | Planned positive/negative checks | Integration/manual evidence | Known limitations |
|---|---|---|---|---|
| AC-01 | ... | ... | ... | ... |

Persist plan.md contract and state before presenting the actual plan revision and outstanding risks/limitations for Stop 1. Wait for explicit developer approval of exact local edits/checks and branch strategy. No source/test edits before this gate. Unresolved material design choices block approval; approved exceptions cannot weaken safety or be called PASS.

**Exit:** explicit Stop 1 approval recorded; AC coverage, contracts, dependencies, owner/write scope, test strategy, review and delivery constraints actionable and aligned with confirmed intent/spec.

## E4 — Incremental implementation and evidence (separate confirmation)

**Objective:** implement approved behavior in dependency-ready slices, validate integrated results and produce current implementation evidence before final independent review.

**Read:** approved plan/spec and relevant local rules, context-and-design, test-first, delegation-and-workspace. Workers receive exact canonical paths, accepted revision, actual baseline and AC-linked scope using the shared brief.

**Execution:**
1. Reconcile current root identities, branches and dirty state with approved baseline. Preserve unrelated work. If drift invalidates scope or contract decisions, return to the affected gate before edits. Execute only approved local branch actions.
2. Start only dependency-ready builders or justified bounded inline work. Keep overlapping work sequential. Do not launch all agents automatically; no worker can authorize extra scope. Parent inspects actual outputs and resolves conflicts/contract compatibility, rather than trusting summaries.
3. For each observable behavior slice, use genuine RED before production changes where suitable and permitted; exact command, assertion and actual intended failure. If RED is not possible, document the reason and direct alternative; setup failures or a passing characterization test are not RED. Implement the smallest complete solution, run GREEN, optionally refactor locally and retest. Never loosen tests to match incorrect code, delete safeguards or introduce unrelated changes.
4. Check slice diff against approved paths and ACs, inspect real callers/consumers and error behavior, run configured targeted tests and record results/snapshot. Reconcile shared contracts at dependency boundaries. Stop for material scope/behavior/contract changes and return to the earliest affected approval; routine in-scope corrections still need fresh evidence.
5. After all slices, run configured regression, lint/type/build and integration checks as applicable; verify each AC, migration compatibility and cross-root interfaces. Check meaningful negative cases and preserved behavior. Distinguish baseline failures, introduced failures and missing environment. No live system changes or secret access. Record unresolved gaps honestly.
6. Assess docs impact and update only approved documentation via the relevant role if needed; perform final security assessment and arrange required dedicated independent security review/sign-off. Changes to AI rules/skills require separate approval. Do not start final independent code review until implementation evidence confirmation below. Preliminary self-checks are not independent review.

**Required artifact — plan.md execution journal:**

| Slice / ACs | Actual changed files and behavior | RED / exception | GREEN and broader checks | Root snapshot / blockers |
|---|---|---|---|---|
| ... | ... | command + actual reason | command + actual result | ... |

| AC | Approved expected behavior | Actual observed evidence | Status (PASS/FAIL/UNVERIFIED) |
|---|---|---|---|
| AC-01 | ... | ... | ... |

Record actual per-root diffs, contract impacts, integration results, security/docs status and outstanding manual steps. Update plan.md journal and state.json after slices and meaningful changes; retain evidence of superseded revisions without calling them current. Persist implementation evidence revision and snapshot in state before showing implementation summary and evidence to developer and request explicit confirmation to proceed to final independent review. Wait. This confirmation is not a review verdict or delivery permission. Material unresolved failures/gaps block readiness; seek resolution or agree on a clearly blocked handoff rather than misstate completion.

**Exit:** all approved slices reconciled, actual evidence and limitations presented, exact implementation revision confirmed for review. If not confirmed, resolve feedback within scope or revisit prior approvals.

## E5 — Independent system review and final verification

**Quality review:** Independently inspect the actual diff against selected practice IDs and accepted design; record evidence and deviations, and separate unrelated findings from approved work.

**Objective:** independently challenge the confirmed implementation and prove current final changes satisfy the approved feature, including interactions across roots.

**Read:** confirmed specification/plan/implementation, review-and-improvement, test-first, delegation-and-workspace and shared quality procedure.

**Execution:**
- Capture actual review identity per affected root: HEAD and relevant staged/unstaged/untracked content with a bounded scope and user-owned changes identified. Use reproducible digest or exact before/after comparison per shared practice; HEAD alone insufficient. Never leak secrets.
- Dispatch fresh distinct technical reviewer(s) with exact identity, ACs, contracts, relevant callers, evidence and read-only scope. Require inspection of actual code, not only builder summaries; independent review covers correctness, failure paths, regression, security, data integrity, minimality, maintainability, test quality and relevant compatibility. Reviewers report severity, path/line, evidence, consequence, fix suggestion, affected ACs and verdict. No edits or outsourced verdicts. Main agent checks actual dispatch and unchanged snapshot; if unavailable, mark review pending and request independent human/fresh-agent review.
- Main agent reconciles local review findings with the full feature: producer/consumer mismatch, schema vs ORM, infra vs runtime config, authorization, compatibility and deployment dependencies. Perform required independent security review/sign-off when applicable; record scope and actual outcome. Verify tests actually exercise the claimed behaviors; a green build or mocks alone do not prove integration. Mark missing runtime evidence as NOT RUN/UNVERIFIED and give concrete verification instructions.
- Route material findings to builders within approved scope, record disposition and rerun affected checks/reviews on the new snapshot. Bound repair/review loops as shared instructions require. If material changes alter the confirmed implementation evidence, present updated evidence for confirmation again before final independent review; if accepted intent/spec/plan changed, return to earliest affected gate. Do not keep looping or bury disagreement in a green summary.

**Required artifact — plan.md review journal:**

| Finding | Severity | Root:path:line and evidence | Impact / AC | Resolution and recheck |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

Record reviewer identity/dispatch evidence when available, actual review snapshot and freshness check, final AC evidence table, security and integration outcomes, required checks and limits, and residual risks. No unresolved material finding or required unverified check permits readiness.

**Exit:** independent review and all required evidence current for delivery readiness, or explicit blocked/unverified handoff. Confirm relevant snapshots before proceeding; no readiness claim from prior approvals alone.

## E6 — Final evidence and delivery (Stop 2)

Apply development-tools.md D/E: propose per-root Git and provider actions, verify actual remote results only after Stop 2, and request separate Stop 3 approval for exact issue tracker comment. Do not create an extra delivery artifact solely for these tools.

**Objective:** make the entire feature reviewable and transferable across sessions without relying on chat history.

**Required final output:**

```markdown
# Extended feature result — <task>
- Readiness: READY FOR APPROVAL / BLOCKED / NOT VERIFIED
- Approved intent/spec/plan and implementation revisions (task folder and exact artifact identities):
- Outcome vs approved goal; key decisions and non-goals:
- Per-root actual changes and current snapshot:
- Complete AC-to-evidence matrix (no omitted accepted ACs):
- Test-first evidence/exceptions and exact required check results:
- Independent review findings/disposition and snapshot freshness:
- Cross-root compatibility, security and documentation assessment:
- Residual risks, manual verification, migration/rollback and rollout dependencies:
- Proposed delivery actions per root, branch, scoped files and MR target:
- Next action / blockers:
```

Keep plan.md journal and state.json current, including approvals and exact next action. Show remaining failures, NOT RUN or UNVERIFIED checks even if user is willing to accept an exception. Follow shared readiness policy and Stop 2 for exact delivery authority; before approved delivery recheck relevant snapshot and isolate task files. Never merge, deploy, mutate cloud/data, or update an external issue implicitly. Stop 3 separately authorizes the exact external issue update. If the developer only wants local changes, leave them intact and report delivery not performed.

Use the task templates as the authoritative document format; adapt these stage outlines into their respective documents or journal sections. Persist every stage transition, approval, blocker and actual delivery/issue result. No additional stage artifact files are required.

## Visible execution progress
Follow the shared [monitoring protocol](../../../workflow/execution-monitoring.md) for E0–E6, including the actual executor and slice/worker status. Persist the fine-grained progress at authorized task-record checkpoints; do not change the approved plan contract or advance a gate merely to update status. Combine adjacent brief events without hiding approval or delegation boundaries.

## Lifecycle quality overlay (v2.4)
The [shared lifecycle selector](../../../workflow/lifecycle/README.md) applies within the existing stage IDs and gates: before intent/spec, resolve artifact authority, policy and owners; before plan approval include exact policy basis, proof commands and test protection; during each approved slice capture proof identity and reconcile actual diff; before review verify proof integrity and material drift disposition; before Stop 2 report local and remote/release status separately. Record in existing task artifacts only. No new mandatory tools or approvals except owner decisions required by actual policy and fresh approval for material scope changes.
