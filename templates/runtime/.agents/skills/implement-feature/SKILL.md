---
name: implement-feature
description: Implement an approved feature using quick, standard or extended workflow depth.
---
# Implement feature

Run only on explicit user invocation. Read the workflow home's `AGENTS.md` and the complete shared reference at `../../workflow/shared.md` relative to this canonical skill directory before planning. If inaccessible, stop and report the blocker. Apply all shared requirements and approvals; never bypass them based on the selected level. If resuming, load the existing task note and validate approvals and current evidence before continuing.

## Tool-enabled execution

Read `../../workflow/development-tools.md` before investigation. Resolve a supplied issue through the selected approved tracker adapter, capture each Git baseline and choose approved index-assisted discovery for nontrivial code paths when the approved graph is usable. Verify actual source; use direct search when needed. Use only recorded capabilities; never install or expand access during a task. At Stop 2 use Git CLI or verified native equivalent and the configured provider adapter for separately approved delivery; at Stop 3 obtain approval for the exact issue tracker comment. Record actual evidence, not assumed tool success.

## Preventive engineering quality
Before planning, use the [shared quality catalog](../../workflow/practices/engineering-quality/README.md) to select applicable stack-specific practices; identify component/module boundaries, contracts, state/data ownership, failure and security considerations, verification, and reuse where relevant. Pass exact selected references to builders and independent reviewers. No automatic architecture, library or dependency migration. Quick remains compact.

## Invocation and level

Interpret an optional first word `quick`, `standard` or `extended` (`extends` aliases `extended`). If omitted, use `standard`. The remaining text is the request. Treat unknown options as clarification, not a different workflow. A ticket ID is input, not implicit delivery authorization.

| Level | Use when | Planning and approvals |
|---|---|---|
| Quick | Clear, narrow, low-risk feature following existing patterns | Compact plan with scope, observable outcome and checks; Stop 1 |
| Standard | Normal feature needing design choices or coordinated work | Clarify requirements, define ACs and technical plan; Stop 1 |
| Extended | Complex/uncertain feature, significant compatibility, security, data or infrastructure risk | Confirm intent, then spec, then approve plan separately; implementation and review checkpoints |

State requested level, effective level and reason at the start. If the requested level is insufficient for newly discovered risk, pause and propose a higher level before editing; never silently downgrade Extended. Quick never removes safety, independent review or required checks. If the user invokes the feature command for a true defect, explain the distinction and propose `/fix-bug`; do not silently switch.

## Load selected level

Read exactly one of `references/quick.md`, `references/standard.md`, `references/extended.md` relative to this canonical skill directory. Do not load unrelated level files. Use the shared procedure for all levels; if risk requires escalation, ask first and load the approved level. Execute the selected reference stage by stage: load each required practice before its activity, produce its required output and check its exit criteria. Do not advance past an unmet gate or unresolved material decision. Keep outputs proportional to the selected level; do not reproduce the practice documents in chat. Confirm permission to persist notes before writing them. Extended requires a durable note; if unavailable, pause and obtain an approved location before proceeding.

## Feature verification summary

| AC | Expected behavior | Evidence | Status |
|---|---|---|---|
| AC-01 | <approved criterion> | <test command/result, inspected behavior or manual evidence> | PASS / FAIL / UNVERIFIED |

A build passing alone does not establish feature behavior. If an AC cannot be tested in the current environment, label it unverified and provide a manual verification step.
