# Behavior-driven test-first development

Default for authorized feature behavior changes and reproducible bug repairs when a suitable test seam and permitted runner exist. Apply in Quick as well as Standard/Extended; depth scales with risk. No test edits during planning.

## Before editing

Select a public or observable test seam already supported by the project (unit, component, API, integration or contract). Map it to accepted AC or the bug symptom. Cover credible denial, invalid input, integrity or compatibility consequences. Prefer one complete behavior slice at a time. Record existing baseline failures separately.

## Execute a slice

1. RED: add/update a meaningful test for the agreed behavior and run it before changing production code. Capture exact command, relevant assertion and actual failure. Confirm failure is because the behavior is missing/broken, not setup, compilation, flaky timing or a wrong test expectation. A test passing immediately is useful characterization, not RED; reconsider the change.
2. GREEN: make the smallest complete safe change, rerun the same test and record the outcome. Do not disable checks, weaken assertions or adjust accepted expectations just to get green.
3. REFACTOR: only if it improves the approved change; retain behavior and rerun affected checks. Optional, not a license for unrelated cleanup.
4. Repeat for the next approved slice, then run affected regression, lint, type/build and integration checks as configured. Avoid redundant tests for equivalent inputs; parameterize where helpful.

## Exceptions and evidence

For documentation, mechanical renames, configuration or behavior-preserving refactors use relevant pre/post, static or characterization checks rather than artificial failing tests. SQL/infra use safe existing migration/plan/contract seams where practical; never apply to production. If the suite, permissions or environment make RED impossible, record exactly why and propose a direct alternative. A missing test seam does not justify claiming PASS or delivering risky code unverified.

Evidence per slice: AC/symptom | root and snapshot | check and exact command | RED result/reason or exception | GREEN result | broader checks | limitations. No invented test output. Reuse current evidence only when relevant code, dependencies and environment remain unchanged. Bug outcomes follow the fix-bug skill; a passing build is not a regression check.

## Proof integrity (v2.4)
Use [verification controls](../lifecycle/verification-controls.md) to capture frozen proof identity after meaningful RED (or baseline GREEN), verify unchanged checks/selection after fix, and escalate legitimate test corrections before weakening or replacing proof. No new test edit authority, no artificial RED for refactor.
