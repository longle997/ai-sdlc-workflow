---
name: enhance-ui
description: Audit the running local frontend, propose evidence-backed UI/UX improvements, obtain design approval, implement incrementally, and verify rendered behavior.
---

# Enhance UI — browser-driven visual and UX engineering

## Execution monitoring (required)

Read [execution-monitoring.md](../../workflow/execution-monitoring.md) at invocation. Announce actual stage, mode and executor; report meaningful stage transitions, real worker dispatch/return, evidence, blockers, approval waits and final outcome using its stage map. This does not change this skill’s scope, read/write permissions, delegation rules or gates. No invented worker/model or live telemetry. If required reference is missing, disclose the setup defect and use only the workflow’s permitted bounded actions; do not claim full compliance.

Explicit invocation only. Accept a page, journey, issue or goal; no mode required. A request to audit only ends with the proposal without editing. The native main agent coordinates; reuse existing UI builder/reviewer. Do not add a designer agent or external framework. Use the confirmed workflow home, not the current terminal directory, to resolve references. Read home AGENTS.md, relevant FE and dependency-root guidance and [shared workflow](../../workflow/shared.md) in full. All shared safety, independent review, evidence and delivery gates apply; this skill specializes discovery and verification. Before Stop 1, the only exception to read-only planning is explicitly approved local process startup, isolated browser interactions and sanitized evidence capture; no application code/config edits, real data writes or installs.

## Required inputs and capabilities

- Requested routes/journeys, user goal, scope, expected behavior, design system, selected viewports and accessibility target; ask only material unresolved questions after inspecting actual project.
- Writable FE root and approved related roots, exact startup/check commands, local/test data and auth approach, local origin, artifact location, browser adapter from installed AGENTS.md. Recheck live availability; do not install missing tooling or bypass permission/network restrictions. Use the selected adapter’s recorded invocation; read relevant approved canonical vendor skill instructions when applicable. For native/CLI/MCP/API use actual supported tools; no fabricated commands.
- Agent must be able to navigate, interact, resize/inspect rendered UI, capture AND view screenshots. If any required capability or local app access is missing, report BLOCKED and request safe setup remediation. Offer source-only findings as explicitly unverified suggestions only if developer agrees; they do not fulfill visual audit or completion. Do not implement a redesign through this workflow without baseline evidence. Never substitute an accessibility tree or generated image for a real screenshot.

## Execute sequentially

| Stage | Read before activity | Required result / gate |
|---|---|---|
| U0/U1 — scope, local startup, baseline | [browser-audit](references/browser-audit.md) | Running local target, actual screenshot/journey baseline, recorded conditions |
| U2 — audit | [design-principles](references/design-principles.md), [responsive-accessibility](references/responsive-accessibility.md) | Prioritized findings tied to evidence and user impact |
| U3 — proposal | [design-proposal](references/design-proposal.md) | Design concept, measurable ACs, scope, verification plan; **Stop 1 approval** |
| U4 — implementation | [visual-verification](references/visual-verification.md), relevant design/accessibility references | Incremental approved changes with browser feedback and real checks |
| U5 — independent review and verification | [visual-verification](references/visual-verification.md), [responsive-accessibility](references/responsive-accessibility.md) | Comparable before/after evidence, AC results, snapshot-bound independent review |
| U6 — acceptance and delivery | [visual-verification](references/visual-verification.md), shared.md | Developer accepts visual result; separate Stop 2 for authorized delivery and Stop 3 for issue update |

Load shared engineering practices at each activity using shared routing: discovery/coverage for user goal/ACs; context/design for existing components and smallest complete change; delegation/workspace for roots and workers; test-first for behavioral test seams/checks; review/improvement for approvals and independent review. Do not read unrelated technical rules/skills. UI-specific instructions supplement, not weaken, shared rules. Keep mandatory rules; if instructions conflict, stop for clarification. No skipping approval because a design appears obvious.

## Progress and outputs

At each stage report findings and exit status. Do not dump lengthy boilerplate. Keep one concise approved task note for complex/multi-session work, following shared.md; otherwise chat and approved local evidence paths suffice. Use IDs UI-01 for findings, AC-01 for accepted outcomes, and slices for implementation. Trace finding -> AC -> file/slice -> observed check -> independent review. Preserve baseline conditions, actual screenshot paths, run commands, sanitized data, and scope/approval revision; no sensitive payloads. Use actual image evidence in the response where the host supports it; otherwise point to locally viewable artifact paths and disclose presentation limitation. A design sketch/wireframe is not actual output evidence.

Stop if missing material decisions, unsafe environment, inaccessible screenshots, changed scope, unresolved critical findings or required checks unavailable. No more than three automated implementation/review repair rounds per affected area; don't loop visual refinements indefinitely. Reopen Stop 1 for material design/behavior/scope changes. On resume verify current roots, baseline validity, approved revision, and evidence freshness; rerun affected observations. Do not mark partial work as complete. No commit/push/MR/issue changes until applicable shared approvals. Do not deploy, update AI instructions, add dependencies, or run real-data mutations under this skill.

## Project knowledge (v2.5)
Use [project knowledge](../../workflow/project-knowledge.md) for relevant project-owned technical references; load only matching local guidance. No runtime retrieval or writes to knowledge. Preserve this skill’s existing read-only or approved browser/write boundaries.
