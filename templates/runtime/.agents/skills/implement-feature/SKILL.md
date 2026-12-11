---
name: implement-feature
description: Implement an approved feature using quick, standard or extended workflow depth.
---
# Implement feature

## Execution monitoring (required)

Read [execution-monitoring.md](../../workflow/execution-monitoring.md) at invocation. Announce actual stage, mode and executor; report meaningful stage transitions, real worker dispatch/return, evidence, blockers, approval waits and final outcome using its stage map. This does not change this skill’s scope, read/write permissions, delegation rules or gates. No invented worker/model or live telemetry. If required reference is missing, disclose the setup defect and use only the workflow’s permitted bounded actions; do not claim full compliance.

Run only on explicit user invocation. Read the workflow home's `AGENTS.md` and the complete shared reference at `../../workflow/shared.md` relative to this canonical skill directory before planning. If inaccessible, stop and report the blocker. Apply all shared requirements and approvals; never bypass them based on the selected level. Read [task-record.md](references/task-record.md) before creating or resuming any feature. It is the sole feature persistence protocol; all levels require one confirmed task folder with intent.md, spec.md, plan.md and state.json before Stop 1. Record-write approval is separate from source-edit approval.

## Tool-enabled execution

Read `../../workflow/development-tools.md` before investigation. Resolve a supplied issue through the selected approved tracker adapter, capture each Git baseline and choose approved index-assisted discovery for nontrivial code paths when the approved graph is usable. Verify actual source; use direct search when needed. Use only recorded capabilities; never install or expand access during a task. At Stop 2 use Git CLI or verified native equivalent and the configured provider adapter for separately approved delivery; at Stop 3 obtain approval for the exact issue tracker comment. Record actual evidence, not assumed tool success.

## Preventive engineering quality
Before planning, use the [project knowledge protocol](../../workflow/project-knowledge.md) to select applicable stack-specific practices; identify component/module boundaries, contracts, state/data ownership, failure and security considerations, verification, and reuse where relevant. Pass exact selected references to builders and independent reviewers. No automatic architecture, library or dependency migration. Quick remains compact.

## Invocation and level

If the first word is `resume`, resolve the supplied confirmed task ID or task-folder path using task-record.md; restore the recorded effective level and reconcile live evidence before loading its reference. Otherwise, interpret an optional first word `quick`, `standard` or `extended` (`extends` aliases `extended`). If omitted, use `standard`. The remaining text is the request. Treat unknown options as clarification, not a different workflow. A ticket ID is input, not implicit delivery authorization.

| Level | Use when | Planning and approvals |
|---|---|---|
| Quick | Clear, narrow, low-risk feature following existing patterns | Compact plan with scope, observable outcome and checks; Stop 1 |
| Standard | Normal feature needing design choices or coordinated work | Clarify requirements, define ACs and technical plan; Stop 1 |
| Extended | Complex/uncertain feature, significant compatibility, security, data or infrastructure risk | Confirm intent, then spec, then approve plan separately; implementation and review checkpoints |

State requested level, effective level and reason at the start. If the requested level is insufficient for newly discovered risk, pause and propose a higher level before editing; never silently downgrade Extended. Quick never removes safety, independent review or required checks. If the user invokes the feature command for a true defect, explain the distinction and propose `/fix-bug`; do not silently switch.

## First substantive step — document-grounded brainstorming

For new features, load [brainstorming.md](references/brainstorming.md) before executing the selected level's initial discovery activity. The main agent conducts the approved `grill-with-docs` integration or built-in fallback in Q1 (Quick), S1 (Standard), or E1 (Extended, immediately after E0 read-only baseline). Use minimal intake first, no source edits. The session owns decision rounds, domain vocabulary, scenarios and explicit shared-understanding confirmation; persist within the existing four-file record. The level reference still owns all approvals. On resume do not rerun settled decisions; reconcile and reopen only incomplete/invalidated ones. No runtime install, mandatory external dependency, automatic glossary/ADR writes or new daily command.

## Load selected level

Read exactly one of `references/quick.md`, `references/standard.md`, `references/extended.md` relative to this canonical skill directory. Do not load unrelated level files. Use the shared procedure for all levels; if risk requires escalation, ask first and load the approved level. Execute the selected reference stage by stage: load each required practice before its activity, produce its required output and check its exit criteria. Do not advance past an unmet gate or unresolved material decision. Keep outputs proportional to the selected level; do not reproduce the practice documents in chat. Use task-record.md and its templates to persist each stage and checkpoint. No implementation without the authorized durable four-file record and current Stop 1 approval. If persistence is unavailable, pause and report the blocker. A plan-only request without record-write permission may return a chat draft, but cannot advance to implementation.

## Feature verification summary

| AC | Expected behavior | Evidence | Status |
|---|---|---|---|
| AC-01 | <approved criterion> | <test command/result, inspected behavior or manual evidence> | PASS / FAIL / UNVERIFIED |

A build passing alone does not establish feature behavior. If an AC cannot be tested in the current environment, label it unverified and provide a manual verification step.

## Explicit PR feedback continuation (v2.4)
Accept `resume <confirmed ID or folder>` with a separately stated request to inspect PR/MR feedback. Resolve only the ID/path, not the trailing request text. Reconcile the existing record and observed remote head; read [review and release](../../workflow/lifecycle/review-and-release.md). A completed/delivered task remains complete if merely reading feedback. If user asks for a repair, reopen only affected stages/slices after recording the change in the authorized journal, invalidate affected proof/review/delivery receipts for the new revision (retain history), and obtain fresh Stop 1 and affected Extended confirmations. No new writes from resume alone; Stop 2/3 and remote reply authority remain separate. If task authority or remote head cannot be confirmed, report blocker.
