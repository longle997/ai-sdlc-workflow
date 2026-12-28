# GitHub Copilot — VS Code setup

Load only if selected. Confirm VS Code version, Copilot harness and session surface; the older Local harness has different discovery rules and is deprecated. The Agents window does not currently support multi-root sessions, so use an approved local chat/session with verified multi-root access or scoped sessions. Do not assume cloud agents can access sibling local repos.

Follow the [interactive setup stages and resume protocol](../coordinator.md) and [tool authentication checkpoint](../setup/tools.md). Record actual host/surface/environment per tool; do not assume authentication or availability is shared with another host. If login, administrator consent, reload or reconnect is required, give the user the verified manual steps and mark dependent capabilities PENDING until actual recheck. Never copy credentials between hosts.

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

The current Copilot harness documents .github/skills as the native project location. Older Local sessions also discover .agents/skills. Prefer canonical discovery if observed; otherwise use the thin wrapper from setup/project.md under .github/skills. Generate a wrapper for each enabled daily skill (four core plus documentation and optional enhance-ui) if required, keeping manual invocation and host-supported disable-model-invocation setting where verified. Do not create legacy prompt files by default; newer Copilot harness sessions do not load them. Reconcile duplicates across roots and imported host locations. Preserve original user arguments in wrapper execution. Technical skills may be explicitly read from their target root, avoiding unnecessary registrations.

### Workspace / invocation

Use the confirmed multi-root .code-workspace (or one repository). Ensure workflow home is included and native agent/skill discovery works. If a surface cannot access all required roots, switch to a supported local surface or use approved scoped sessions. Type `/implement-feature standard APP-101` or select the discovered skill and supply the arguments; `/fix-bug APP-102` for defects; `/explain-code technical Trace login` or `/explain-code business How does checkout refund a customer?` for read-only explanations. Fallback: explicitly ask the main agent to read the canonical SKILL.md and follow it with the given request. This fallback does not waive independent review for code changes or permit writes during explanations.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core development workflows unless a project check specifically depends on it; documentation uses static inspection only.

### Validate

Use the native customization/skill UI; verify actual skill load, canonical references, distinct dispatch, root access and permission/model behavior. Read setup/validation.md for the dry-run checklist.

Official references (checked 2026-12-08):
- https://code.visualstudio.com/docs/agents/reference/agent-skills-reference
- https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference
- https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference
- https://code.visualstudio.com/docs/agent-customization/migrate-customizations
- https://code.visualstudio.com/docs/agents/run/agents-window


## Provider composition and current workflow discovery
Follow [setup/tools.md](../setup/tools.md) and [setup/project.md](../setup/project.md). Keep approved provider source outside automatic skill discovery unless deliberately registered and tested; verify actual host invocation or explicit local reference fallback and dependency closure. Do not assume cross-host compatibility. Register only one native entry per enabled daily command, forwarding mode/arguments to canonical SKILL.md. Read provider registry and references relative to workflow home. Validate explicit invocations for refactor audit/apply, UI preserve/redesign/audit (if enabled), feature resume and quick/standard/extended, explain technical/business, documentation technical project/module and business, and bug; no duplicate entries or provider auto-handoff. Follow [validation](../setup/validation.md).

## Manual marketplace skill maintenance
Register the canonical [update-skills](../templates/runtime/.agents/skills/update-skills/SKILL.md) using verified host discovery or one thin native wrapper; use explicit canonical-file invocation if manual-only exposure cannot be verified. Use native manual-only metadata only if supported by the actual installed host. Example: `/update-skills check all` or `/update-skills upgrade plan`. Do not auto-invoke it, attach hooks, schedule checks or run it on workflow entry/resume. Validate check is read-only, upgrade waits for Stop 0, and provider registry is shared with the other configured hosts. No additional tools are mandatory.

## Newcomer documentation
Register [documentation](../templates/runtime/.agents/skills/documentation/SKILL.md) as an explicit-only canonical skill (one native entry if verified, otherwise explicit-file invocation), with the same approved manual-only strategy. Example: `/documentation project` or `/documentation module preview Authentication`; `/documentation business preview project` for the business tutor flow. Validate local read-only reuse of explain-code's matching technical or business teaching layer and selected Deep Wiki research/composition and optional domain-modeling bindings or fallback, tutor draft/preview without writes and exact documentation-only Stop 1 (technical) or Stop 0 (business) before saving. No mandatory extra provider, tool, agent or automatic trigger. Use the centralized setup/tools.md compatibility review; do not register a whole wiki plugin.

For enabled redesign, verify the selected `design-image` adapter and actual image retrieval/viewing in this exact host/environment separately from `ui-concept` skill discovery and browser screenshot access. Follow centralized setup/tools.md and setup/validation.md; do not assume native generation, MCP access or API entitlement from host name. Confirm user-accessible preview; if unverified, report redesign image readiness separately from preserve mode. No setup-generated real project mockups, runtime installation or implicit external generation permission.

## Context-efficient execution (v2.16)
Verify installed host/version can read targeted Markdown sections and local symbols, and identify actual native context/usage/compaction and worker capabilities where exposed. Record observed support, limitations and full-required-file fallback; no assumed commands, private-state scraping, automatic reset, model change or paid telemetry. Use canonical compact execution contract and selected stage sections, inline by default for cohesive work, scoped independent workers only when justified. Preserve mandatory project rules, exact approvals, actual proof, UI gates and independent review. Framework authoring/benchmark skills are not daily runtime bindings.
