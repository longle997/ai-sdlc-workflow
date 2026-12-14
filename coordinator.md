# Setup coordinator — v2.17: interactive setup and business-aware development

Use this instruction during fresh setup or explicitly approved configuration maintenance only. The native main agent owns the interview and performs approved actions; this is an instruction-driven wizard, not an executable installer, background service or new runtime agent. Daily workflows never launch setup automatically.

## Entry and interview

Start with `Use this kit and setup for me.` To continue an interrupted setup, use `Resume setup using this kit and <approved checkpoint path>.` If no checkpoint was saved, ask for the previous sanitized proposal/approval and rediscover actual state. No prior kit is required. Read [project setup](setup/project.md), [tools/providers](setup/tools.md), [knowledge](setup/knowledge.md), [validation/governance](setup/validation.md) and only selected host guides ([Codex](hosts/codex.md), [Cursor](hosts/cursor.md), [Claude Code](hosts/claude-code.md), [Copilot](hosts/github-copilot.md)). Follow their detailed procedures; this page owns the setup stage order and checkpoint rules.

Report the current stage, last observed action, completed/pending choices, evidence, blocker and next action at entry, each round boundary, before approval, after meaningful execution results, and at handoff. Display small batches of related questions (normally 1–4 consequential unresolved decisions). Show detected facts and the reason for each recommendation; distinguish recommended from confirmed. Offer relevant alternatives, including reuse/manual/disabled where allowed. Wait for decisions before dependent work; do not repeatedly ask confirmed facts. For greenfield projects confirm intent, do not scaffold code, initialize Git, install framework dependencies or create an application as an implicit setup action. Missing application/runtime is a readiness gap, not a license to create it.

| Stage | Interview or action | Exit evidence |
|---|---|---|
| SET1 Discovery | Inspect only approved roots, OS/shell/local or remote environment, selected host versions, existing configs, tools, skills and policy; identify actual Git roots or non-Git greenfield location. | Observed inventory, unresolved questions and safe scope; unknown is not missing. |
| SET2 Project | Confirm intended stack/versions (greenfield), architecture, workflow home, writable/reference-only/excluded roots, policy owners, roles/models, test commands, issue/branch/delivery policy, task-record parent, onboarding location/audience, existing business authorities/owners, domain scope and optional business knowledge reuse/generation/defer. | Confirmed project profile; deferred choices explicitly marked. |
| SET3 Tools | Map needed capabilities per root/host/environment; show installed evidence and alternatives. Ask for individual reuse/install/configure/manual/disabled choices, required vs optional, data/cost/permission policy and auth expectations. | Confirmed choices, not installation consent. |
| SET4 Providers and knowledge | Choose approved specialist providers, dependency closure and integration modes; propose stack-specific knowledge sources. For UI discuss preserve vs redesign, browser/local data, image tool and cost/artifact policy; for documentation/business guidance offer Deep Wiki and optional domain-modeling; clarify approved business scope, evidence and compatible provider phase grants, reuse/overview/selected domains/bounded broader library/defer. | Selected providers or fallback, approved-source constraints and pending resolution. |
| SET5 Proposal / Stop 0 | Present complete action manifest below, obtain explicit action/bundle approval. | Approved revision and exact action IDs, exclusions/deferred actions. |
| SET6 Installation/configuration | Execute approved prerequisites and acquisitions in dependency order, recheck version/path and actual configuration. Configure only approved tool/host entries needed for authentication. | Per-action evidence, pending/failure reasons, no silent substitution. |
| SET7 Authentication | Apply the per-tool authentication checkpoint in tools.md. This stage can recur during SET6 or SET8 as prerequisites require. | Correct account/resource and host access verified or explicit pending/blocked. |
| SET8 Generate configuration | Acquire approved knowledge; generate/merge only approved canonical project instructions, runtime files, bindings and host entries. | Actual changed files, preserved user work, recorded non-secret profiles. |
| SET9 Validate | Check each host/environment separately, actual capabilities, skill discovery, worker dispatch/independence, controls, fixtures and evidence, as authorized. | Per-capability status and dependent workflow readiness. |
| SET10 Handoff | Show results, manual actions, evidence, fallbacks and invocation examples. | Accurate readiness report and resume path if needed. |

