# Claude Code setup

Load only if selected. Confirm Claude Code version, local CLI/desktop or IDE integration, and organization policy. Do not assume the standalone CLI and VS Code Claude harness have identical discovery. Use the workflow home as primary working directory and native added-directory access for required sibling roots.

Follow the [interactive setup stages and resume protocol](../coordinator.md) and [tool authentication checkpoint](../setup/tools.md). Record actual host/surface/environment per tool; do not assume authentication or availability is shared with another host. If login, administrator consent, reload or reconnect is required, give the user the verified manual steps and mark dependent capabilities PENDING until actual recheck. Never copy credentials between hosts.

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

Use native .claude/skills wrappers when required. For all enabled daily skills (four core plus documentation and optional enhance-ui, and manual update-skills) include `disable-model-invocation: true` in the native wrapper's YAML. Forward original request/level, explicitly load canonical SKILL.md and resolve references from its directory; do not fork the entire workflow into a subagent. Claude Code may use `$ARGUMENTS` substitution in native skills; preserve arguments when generating the wrapper. Avoid redundant .claude/commands definitions. Technical skills may be loaded explicitly by assigned workers from target root.

### Multi-repository launch (example)

From the workflow-home repository, developer runs (only include approved directories):

```sh
claude --add-dir ../project-fe --add-dir ../project-sql --add-dir ../project-terraform
```

Confirm CLI help supports flags and directories resolve. The developer grants directory access explicitly; keep actual permissions least privilege and reference-only roots protected. If only BE is selected, launch `claude` at BE root. In IDE/desktop use the native project/added-directory mechanism. No mandatory workspace file for CLI. Invoke `/implement-feature extended APP-101` or `/fix-bug APP-102`, or `/explain-code technical Trace login` / `/explain-code business How does checkout refund a customer?` after discovery. If not discovered, request explicit reading of canonical skill. Test actual distinct reviewer dispatch via native agent interface.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core development workflows unless a project check specifically depends on it; documentation uses static inspection only.

### Validate

Inspect `/agents` or current native subagent interface, skill menu, and `/context all` or equivalent context reporting. Follow setup/validation.md; check current root and added directory guidance separately. Never claim verified dispatch or model from a self-reported summary.

Official references (checked 2026-12-08):
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/settings


## Provider composition and current workflow discovery
Follow [setup/tools.md](../setup/tools.md) and [setup/project.md](../setup/project.md). Keep approved provider source outside automatic skill discovery unless deliberately registered and tested; verify actual host invocation or explicit local reference fallback and dependency closure. Do not assume cross-host compatibility. Register only one native entry per enabled daily command, forwarding mode/arguments to canonical SKILL.md. Read provider registry and references relative to workflow home. Validate explicit invocations for refactor audit/apply, UI preserve/redesign/audit (if enabled), feature resume and quick/standard/extended, explain technical/business, documentation technical project/module and business, and bug; no duplicate entries or provider auto-handoff. Follow [validation](../setup/validation.md).

## Manual marketplace skill maintenance
Register the canonical [update-skills](../templates/runtime/.agents/skills/update-skills/SKILL.md) using verified host discovery or one thin native wrapper; use explicit canonical-file invocation if manual-only exposure cannot be verified. Use native manual-only metadata only if supported by the actual installed host. Example: `/update-skills check all` or `/update-skills upgrade plan`. Do not auto-invoke it, attach hooks, schedule checks or run it on workflow entry/resume. Validate check is read-only, upgrade waits for Stop 0, and provider registry is shared with the other configured hosts. No additional tools are mandatory.

## Newcomer documentation
Register [documentation](../templates/runtime/.agents/skills/documentation/SKILL.md) as an explicit-only canonical skill (one native entry if verified, otherwise explicit-file invocation), with the same approved manual-only strategy. Example: `/documentation project` or `/documentation module preview Authentication`; `/documentation business preview project` for the business tutor flow. Validate local read-only reuse of explain-code's matching technical or business teaching layer and selected Deep Wiki research/composition and optional domain-modeling bindings or fallback, tutor draft/preview without writes and exact documentation-only Stop 1 (technical) or Stop 0 (business) before saving. No mandatory extra provider, tool, agent or automatic trigger. Use the centralized setup/tools.md compatibility review; do not register a whole wiki plugin.

For enabled redesign, verify the selected `design-image` adapter and actual image retrieval/viewing in this exact host/environment separately from `ui-concept` skill discovery and browser screenshot access. Follow centralized setup/tools.md and setup/validation.md; do not assume native generation, MCP access or API entitlement from host name. Confirm user-accessible preview; if unverified, report redesign image readiness separately from preserve mode. No setup-generated real project mockups, runtime installation or implicit external generation permission.

## Context-efficient execution (v2.16)
Verify installed host/version can read targeted Markdown sections and local symbols, and identify actual native context/usage/compaction and worker capabilities where exposed. Record observed support, limitations and full-required-file fallback; no assumed commands, private-state scraping, automatic reset, model change or paid telemetry. Use canonical compact execution contract and selected stage sections, inline by default for cohesive work, scoped independent workers only when justified. Preserve mandatory project rules, exact approvals, actual proof, UI gates and independent review. Framework authoring/benchmark skills are not daily runtime bindings.
