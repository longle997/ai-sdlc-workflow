# GitHub Copilot — VS Code setup

Load only if selected. Confirm VS Code version, Copilot harness and session surface; the older Local harness has different discovery rules and is deprecated. The Agents window does not currently support multi-root sessions, so use an approved local chat/session with verified multi-root access or scoped sessions. Do not assume cloud agents can access sibling local repos.

| Component | Native location / approach |
|---|---|
| Standing rules | repository AGENTS.md |
| Scoped rules (optional) | .github/instructions/<area>.instructions.md |
| Custom agents | .github/agents/<name>.agent.md in workflow home, if discovered |
| Daily skills | .github/skills/<name>/SKILL.md when native canonical discovery is absent |

Use shared AGENTS.md as the behavioral authority. Add scoped instructions only when necessary; frontmatter `applyTo` must match confirmed paths and the body must explicitly read the canonical detailed rule in the target root. Keep existing .github/copilot-instructions.md content; reconcile conflicts with approval. Do not copy all canonical content into it.

### Native agent example

```markdown
---
name: be
description: Implements approved backend changes in the assigned repository.
---
Read the canonical role at <workflow home>/.agents/roles/be.md before acting.
Read the delegated target root's AGENTS.md and applicable rules and skills.
Stop if access or instructions are missing. Follow assigned write boundaries.
```

Replace placeholders with confirmed paths. Generate one file per enabled role; use native model and tool fields only after validating available identifiers. Use the documented read-only tool selection for reviewers where possible. Ensure a real distinct subagent invocation, not selecting a role for the main agent.

### Skills

The current Copilot harness documents .github/skills as the native project location. Older Local sessions also discover .agents/skills. Prefer canonical discovery if observed; otherwise use the thin wrapper from setup/shared-configuration.md under .github/skills. Generate a wrapper for each enabled daily skill (four core plus optional enhance-ui) if required, keeping manual invocation and host-supported disable-model-invocation setting where verified. Do not create legacy prompt files by default; newer Copilot harness sessions do not load them. Reconcile duplicates across roots and imported host locations. Preserve original user arguments in wrapper execution. Technical skills may be explicitly read from their target root, avoiding unnecessary registrations.

### Workspace / invocation

Use the confirmed multi-root .code-workspace (or one repository). Ensure workflow home is included and native agent/skill discovery works. If a surface cannot access all required roots, switch to a supported local surface or use approved scoped sessions. Type `/implement-feature standard APP-101` or select the discovered skill and supply the arguments; `/fix-bug APP-102` for defects; `/explain-code simple How does login work?` or `/explain-code technical Trace login` for read-only explanations. Fallback: explicitly ask the main agent to read the canonical SKILL.md and follow it with the given request. This fallback does not waive independent review for code changes or permit writes during explanations.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core workflows unless a project check specifically depends on it.

### Validate

Use the native customization/skill UI; verify actual skill load, canonical references, distinct dispatch, root access and permission/model behavior. Read setup/validation.md for the dry-run checklist.

Official references (checked 2026-12-08):
- https://code.visualstudio.com/docs/agents/reference/agent-skills-reference
- https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference
- https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference
- https://code.visualstudio.com/docs/agent-customization/migrate-customizations
- https://code.visualstudio.com/docs/agents/run/agents-window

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
