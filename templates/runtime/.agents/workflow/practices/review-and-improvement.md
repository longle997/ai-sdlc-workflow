# Independent review, decision handoff and evidence-based improvement

Use at existing plan/review/delivery checkpoints. This reference adds no approval stages.

## Make approval inspectable

At Stop 1 show accepted behavior, file-level changes/slices, dependencies, check seams, risks, unknowns and allowed paths. For Extended, show the actual accepted intent and complete specification revision at their existing confirmations. Approval applies to the exact content; material changes return to the earliest affected gate. Do not ask the owner to re-approve unchanged facts or imply silence is consent.

## Review the actual result

Before dispatch, capture a review identity per affected root: HEAD plus exact task-relevant staged/unstaged changes and relevant untracked path/content, with a bounded list of affected files and any user-owned changes. Prefer a reproducible digest of that non-secret payload (e.g. SHA-256 using an available safe local tool). If hashing is unavailable, compare the actual captured content before and after; if identity cannot be verified, report review pending. HEAD or filename list alone is not enough. Never export sensitive contents into a task note or external service.

Dispatch a fresh distinct reviewer with actual source/diff, accepted behavior, review identity and current verification. Reviewer reads the changes and affected callers, tests, compatibility, security and risks independently; no editing or outsourcing its verdict. Report severity, path/line, concrete evidence, consequence and recommended fix. Main agent verifies dispatch from host evidence and rechecks identity after return. Any relevant changes require new checks and fresh review of the affected scope. No readiness claim if independence, snapshot or required evidence is unverified. Respect the existing bounded repair rounds. If a separate agent cannot be dispatched, request fresh independent human or agent review with the actual snapshot; label pending until evidence exists.

At delivery show every AC or bug outcome, results and gaps, current review identity, relevant root diffs and intended delivery actions. Failed or missing checks never become green by approval.

## Optional integrations and learning

External tools (code graphs, brainstorming/testing helpers) are optional, require user selection, verified capabilities and approved data/network access. Do not install or invoke them automatically; built-in practices work without them. Use tool output as a lead verified against source.

When the developer explicitly asks to improve the kit or local instructions, inspect only supplied/authorized task evidence. Identify durable issues with evidence; distinguish one-off project details from reusable guidance. Prefer structural prevention (types, guards, regression tests) over more prose where feasible. Repeated independent failures strengthen a proposal; a single serious safety/data defect warrants action. Suggest target, change and a check that would catch the past mistake. No automatic reflection stage, new command, transcript crawling or self-modification. Changes to shared rules/skills require separate approval.

## Lifecycle review and feedback (v2.4)
Use [review and release](../lifecycle/review-and-release.md) for structured passes, severity, plan compliance, proof integrity and explicit PR feedback continuation. Apply [maintenance feedback](../lifecycle/maintenance-feedback.md) only for supplied incidents or explicitly requested retrospective; configuration changes use [agent evaluation](../lifecycle/agent-evaluation.md) after approval. No self-modification or automated production actions.
