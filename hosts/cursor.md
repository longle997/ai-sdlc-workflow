# Cursor setup

Load only if selected. Confirm installed Cursor version and whether editor or CLI is used. Cursor's prior documentation URLs redirected to a newer product documentation site during review; these legacy Cursor paths are candidates, not verified guarantees for every version. Use the installed customization settings and safe discovery checks as authority. Do not install a new product or migrate the user automatically.

| Component | Candidate native location / approach |
|---|---|
| Standing rules | repository AGENTS.md, validate scope/discovery |
| Scoped rules (optional) | .cursor/rules/<area>.mdc |
| Custom subagents | .cursor/agents/<name>.md |
| Daily skills | .agents/skills if discovered; otherwise .cursor/skills/<name>/SKILL.md |

Use AGENTS.md for standing rules and explicit target-root rule loading. Optional `.mdc` scoped wrapper may use supported glob metadata and `alwaysApply: false`; verify actual glob behavior. Wrapper should only load the target root's canonical rule, not duplicate the rule body. If imports from other coding tools are enabled, check for duplicate registrations and cross-root instruction leakage. Do not change user/global settings without approval.

### Native agent example (validate format)

```markdown
---
name: be
description: Implements approved backend changes in the assigned repository.
---
Read the canonical role at <workflow home>/.agents/roles/be.md before acting.
Read the delegated target root's AGENTS.md and applicable rules and skills.
Stop if access or instructions are missing. Follow assigned write boundaries.
```

Use supported native read-only and model metadata if available; otherwise disclose limits. Validate custom agent discovery and actual subagent dispatch. Do not equate a markdown rule or agent persona with a spawned independent session.

### Skills and launch

Try native canonical discovery of `.agents/skills`; if unavailable, generate thin `.cursor/skills` entries using setup/shared-configuration.md. Do not register an identical `.cursor/commands` entry unless skills are unsupported and a command-only fallback is explicitly approved. Ensure one visible entry per skill, manual invocation policy when supported, and explicit-invocation guard in canonical body. Open confirmed workspace with workflow home and all needed roots; verify actual access in Cursor and the chosen local session. Type `/implement-feature quick Add tooltip` or select the skill and give the level/request; `/fix-bug APP-102`; `/explain-code simple How does login work?` or `/explain-code technical Trace login`. For unsupported native discovery use explicit canonical file-based invocation. If cross-root dispatch is unsupported, use scoped sessions and handoffs.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core workflows unless a project check specifically depends on it.

### Validate

Use installed Cursor's customization/agent settings and observe actual file loading and dispatch. Run the read-only dry run from setup/validation.md. Record native paths as pending until confirmed. Do not assume agent configuration works because the directory exists.

References (checked 2026-12-08):
- https://cursor.com/changelog/2-4 (skills and subagents announcement)
- https://cursor.com/blog/agent-best-practices (rules and skills concepts)
- https://cursor.com/docs/context/skills (legacy URL, redirects; verify installed product)
- https://cursor.com/docs/context/subagents (legacy URL, redirects; verify installed product)

## Feature and bug development tools

Use [setup/tools.md](../setup/tools.md) for all selected source-control, code-discovery, issue-tracker and provider installation, authentication and native configuration. Verify actual terminal access and native MCP capability in this host, including canonical vendor skill path if applicable. Use shared CLI installation across hosts in the same environment and register only the approved MCP adapters needed in this host. Record actual readiness and scope; no duplicate install instructions, broad tool permissions or secret values. Runtime feature/bug skills load the canonical development-tools.md reference; no extra daily workflow or native coordinator is needed.

## Code explanation references (v1.7)

The existing explain-code entry remains unchanged. Verify it resolves all six canonical references relative to its actual SKILL.md, loads only the selected mode, and supports Mermaid or an honest text fallback. Use approved existing read-only code-discovery adapter capability or direct source search. Do not install external skills or renderers from a host wrapper; all optional tooling and provenance are handled by setup/tools.md. No upstream plugin is required.

## Refactoring (v2.0)

Register one native entry for `refactor-code` using the same canonical discovery/wrapper policy. Forward mode and scope unchanged, resolve all six references from the canonical directory, and require explicit invocation. Example: `/refactor-code audit backend`. Default audit is read-only, apply requires Stop 1. Reuse approved local discovery and analyzer capabilities; all optional installation/configuration belongs to setup/tools.md. Verify actual audit-only behavior and independent review route with setup/validation.md; no new agent.

## v2.1 quality reference discovery
Verify the host can explicitly read `workflow/project-knowledge.md` and the generated project knowledge index/path-specific references configured in AGENTS.md. Use one canonical library; no duplicate native skills or technical catalog.

## Feature task-record discovery (v2.2)
The native entry must resolve the canonical implement-feature directory including `references/task-record.md` and `references/task-templates/` (intent.md, spec.md, plan.md, state.json). Verify `implement-feature resume <task-id-or-folder>` with the host-native invocation in an approved fixture. Do not duplicate task records in native skill folders. Confirm actual local write capability for the approved task-record parent, independent of source-edit scope. Follow setup/validation.md; no task creation during setup.

## Execution monitoring (v2.3)
Ensure every enabled skill can read the single workflow-home `.agents/workflow/execution-monitoring.md` explicitly. Use this host’s verified visible progress and actual native dispatch metadata when exposed; otherwise concise chat events and UNKNOWN for unavailable live status/model. No wrapper duplication, extra agents or new dependency. Do not imply terminal commands or role files are native sub-agents. Verify in approved disposable fixtures per setup validation; report untested streaming, worker visibility and dispatch support.

## Lifecycle quality and control assurance (v2.4)
Follow [lifecycle setup](../setup/lifecycle-controls.md) and [eval catalog](../setup/evals.md). Keep one canonical lifecycle directory with shared workflow; native wrappers do not duplicate policy. Verify the actual installed host/surface's permissions, hooks and dispatch visibility against official documentation only if selected. No assumed hook compatibility, auto-accept, admin overrides or extra installation. Test selected controls on disposable fixtures and report observed scope; unavailable mandatory control blocks affected work. Provider-neutral manual fallback remains available for optional capabilities.

## Feature brainstorming integration (v2.6)
Keep one canonical feature skill with its full references including brainstorming.md. Use the approved generic profile in [tools.md](../setup/tools.md) for the optional upstream wrapper and dependency set; verify actual host invocation/read access and permission scope, otherwise reference-only or built-in fallback. Do not install duplicates or add a new mandatory daily entry. Main agent leads the interview and records actual executor/provider; no automatic shared glossary/ADR writes or source edits. Existing task gates remain intact.

## UI enhancement modes (v2.7)
If enabled, invoke `enhance-ui preserve [audit] <goal>` or `enhance-ui redesign [audit] <page>` using this host's native invocation syntax or canonical explicit-file fallback. Preserve is default. Verify selected optional design provider is readable/usable in this host under concept-only constraints and record actual capabilities; do not require provider or add another daily entry. Browser evidence, cross-page approval and independent review remain required.
