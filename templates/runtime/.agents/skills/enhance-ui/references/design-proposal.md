# U3 — design proposal, acceptance criteria and approval

## Objective

Agree on what to change and how to verify it before touching application code. Read the shared discovery/coverage, context/design, delegation/workspace, test-first and review/improvement practices. Inputs: actual baseline images, audit findings, existing components/tokens, user goal and scope.

## Procedure

1. Summarize current behavior and highest-value findings. Ask only material product/design decisions that cannot be inferred from approved conventions. Offer a recommendation with actual trade-offs; do not make developer choose trivial CSS details. Resolve critical dependencies first. Preserve functionality and content unless explicitly requested otherwise.
2. Propose a visual concept matched to existing brand/design system. For meaningful layout or interaction changes, show a labeled annotated screenshot, simple wireframe/diagram or side-by-side concept using approved artifact location; distinguish actual baseline from proposed mock. For small fixes a targeted description and measured target are sufficient. No application source modifications, prototyping in production code or changes to design tokens before approval. Do not claim mock matches rendered app. If host cannot show mock images, supply inspectable text/diagram and disclose limitation.
3. Map each accepted finding to an observable behavior rule (AC), not merely implementation action. Use Example Mapping: include positive examples, important boundary cases and regression checks, not a new AC for every input. Include explicit viewport/state, interaction, expected outcome and verification method. Quantify when meaningful; e.g. no unintended page-wide overflow at agreed widths, dialog fits and keyboard dismissal works, existing edit behavior unchanged. Visual aesthetic goals require agreed reference and human judgment; do not convert subjective quality to fictitious metric. Agree accessibility targets and applicable exceptions.
4. Plan smallest complete changes; identify repo/path/component/token, reuse vs new code, dependencies and shared consumers, scope/contract impacts, test-first seams, browser verification and risks. No BE/SQL/Terraform edits merely for UI polish. If a new business feature or major contract is needed, propose implement-feature with separate approval instead of silently switching. If approved design changes shared component, include affected routes and wider regression checks. Plan safe fixture/auth and artifact storage, process cleanup and independent reviewer. Distinguish code edits from dependency installs or data mutations (separate approvals).

## Required proposal (concise but inspectable)

**Goal and non-goals:** actual user journey, affected areas, preserved behavior.

**Evidence and visual direction:** baseline screenshot paths, finding IDs, recommendation, concept/sketch if useful, alternative and trade-off if material.

| AC | Finding | Observable accepted behavior | Examples / viewports / states | Verification |
|---|---|---|---|---|
| AC-01 | UI-01 | agreed outcome | relevant scenarios | screenshot/measurement/test/manual |

| Slice | Root / allowed paths | Change and reused component | ACs | Dependencies | Check |
|---|---|---|---|---|---|
| S1 | confirmed | approved change | IDs | actual | planned |

**Risk and verification:** required tests, browser matrix and baseline conditions, accessibility, regression/security, independent reviewer, branch policy, local artifact paths and test-data boundaries, unresolved choices. Explicitly list excluded files/roots and actions requiring separate authority. If audit-only request, stop with recommendations; no implementation.

## Exit / Stop 1

Present proposal revision and exact scope. Wait for explicit developer approval of current visual direction, ACs, allowed edits and ordinary local checks. Do not implement based on silence, initial request, a general compliment or approval of audit startup. An unresolved material design decision blocks implementation. Any material change after approval must return to Stop 1 with revised proposal; routine corrective refinement within approved scope is allowed and reverified. Approval does not authorize dependency installs, production access, external delivery or wider scope.

## Mode and group approval (v2.7)
Use [cross-page consistency](cross-page-consistency.md) in both modes. Include group IDs, every known affected consumer, exceptions, selected propagation scope and route/state proof matrix. In preserve mode retain visual language and intentional variants. In redesign mode follow [redesign brainstorming](redesign-brainstorming.md); concept selection alone is not Stop 1. Amend this procedure’s existing-brand concept requirement only for explicitly approved redesign scope. No excluded consumer may be changed indirectly.
