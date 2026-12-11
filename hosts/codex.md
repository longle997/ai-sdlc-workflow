# Codex setup

Load only if selected. Confirm Codex CLI, app or IDE integration, installed version, custom-agent support and organization policy. Use the workflow home as the main working directory. Codex can load `.agents/skills` from the current repository's directory hierarchy; do not assume a sibling repository's skills are automatically discovered when added as a directory.

| Component | Native location / approach |
|---|---|
| Standing rules | AGENTS.md |
| Detailed rules | shared .agents/rules, explicitly loaded; do not confuse Codex command approval rules with coding standards |
| Custom agents | .codex/agents/<name>.toml (when supported) |
| Daily skills | canonical .agents/skills/<name>/SKILL.md |
| Manual-only skill policy | skill-local agents/openai.yaml (when supported) |

Do not generate duplicate Codex skill wrappers. Preserve existing AGENTS.md and nested guidance. Read each target root's instructions explicitly. Check for duplicate names from personal/admin skill directories, other workspace roots and VS Code integration; do not alter global files without approval.

### Native custom agent example

```toml
name = "be"
description = "Implements approved backend changes in the assigned repository."
developer_instructions = """
Read the canonical role at <workflow home>/.agents/roles/be.md before acting.
Read the delegated target root's AGENTS.md and applicable rules and skills.
Stop if access or instructions are missing. Follow assigned write boundaries.
"""
```

Replace placeholders with verified scope. Generate one TOML file per enabled role. Omit model override for inherited/default behavior where appropriate; use only confirmed model and reasoning-effort values. Do not use Claude model aliases such as Sonnet in Codex. Verify supported sandbox/agent fields if using a read-only reviewer; never loosen host sandbox to enable dispatch. If custom agent dispatch unavailable, offer an independent fresh session or human reviewer, explicitly record limitation.

### Manual workflow activation

For each daily canonical skill, if Codex supports skill-local `agents/openai.yaml`, generate:

```yaml
policy:
  allow_implicit_invocation: false
```

This controls implicit invocation on supported Codex versions; canonical skill also requires explicit user invocation. Do not add unrelated plugin metadata. When a host cannot enforce manual-only discovery, disclose and preserve explicit-invocation guard and all approval gates.

### Multi-repository launch (example)

Developer runs from workflow home (only include writable directories approved for the session):

```sh
codex --add-dir ../project-fe --add-dir ../project-sql --add-dir ../project-terraform
```

`--add-dir` grants additional write access under supported CLI sandbox policies; do not pass reference-only roots unless the actual permission configuration keeps them read-only or developer separately approves write access. Inspect CLI help and sandbox, use least privilege. If no safe way to include a root, use a separate approved session or manual handoff. In Codex app/IDE, use supported project/directory controls and validate that the selected session has access. Do not assume cloud environments share local sibling folders. Never disable approval/sandbox as a workaround.

Invoke native skills as `$implement-feature quick Add tooltip`, `$implement-feature standard APP-101`, `$implement-feature extended APP-102`, `$fix-bug APP-103`, `$explain-code simple How does login work?` or `$explain-code technical Trace login`, or select from the native skill UI. These are prompts, not shell commands. If skill discovery fails, explicitly read canonical file and apply it in main session; do not pretend slash commands are native Codex skills.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `$enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core workflows unless a project check specifically depends on it.

### Validate

Inspect native skill discovery and actual subagent events; verify native TOML parse and role reading, sandbox scope and model configuration, and check canonical references. Use setup/validation.md dry run. Added directory access is not proof that nested AGENTS.md or technical skills were loaded.

Official references (checked 2026-12-08; older URLs may redirect):
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/subagents
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/cli/reference

## Feature and bug development tools

Use [setup/tools.md](../setup/tools.md) for all selected source-control, code-discovery, issue-tracker and provider installation, authentication and native configuration. Verify actual terminal access and native MCP capability in this host, including canonical vendor skill path if applicable. Use shared CLI installation across hosts in the same environment and register only the approved MCP adapters needed in this host. Record actual readiness and scope; no duplicate install instructions, broad tool permissions or secret values. Runtime feature/bug skills load the canonical development-tools.md reference; no extra daily workflow or native coordinator is needed.

## Code explanation references (v1.7)

The existing explain-code entry remains unchanged. Verify it resolves all six canonical references relative to its actual SKILL.md, loads only the selected mode, and supports Mermaid or an honest text fallback. Use approved existing read-only code-discovery adapter capability or direct source search. Do not install external skills or renderers from a host wrapper; all optional tooling and provenance are handled by setup/tools.md. No upstream plugin is required.

## Refactoring (v2.0)

Register one native entry for `refactor-code` using the same canonical discovery/wrapper policy. Forward mode and scope unchanged, resolve all six references from the canonical directory, and require explicit invocation. Example: `$refactor-code audit backend`. Default audit is read-only, apply requires Stop 1. Reuse approved local discovery and analyzer capabilities; all optional installation/configuration belongs to setup/tools.md. Verify actual audit-only behavior and independent review route with setup/validation.md; no new agent.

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
