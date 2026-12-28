# Cursor setup

Load only if selected. Confirm installed Cursor version and whether editor or CLI is used. Cursor's prior documentation URLs redirected to a newer product documentation site during review; these legacy Cursor paths are candidates, not verified guarantees for every version. Use the installed customization settings and safe discovery checks as authority. Do not install a new product or migrate the user automatically.

Follow the [interactive setup stages and resume protocol](../coordinator.md) and [tool authentication checkpoint](../setup/tools.md). Record actual host/surface/environment per tool; do not assume authentication or availability is shared with another host. If login, administrator consent, reload or reconnect is required, give the user the verified manual steps and mark dependent capabilities PENDING until actual recheck. Never copy credentials between hosts.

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

Try native canonical discovery of `.agents/skills`; if unavailable, generate thin `.cursor/skills` entries using setup/project.md. Do not register an identical `.cursor/commands` entry unless skills are unsupported and a command-only fallback is explicitly approved. Ensure one visible entry per skill, manual invocation policy when supported, and explicit-invocation guard in canonical body. Open confirmed workspace with workflow home and all needed roots; verify actual access in Cursor and the chosen local session. Type `/implement-feature quick Add tooltip` or select the skill and give the level/request; `/fix-bug APP-102`; `/explain-code technical Trace login` or `/explain-code business How does checkout refund a customer?`. For unsupported native discovery use explicit canonical file-based invocation. If cross-root dispatch is unsupported, use scoped sessions and handoffs.

### Tool installation and optional UI workflow

All installation, selected vendor skills, adapter registration, and tool smoke checks are centralized in [setup/tools.md](../setup/tools.md). Do not duplicate install commands or silently install anything. When writable FE and enhance-ui are approved, register its canonical entry using the same native discovery rules; verify local terminal/browser reachability and actual screenshot viewing in this host. Invoke `/enhance-ui Improve mobile itinerary` or select the native skill; use the explicit canonical-file fallback if approved. Keep selected vendor instructions canonical and explicitly read the installed path when needed. If UI tooling is unavailable, report BLOCKED/PENDING rather than claim visual readiness. Browser tooling is not required for the four core development workflows unless a project check specifically depends on it; documentation uses static inspection only.

### Validate

Use installed Cursor's customization/agent settings and observe actual file loading and dispatch. Run the read-only dry run from setup/validation.md. Record native paths as pending until confirmed. Do not assume agent configuration works because the directory exists.

References (checked 2026-12-08):
- https://cursor.com/changelog/2-4 (skills and subagents announcement)
- https://cursor.com/blog/agent-best-practices (rules and skills concepts)
- https://cursor.com/docs/context/skills (legacy URL, redirects; verify installed product)
- https://cursor.com/docs/context/subagents (legacy URL, redirects; verify installed product)


## Provider composition and current workflow discovery
Follow [setup/tools.md](../setup/tools.md) and [setup/project.md](../setup/project.md). Keep approved provider source outside automatic skill discovery unless deliberately registered and tested; verify actual host invocation or explicit local reference fallback and dependency closure. Do not assume cross-host compatibility. Register only one native entry per enabled daily command, forwarding mode/arguments to canonical SKILL.md. Read provider registry and references relative to workflow home. Validate explicit invocations for refactor audit/apply, UI preserve/redesign/audit (if enabled), feature resume and quick/standard/extended, explain technical/business, documentation technical project/module and business, and bug; no duplicate entries or provider auto-handoff. Follow [validation](../setup/validation.md).

## Manual marketplace skill maintenance
Register the canonical [update-skills](../templates/runtime/.agents/skills/update-skills/SKILL.md) using verified host discovery or one thin native wrapper; use explicit canonical-file invocation if manual-only exposure cannot be verified. Use native manual-only metadata only if supported by the actual installed host. Example: `/update-skills check all` or `/update-skills upgrade plan`. Do not auto-invoke it, attach hooks, schedule checks or run it on workflow entry/resume. Validate check is read-only, upgrade waits for Stop 0, and provider registry is shared with the other configured hosts. No additional tools are mandatory.

## Newcomer documentation
Register [documentation](../templates/runtime/.agents/skills/documentation/SKILL.md) as an explicit-only canonical skill (one native entry if verified, otherwise explicit-file invocation), with the same approved manual-only strategy. Example: `/documentation project` or `/documentation module preview Authentication`; `/documentation business preview project` for the business tutor flow. Validate local read-only reuse of explain-code's matching technical or business teaching layer and selected Deep Wiki research/composition and optional domain-modeling bindings or fallback, tutor draft/preview without writes and exact documentation-only Stop 1 (technical) or Stop 0 (business) before saving. No mandatory extra provider, tool, agent or automatic trigger. Use the centralized setup/tools.md compatibility review; do not register a whole wiki plugin.

For enabled redesign, verify the selected `design-image` adapter and actual image retrieval/viewing in this exact host/environment separately from `ui-concept` skill discovery and browser screenshot access. Follow centralized setup/tools.md and setup/validation.md; do not assume native generation, MCP access or API entitlement from host name. Confirm user-accessible preview; if unverified, report redesign image readiness separately from preserve mode. No setup-generated real project mockups, runtime installation or implicit external generation permission.

## Context-efficient execution (v2.16)
Verify installed host/version can read targeted Markdown sections and local symbols, and identify actual native context/usage/compaction and worker capabilities where exposed. Record observed support, limitations and full-required-file fallback; no assumed commands, private-state scraping, automatic reset, model change or paid telemetry. Use canonical compact execution contract and selected stage sections, inline by default for cohesive work, scoped independent workers only when justified. Preserve mandatory project rules, exact approvals, actual proof, UI gates and independent review. Framework authoring/benchmark skills are not daily runtime bindings.