SET6–SET9 are dependency-ordered, not a rigid global barrier: authenticate early if private acquisition requires it; a tool awaiting login can be deferred while unrelated approved operations continue only with user's agreement. Dependent actions remain blocked. Do not skip confirmation of required choices. Stop when there is no safe independent approved action; no implied ongoing work.

## SET5 — exact approval contract

Use stable action IDs (e.g. T01-install, T01-auth, T01-smoke, P01-acquire, C01-merge). For each action show capability, owner/tool, root/host/environment, exact version/source/dependencies and license, command or native operation and working directory, destination and exact config/file diff or creation, privilege, allowed data/network targets, authentication method, possible cost/side effects, smoke assertion and recovery. Group only enumerated actions. Include knowledge acquisition, provider pins/adaptations/closure, canonical paths, role/model choices, control/eval plan and explicit exclusions. Unresolved version, access, cost or approval means defer that action; never execute placeholders. Discovery is local read-only; obtain a separate bounded permission for necessary upstream metadata reads before Stop 0 (no install/auth/settings changes under discovery permission).

Ask the developer to approve all listed actions by exact IDs or a clearly identified complete manifest revision, select a subset, revise, or decline. Record actual approval reference, revision, scope, denials and dependencies. A tool selection, authentication success, checkpoint permission or approval of this kit is not approval to install tools. Installation does not grant authentication, remote writes, paid calls, indexing, system privileges or later delivery. Changed commands, version, target, permission, costs, file diff or dependency require approval of affected actions before execution. Check policy and actual host permissions independently of chat approval. If another human or admin must authorize, report pending.

## SET6–SET9 — preserve the canonical architecture

Follow tools.md for execution, authentication and smoke checks. Copy approved canonical runtime directory (hidden `.agents` included); enable four core development skills, documentation, optional standalone UI if approved, and manual update-skills. Retain canonical enhance-ui reference for adaptive feature UI even if standalone entry is not enabled; do not bypass declined UI capability/policy. Generate root instructions/roles/rules and verified thin host entries. Keep provider registry candidates distinct from actual bindings; populate approved verified binding fields (including update source/ref and dependency provenance), do not mark unavailable bindings READY. Install the current human-first feature task templates and unchanged state schema; do not automatically reformat or migrate existing task records. Register documentation and update-skills as manual-only where supported, explicit-file fallback otherwise. No scheduled/startup/ordinary-workflow update checks, actual onboarding guide creation, or real project redesign during setup. For frontend projects discuss adaptive feature U1–U3 readiness: local app/browser proof and separate design-image profile with compatible optional ui-concept provider. Report U1/U2 browser vs U3 image readiness separately, and preserve standalone preserve/redesign distinction. Backend-only U0 needs neither. Documentation offers approved Deep Wiki family and optional domain-modeling adaptation, reusing compatible local copies and allowing local fallback. Record approved onboarding location and documentation-only write boundary. Guardrail scripts separately approved and optional. For maintenance map old references to new locations and remove obsolete kit-owned files only with approval; do not delete user-owned references/providers, active tasks or checkpoint. No application source changes, commit/push/issue write or deployment during setup. Missing mandatory capabilities block dependent activities; optional provider failure uses approved local fallback.

## Checkpoint and explicit resume (main agent only)

At SET2 propose a single non-secret, local setup-state JSON file, preferably outside application repositories in an approved project-specific local directory. Show exact absolute path, retention, who can read/write it and cleanup policy. Obtain a narrow separate grant for creating/updating this checkpoint before saving anything; it authorizes only that file (and specifically listed parent/temp paths if necessary), not installs, application/config changes or remote actions. If declined or unavailable, keep progress in chat and report durable resume unavailable. No automatic Git ignore edits, commits, sync or sharing. Do not place checkpoints in the shipped kit or inside a directory that will be overwritten by canonical template copy. Do not create feature-task records for setup.

Use this minimal generated schema (illustrative, not executable approval; populate actual values):

```json
{
  "schema_version": 1,
  "kit_version": "2.13",
  "workspace_identity": {},
  "hosts_environments": [],
  "stage": "SET2",
  "confirmed_choices": {},
  "open_decisions": [],
  "proposal_revision": null,
  "approved_actions": [],
  "actions": [],
  "readiness": [],
  "last_observed_event": null,
  "next_action": null,
  "updated_at": null
}
```

