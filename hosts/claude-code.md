# Claude Code setup

Load only if selected. Confirm Claude Code version, local CLI/desktop or IDE integration, and organization policy. Do not assume the standalone CLI and VS Code Claude harness have identical discovery. Use the workflow home as primary working directory and native added-directory access for required sibling roots.

| Component | Native location / approach |
|---|---|
| Standing rules | AGENTS.md if supported by current Project instructions setting; otherwise CLAUDE.md import |
| Scoped rules (optional) | .claude/rules/ thin pointers with verified paths |
| Custom subagents | .claude/agents/<name>.md |
| Daily skills | .claude/skills/<name>/SKILL.md thin entries unless canonical discovery verified |

Recent Claude Code versions support native AGENTS.md reading subject to settings/version. A portable fallback is a `CLAUDE.md` beside AGENTS.md containing `@AGENTS.md`, plus genuine Claude-specific guidance only. Preserve existing CLAUDE.md, resolve conflicts explicitly, and verify the file was loaded. Do not duplicate the instructions. For additional directories, explicitly read their AGENTS.md; directory access alone does not load all local guidance. Avoid global changes to settings, memory plugins or permissions without separate approval.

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

Choose supported `model` and `tools` metadata only after checking installed Claude Code. Use read-only tool access for code reviewers where supported; test-runner may execute approved local tests but not edit production files. Do not use broad tool allowlists that bypass normal approval. No automatic permission mode changes.

### Skills

Use native .claude/skills wrappers when required. For all enabled daily skills (four core plus optional enhance-ui) include `disable-model-invocation: true` in the native wrapper's YAML. Forward original request/level, explicitly load canonical SKILL.md and resolve references from its directory; do not fork the entire workflow into a subagent. Claude Code may use `$ARGUMENTS` substitution in native skills; preserve arguments when generating the wrapper. Avoid redundant .claude/commands definitions. Technical skills may be loaded explicitly by assigned workers from target root.

### Multi-repository launch (example)

From the workflow-home repository, developer runs (only include approved directories):

```sh
claude --add-dir ../project-fe --add-dir ../project-sql --add-dir ../project-terraform
```

Confirm CLI help supports flags and directories resolve. The developer grants directory access explicitly; keep actual permissions least privilege and reference-only roots protected. If only BE is selected, launch `claude` at BE root. In IDE/desktop use the native project/added-directory mechanism. No mandatory workspace file for CLI. Invoke `/implement-feature extended APP-101` or `/fix-bug APP-102`, or `/explain-code simple How does login work?` / `/explain-code technical Trace login` after discovery. If not discovered, request explicit reading of canonical skill. Test actual distinct reviewer dispatch via native agent interface.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core workflows unless a project check specifically depends on it.

### Validate

Inspect `/agents` or current native subagent interface, skill menu, and `/context all` or equivalent context reporting. Follow setup/validation.md; check current root and added directory guidance separately. Never claim verified dispatch or model from a self-reported summary.

Official references (checked 2026-12-08):
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/settings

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
