# Standard — normal feature development (default)

## Operating contract

Use for ordinary features requiring meaningful discovery, design or coordinated changes. Standard combines requirements and plan approval into Stop 1, but requires distinct analysis outputs before that gate. Do not turn it into Extended paperwork or a Quick shortcut. The main agent owns decisions, scope, evidence and integrated outcome; specialists own assigned work only.

Read `../../../workflow/shared.md` and applicable canonical practices under `../../../workflow/practices/` in full before their activities. Follow common safety, approval, test-first, independent review and delivery rules. Use [task-record.md](task-record.md) for every feature: confirm the folder, initialize state.json and persist each stage document and execution checkpoint. No competing single note. Escalate to Extended with developer agreement if major security/data/compatibility risk, unresolved architecture or rollout complexity requires separate intent/spec gates. Preserve already agreed facts; never silently change level.

## S1 — Evidence-first discovery

Apply development-tools.md A/B: retrieve explicitly supplied issue if approved; capture per-root Git baseline; choose fresh approved index or direct source search and verify relevant paths against current source. Record tool evidence or fallback in existing stage output.

**Objective:** understand the problem, current behavior and real project constraints before proposing a solution.

**First activity — brainstorming:** run [brainstorming.md](brainstorming.md) after minimal intake, using the following discovery activities as factual inputs. Do not conduct a second duplicate interview. Confirm the consolidated understanding before S2; Stop 1 remains separate.

**Inputs:** request/ticket, home and relevant AGENTS.md, applicable local rules/skills, existing contracts, tests, source and Git state. Load `context-and-design.md`, `discovery-and-coverage.md` and `delegation-and-workspace.md` from the practices directory.

**Execution:**
- Establish who needs the feature, why, current behavior and desired measurable outcome. Identify the source of every important claim (ticket, developer decision, actual source, test or approved contract). Mark facts, inferences and unknowns separately.
- Trace the relevant entry point → business logic → persistence/external boundary → consumer, only as applicable. Inspect existing patterns, validation, permissions, error behavior, tests and dependencies. Record root/path/symbol references, not generic framework assumptions. Extend inspection only for concrete unresolved dependencies.
- Build an impact map: included writable, reference-only and excluded roots; actual branch/HEAD, dirty changes and relevant checks. Identify the producer and consumer of each affected contract. Do not touch unrelated work.
- Use the canonical brainstorming decision rounds to resolve material behavior decisions; record confirmed terminology and examples and their evidence. Continue newly discovered material questions in S2/S3 without repeating resolved questions.
- Distinguish defect vs new behavior, accepted requirement vs idea, and business uncertainty vs technical choice. If this is a defect propose `fix-bug`. Record scope and non-goals; do not expand the feature merely because adjacent code could be improved.

**Persist:** initialize state.json immediately when the folder is confirmed, and write intent.md during S1.

**Required output:** problem and outcome, evidence map (root/path/symbol and finding), affected components/contracts, material questions/decisions and exclusions. Show only useful evidence, not a transcript of every search.

**Exit:** material behavior decisions resolved or explicitly excluded, enough evidence to describe current and target behavior, affected roots identified. Pause for unresolved choices or access blockers before planning.

## S2 — Define observable behavior and coverage

**Objective:** convert agreed requirements into a complete, testable specification without inventing scope.

**Read:** discovery-and-coverage and test-first practices. Use the decision log from S1.

**Execution:**
- Define the primary user story or outcome. Extract distinct business rules and existing mandatory contracts; assign stable AC IDs and a basis for each. State observable results, not implementation details (e.g., rejected unauthorized request, not "add an if statement").
- Apply Example Mapping: positive flow, relevant empty/invalid/boundary/failure inputs, permissions, data integrity and compatibility. Associate scenarios with ACs rather than creating artificial requirements. Investigate meaningful hazards; record irrelevant categories as such only where useful.
- Identify what existing behavior must remain unchanged. Document non-goals, assumptions, dependencies and open questions. Resolve material uncertainty with developer before accepting a plan.
- Select a verification seam for each AC. Prefer existing public behavior seams rather than private implementation details; label manual or unavailable evidence honestly. Do not introduce tests or source edits during this stage.

**Persist:** write spec.md from its template; reference intent revision and update state.

**Required output:**

| AC ID | Accepted behavior and basis | Verification examples (given/when/then or input → output) | Proposed evidence |
|---|---|---|---|
| AC-01 | ... | positive case; relevant denial/edge case | actual test seam / manual check |

Include scope, non-goals, and material decisions separately. Maintain one authoritative AC list throughout the task. Add a new example without reopening approval only if it does not alter the accepted behavior. Material new or changed ACs require renewed approval.