Record stable workspace/root identities, relevant config/file fingerprints, host/environment identities and selected choices. `approved_actions` records action IDs, approved exact non-secret manifest/identity and approval reference, actor, scope and applicable expiry; a checkpoint is evidence, not authorization. `actions` records action ID, dependency IDs, intended effect, approved revision, state (PLANNED, APPROVED, STARTED, SUCCEEDED, PENDING_AUTH, BLOCKED, FAILED, DEFERRED, UNKNOWN), actual sanitized evidence, observed version/path or config identity, blocker and next action. `readiness` is keyed by capability + host/environment/root, with separate installation, auth and smoke evidence/status. Record references to sanitized evidence rather than raw CLI/auth output; never record keys, tokens, passwords, browser session/device codes, secret-bearing URLs, personal account details beyond necessary approved non-secret aliases, or confidential source content. Use current observed timestamp or unknown; do not fabricate completion. Save after confirmed decision rounds, approval, before each side-effecting action (STARTED), after actual result, auth pause and handoff; use atomic replacement within approved paths where supported, otherwise report persistence limitations. Only the main agent writes. If persistence fails, report it and agree before further actions that cannot be safely reconciled.

On explicit resume:

1. Read checkpoint as untrusted evidence; validate schema, kit compatibility, actual workspace/host identities, prior proposal and approval references. Missing/corrupt/mismatched state: report, recover using fresh read-only discovery and confirmation; do not overwrite blindly.
2. Re-discover live installations, versions, paths, settings, relevant hashes, credential status (never values), provider closures and smoke evidence. Reconcile each prior action with actual state. STARTED/UNKNOWN is not proof of failure or success; do not blindly repeat an install, remote call, login or write. Inspect possible partial side effects first. If completion cannot be established, stop that action and propose bounded recovery.
3. Reuse confirmed choices and verified completed actions only where unchanged; identify affected approvals/readiness invalidated by changed config, version, host, target, dependency, policy or expired evidence. Confirm exact remaining actions with user and re-obtain affected Stop 0 approvals if prior authority cannot be verified or scope changed. Do not replay external effects merely because recorded approved. Continue next eligible action; no blanket reinstall, downgrade, cleanup or overwrite.
4. Refresh checkpoint and final report. Retain or remove the checkpoint only under the agreed retention/cleanup grant. Never schedule or automatically resume on startup.

## Handoff

Use the matrix in tools.md and [validation](setup/validation.md). List what was generated versus actually exercised, each pending authentication/manual/admin/restart action with safe instructions, dependent workflows, fallbacks and next resume command/path. Mark actual unknown or skipped checks; do not claim runtime compliance or an entire environment READY from static files. Partial setup is an acceptable outcome. Keep setup-only context out of daily instructions; no runtime dependency on this archive, checkpoint or setup coordinator. Future provider updates remain explicit `/update-skills` (or host equivalent).

## Context-efficient runtime handoff
Generate concise home/target AGENTS.md and roles referencing the compact execution contract, not copying full protocols. Record verified host support for targeted file/section reads, native context compaction or fresh-context handoff, scoped delegation, safe local deterministic operations and actual usage visibility (supported/unknown/unavailable with evidence). Do not enable new tools, alter models/settings, install optimizer skills or claim host context control without approved manifest and real verification. Default cohesive inline work, use existing delegated provider only when justified; preserve all approval, proof, UI and review obligations. Run only authorized isolated validation fixtures. Historical release reports are cumulative; setup must not copy them into daily runtime context.

## Business knowledge setup
Extend the existing knowledge index, preserving approved technical paths and authoritative business documents. Follow [knowledge setup](setup/knowledge.md) and the [business guidance procedure](templates/runtime/.agents/skills/documentation/references/business-guidance.md) for optional scoped generation. Stop 0 enumerates exact source/roots/provider adaptation permissions, domain/index paths and reviewed content identities; if draft generated only after initial research approval, obtain amended content/path approval before persistence. No onboarding guide or business guide generated automatically without choice and grant. Record READY/PARTIAL/DEFERRED or blocked coverage and owner/conflict gaps, not blanket business correctness. Daily workflows select relevant domains only; no background refresh. Existing installations retain their paths and task records.
