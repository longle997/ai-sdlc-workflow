# Codex setup

Load only if selected. Confirm Codex CLI, app or IDE integration, installed version, custom-agent support and organization policy. Use the workflow home as the main working directory. Codex can load `.agents/skills` from the current repository's directory hierarchy; do not assume a sibling repository's skills are automatically discovered when added as a directory.

Follow the [interactive setup stages and resume protocol](../coordinator.md) and [tool authentication checkpoint](../setup/tools.md). Record actual host/surface/environment per tool; do not assume authentication or availability is shared with another host. If login, administrator consent, reload or reconnect is required, give the user the verified manual steps and mark dependent capabilities PENDING until actual recheck. Never copy credentials between hosts.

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

Invoke native skills as `$implement-feature quick Add tooltip`, `$implement-feature standard APP-101`, `$implement-feature extended APP-102`, `$fix-bug APP-103`, `$explain-code technical Trace login` or `$explain-code business How does checkout refund a customer?`, or select from the native skill UI. These are prompts, not shell commands. If skill discovery fails, explicitly read canonical file and apply it in main session; do not pretend slash commands are native Codex skills.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `$enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core development workflows unless a project check specifically depends on it; documentation uses static inspection only.

### Validate

Inspect native skill discovery and actual subagent events; verify native TOML parse and role reading, sandbox scope and model configuration, and check canonical references. Use setup/validation.md dry run. Added directory access is not proof that nested AGENTS.md or technical skills were loaded.

Official references (checked 2026-12-08; older URLs may redirect):
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/subagents
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/cli/reference


## Provider composition and current workflow discovery
Follow [setup/tools.md](../setup/tools.md) and [setup/project.md](../setup/project.md). Keep approved provider source outside automatic skill discovery unless deliberately registered and tested; verify actual host invocation or explicit local reference fallback and dependency closure. Do not assume cross-host compatibility. Register only one native entry per enabled daily command, forwarding mode/arguments to canonical SKILL.md. Read provider registry and references relative to workflow home. Validate explicit invocations for refactor audit/apply, UI preserve/redesign/audit (if enabled), feature resume and quick/standard/extended, explain technical/business, documentation technical project/module and business, and bug; no duplicate entries or provider auto-handoff. Follow [validation](../setup/validation.md).

## Manual marketplace skill maintenance
Register the canonical [update-skills](../templates/runtime/.agents/skills/update-skills/SKILL.md) using verified host discovery or one thin native wrapper; use explicit canonical-file invocation if manual-only exposure cannot be verified. Use native manual-only metadata only if supported by the actual installed host. Example: `$update-skills check all` or `$update-skills upgrade plan`. Do not auto-invoke it, attach hooks, schedule checks or run it on workflow entry/resume. Validate check is read-only, upgrade waits for Stop 0, and provider registry is shared with the other configured hosts. No additional tools are mandatory.

## Newcomer documentation
Register [documentation](../templates/runtime/.agents/skills/documentation/SKILL.md) as an explicit-only canonical skill (one native entry if verified, otherwise explicit-file invocation), with the same approved manual-only strategy. Example: `$documentation project` or `$documentation module preview Authentication`; `$documentation business preview project` for the business tutor flow. Validate local read-only reuse of explain-code's matching technical or business teaching layer and selected Deep Wiki research/composition and optional domain-modeling bindings or fallback, tutor draft/preview without writes and exact documentation-only Stop 1 (technical) or Stop 0 (business) before saving. No mandatory extra provider, tool, agent or automatic trigger. Use the centralized setup/tools.md compatibility review; do not register a whole wiki plugin.

For enabled redesign, verify the selected `design-image` adapter and actual image retrieval/viewing in this exact host/environment separately from `ui-concept` skill discovery and browser screenshot access. Follow centralized setup/tools.md and setup/validation.md; do not assume native generation, MCP access or API entitlement from host name. Confirm user-accessible preview; if unverified, report redesign image readiness separately from preserve mode. No setup-generated real project mockups, runtime installation or implicit external generation permission.

## Context-efficient execution (v2.16)
Verify installed host/version can read targeted Markdown sections and local symbols, and identify actual native context/usage/compaction and worker capabilities where exposed. Record observed support, limitations and full-required-file fallback; no assumed commands, private-state scraping, automatic reset, model change or paid telemetry. Use canonical compact execution contract and selected stage sections, inline by default for cohesive work, scoped independent workers only when justified. Preserve mandatory project rules, exact approvals, actual proof, UI gates and independent review. Framework authoring/benchmark skills are not daily runtime bindings.