**Exit:** every accepted behavior has a stable ID, accepted basis and credible means of verification or a named gap; no open material specification question.

## S3 — Technical design and implementation plan (Stop 1)

**Quality inputs:** Apply selected records from the [project knowledge protocol](../../../workflow/project-knowledge.md). Add practice IDs, actual code/stack rationale, relevant structural boundaries and verification to the plan; use proportionate detail. Reject unnecessary patterns/dependencies. No new scope without approval.

**Objective:** make the implementation understandable, minimal, safe and independently verifiable before writes.

**Read:** context-and-design, test-first, delegation-and-workspace, review-and-improvement practices and applicable technical rules/skills.

**Execution:**
1. Find existing reusable code and installed platform capabilities. Select the smallest complete maintainable approach; compare alternatives only where the choice has real consequences. Explain why new abstractions, dependencies, public interfaces or broad refactors are necessary, if any. Avoid YAGNI violations and preserving unsafe patterns blindly.
2. Define affected contracts where applicable: API request/response, status/error behavior, validation, auth, data types/nullability, schema and migration compatibility, infrastructure inputs/outputs. Cite current contracts and record proposed changes, owners and consumers. Include backward-compatible rollout and separate merge order if needed; no production actions authorized.
3. Split into complete observable behavior slices rather than unrelated layer-wide work. For each slice identify AC IDs, root/paths/symbols, intended operations, dependencies, test seam, owner and exclusive write scope. Confirm test policy and exact local commands. Plan RED/GREEN where appropriate, broader regression and integration checks, and relevant negative cases. Explain exceptions and alternative checks; do not fabricate commands.
4. Decide delegation based on value and dependency, not the number of agents available. Parallelize only disjoint approved paths with settled contracts and verified host support. Define integration reconciliation and independent reviewer route; identify any required separate security review/sign-off. Plan documentation changes only when relevant.
5. Record assumptions, material failure modes, safety constraints, rollback or manual dependencies when meaningful, branch/target strategy and expected delivery per root. Specify which required checks may be blocked by environment and how that affects readiness.

**Required plan (plan.md contract):** use the canonical template and keep ACs in spec.md. This outline is the combined chat summary, not an extra record:

```markdown
# Standard plan — <task / revision>
## Objective, current behavior and source evidence
## Accepted AC table and verification examples
## Non-goals and decisions (with basis)
## Design and existing pattern/reuse rationale
## Contracts and dependencies (if applicable)
## Implementation slices and allowed paths
## Verification, risks, manual dependencies and delivery scope
```

| Slice | ACs | Root and paths/symbols | Change/reuse | Depends on | Owner/write scope | Test seam and expected outcome |
|---|---|---|---|---|---|---|
| S1 | AC-01 | ... | ... | none | ... | ... |

Persist all three document revisions and state before the gate. Present intent, ACs and plan together, with actionable questions if any. **Stop 1:** obtain explicit approval of this revision and local actions; no source/test edits or branch creation before approval. Approval does not authorize deployment, external issue changes or destructive/privileged commands.

**Exit:** accepted ACs, bounded paths, contracts, dependencies, owners, verification and risks are sufficiently defined; explicit approval recorded. Return to the affected decision/plan if material changes emerge.

## S4 — Implement behavior slices and gather evidence

**Objective:** implement the approved plan with verifiable, incremental changes.

**Read:** approved plan/ACs, local rules and relevant practices (context-and-design, test-first, delegation-and-workspace); include canonical paths and accepted revision in every worker brief.

**Execution:**
- Confirm live root identities, Git state and approved branch strategy. Do not overwrite user-owned dirty changes. If baseline drift affects accepted design, pause and reconcile.
- For each dependency-ready slice, send the shared brief to the relevant builder, or perform the scoped work inline if allowed and justified. Specify paths, ACs, contracts, exclusions and test seam; require actual commands/results and blockers. Do not send entire transcripts or duplicate instructions.
- Before production edits for observable behavior, run the permitted meaningful test to observe intended RED; record exact command/assertion/failure. Then make the smallest complete change and run GREEN. Refactor only for justified local improvement; retest. Record test-first exceptions precisely; use appropriate characterization/static/migration/contract verification instead. Do not weaken tests to make them pass.
- After each slice, compare actual changes with allowed scope and approved contracts; inspect relevant consumers, failure handling and edge cases. Reconcile worker results against live source and check evidence. Report any material new requirement or change in contract/paths for reapproval before implementing it.
- Run targeted checks and checkpoint each slice in plan.md journal and state.json at meaningful transitions. Identify introduced failures separately from pre-existing failures; bound automatic fixes to the shared limit. Avoid rerunning current unchanged evidence without reason.

**Persist:** record each slice start/end, checks and blockers using the task-record protocol.

**Required output per slice:**

| Slice / ACs | Changed files | RED result or reasoned exception | GREEN / other check | Remaining issues |
|---|---|---|---|---|
| ... | root:path | command + actual reason | command + result | ... |

Use actual observable results, not proposed output. Keep evidence associated with current root and relevant revision.

**Exit:** approved slices complete or explicitly blocked, actual changes reconciled, relevant evidence recorded. A material gap cannot be treated as completion.

## S5 — Integrated verification and independent review

**Quality review:** Independently inspect the actual diff against selected practice IDs and accepted design; record evidence and deviations, and separate unrelated findings from approved work.

**Objective:** verify the feature as a whole and inspect the actual final change independently.

**Read:** test-first, delegation-and-workspace, review-and-improvement and shared quality procedure.

**Execution:**
- Trace each accepted AC to changed behavior and current evidence. Execute configured affected regressions, lint/type/build and integration checks as needed. Verify producer/consumer contracts across roots (e.g., FE/BE payload, migration/ORM, runtime/infra configuration). Local green checks do not establish integrated behavior. If environment access is missing, label the relevant AC/check unverified and give a reproducible manual verification step.
- Inspect diff scope, existing behavior preservation, data/permission safety, unintended configuration changes and documentation impact. Invoke docs-sync if affected or uncertain and security reviewer/sign-off as required by shared rules. Keep AI instructions unchanged without separate authorization.
- Capture actual per-root review identity, including relevant staged/unstaged/untracked content. Dispatch fresh independent reviewer(s) with the exact scope, contracts, ACs, evidence and identity. Request severity, path/line, supporting evidence, consequence and recommendation for each finding; reviewers do not edit. Main agent verifies dispatch and snapshot freshness after results.
- Route material findings to builder within approved scope; rerun affected verification and independent review for new snapshots. Bound review/test-fix cycles per shared procedure. Escalate material disagreements or scope changes rather than hiding findings. If independent review unavailable, obtain a separate review or mark pending.

**Persist:** record integrated checks, AC results, review snapshot and findings in plan.md journal and state.json.

**Required output:** AC evidence matrix, required checks with real results, current review identity and reviewer findings/disposition, cross-root compatibility results, security/docs assessment, residual limitations.

**Exit:** no unresolved material findings; all required evidence current for readiness. If not, stop and prepare blocked/unverified handoff. Do not classify an exception as PASS.

## S6 — Deliver an inspectable result (Stop 2)

Apply development-tools.md D/E: propose per-root Git and provider actions, verify actual remote results only after Stop 2, and request separate Stop 3 approval for exact issue tracker comment. Do not create an extra delivery artifact solely for these tools.

**Objective:** give the developer sufficient evidence to review, test or authorize delivery without reconstructing the conversation.

**Final report:**

```markdown
# Feature result — <task>
- Readiness: READY FOR APPROVAL / BLOCKED / NOT VERIFIED
- Outcome and important decisions:
- Changes by root (files, behavior, contract impacts):
- AC evidence matrix (every accepted AC; expected, actual evidence, status):
- Test-first evidence or exceptions; required checks and exact results:
- Independent review (scope/identity, findings, resolutions, remaining issues):
- Integration, security and documentation:
- Manual checks, residual risks, rollout/merge dependencies:
- Proposed delivery (exact roots, branches, task files, MR targets/actions):
```

Report actual PASS/FAIL/NOT RUN/NOT APPLICABLE/UNVERIFIED; distinguish intended work from completed work. Update plan.md journal and state.json at each gate and after actual authorized delivery/issue actions. At Stop 2 request exact authorized delivery actions only; if not ready, report blockers and any policy-compatible draft handoff explicitly. Follow shared Stop 3 for external issue comments. No implicit commit/push, MR merge or deployment.

## Visible execution progress
Follow the shared [monitoring protocol](../../../workflow/execution-monitoring.md) for S1–S6, including the actual executor and slice/worker status. Persist the fine-grained progress at authorized task-record checkpoints; do not change the approved plan contract or advance a gate merely to update status. Combine adjacent brief events without hiding approval or delegation boundaries.

## Lifecycle quality overlay (v2.4)
The [shared lifecycle selector](../../../workflow/lifecycle/README.md) applies within the existing stage IDs and gates: before intent/spec, resolve artifact authority, policy and owners; before plan approval include exact policy basis, proof commands and test protection; during each approved slice capture proof identity and reconcile actual diff; before review verify proof integrity and material drift disposition; before Stop 2 report local and remote/release status separately. Record in existing task artifacts only. No new mandatory tools or approvals except owner decisions required by actual policy and fresh approval for material scope changes.
