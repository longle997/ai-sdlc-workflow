# AI Agent Workflow — Setup Coordinator

Version 2.7 | New projects | Copilot · Cursor · Claude Code · Codex

This is the internal setup procedure invoked by the public [README.md](README.md). It is a setup guide, not a runtime agent, skill, plugin or service. Do not install it into the project's always-on context. Keep this folder intact while setting up. The selected coding assistant remains the main agent during daily development.

## Goal

Create a small, project-owned configuration with shared rules, skills and technical agent roles. Support one repository, a monorepo, or several independent repositories. Generate only the selected areas and host entries. Four core daily skills: `implement-feature` (quick, standard, extended; default standard), `fix-bug`, read-only `explain-code` (simple or technical; default simple), and `refactor-code` (audit or apply; default audit). Optionally enable a fifth daily skill, `enhance-ui`, for writable FE scope only. Host invocation syntax may differ. No external SDLC plugin, mandatory state machine or synchronization service. The installed feature, bug, refactor and UI enhancement workflows apply the canonical engineering practices at their defined activities; no opt-out for required quality gates. UI tooling is conditional on the selected scope.

## 1. Start the conversation (read-only)

Ask the developer the following questions in small batches. If an answer is already supplied or can be established by safe read-only inspection, propose it for confirmation instead of asking again. Use the host's question interface if available, otherwise chat. Never invent repository facts, tools, model IDs or checks.

### Batch A — hosts and scope

1. Which coding assistants should be configured? GitHub Copilot (VS Code), Cursor, Claude Code, Codex, or any combination? Which installed version/harness/surface (desktop, CLI, VS Code integration) will you use? Do not infer that an extension and its standalone CLI have identical support.
2. Which technical areas should the AI manage: backend (BE), frontend (FE), SQL, Terraform, or a subset? Do you use another area? For each, choose AI-writable, reference-only or excluded. Default: only explicitly included areas, never assume all four.
3. Is the code in one Git root, a monorepo, or separate repositories? Which local folders map to the areas? Are the required repositories already cloned and accessible?
4. Which existing repository should be the workflow home? Prefer an included main application repository (often BE; FE for FE-only); confirm the choice. Will all daily workflows launch from this home or an approved workspace containing it?

If multiple repositories are required, read [setup/workspace.md](setup/workspace.md) and show the exact workspace layout/launch instructions for selected hosts. Ask the developer to open/create the workspace and grant only needed access before setup continues. A missing reference-only repository is a limitation; a missing required writable repository blocks the corresponding scope. Do not clone, change IDE settings, create workspace files or widen permissions without approval. If only a single area is chosen, do not generate the others.

### Batch B — inspect then confirm

Read [setup/tools.md](setup/tools.md), [setup/shared-configuration.md](setup/shared-configuration.md), [setup/agents.md](setup/agents.md) and only the selected host guides below. Inspect manifests, folder structure, existing AGENTS/CLAUDE files, native config, source conventions, CI and Git status/remotes in each included root. Never read credential values. Present inferred answers and ask only unresolved questions:

- Per root: stack, architecture and approved company rules/skills; exact build, lint, test and validation commands; safe local environment and test policy (including whether new tests are allowed).
- Agent roster: one builder and independent reviewer per writable area; test runner, docs-sync and security-reviewer only where enabled. Who handles missing capabilities? Confirm FE alias (`ui` by default, or `fe` consistently).
- Model policy per selected host: default/inherit for builders where supported; preferred available model for supporting roles. Never assume Sonnet is available in Codex. Respect organization policy; request approval for material fallback.
- Delivery per root: confirm actual source-control interface, remote provider/host/project (or local only), base branch, branch naming, commit/push/review policy and feature task-record parent and record commit policy, plus other-workflow notes location. Ask which issue tracker and collaboration adapter the developer already uses, or whether manual handoff is preferred. No product defaults.
- Tool plan: follow tools.md capability catalog and generic profile; inspect first and ask which tools the developer uses or wants to enable, including native, CLI, MCP, internal, manual or disabled options. Resolve exact official/approved installation and configuration per host/environment/root. For writable FE offer enhance-ui and confirm chosen browser adapter, startup/origins, test data, artifact path and screenshot viewing. Do not install yet.
- Feature brainstorming: confirm whether the developer wants the approved `grill-with-docs` composition, another approved interview provider or the built-in protocol. Use tools.md for external-skill profile and scope; inspect existing glossary/ADR layout and confirm shared-doc write policy. Default to task-record-only writes with per-task grant. No automatic shared-doc writes.
- Refactoring: confirm supported language/framework targets, project conventions, approved reference sources, optional read-only analyzer capabilities, and characterization-test policy. No product is required; record limitations and read-only audit scope.
- Code explanation: confirm any approved source-discovery adapter supports strictly read-only local queries (including no cache/log writes); otherwise use direct source. Optional local renderer and upstream reference-only skills follow the same generic profile. Workflow explanation procedures need no extra installation.
- Shared configuration: existing sources to retain, canonical locations, host-native discovery or compatibility wrappers, and any capability blockers. No duplicate editable instruction bodies.

Read [setup/best-practices.md](setup/best-practices.md) before the proposal; confirm detected or intended stack, source access and acquisition plan. Read [setup/lifecycle-controls.md](setup/lifecycle-controls.md) before the proposal. Confirm artifact authority, policy owners, test proof protection, review rubric, control assurance, optional evals and release/maintenance boundaries. Preserve existing controls. Select no automation by default; mandatory unverified controls block affected actions.

### Batch C — proposal and Stop 0

Show a concise proposal containing:

| Item | Proposed value |
|---|---|
| Hosts / versions | confirmed or pending validation |
| Roots / areas / access | alias, actual path, Git root, writable paths |
| Workflow home and launch route | explicit |
| Agents / models | by area and host |
| Rules / skills / tests | source, commands, permissions |
| Native entry points | one discovery route per host and enabled daily skill |
| Project knowledge | per-root stack/version evidence, approved source acquisition, exact generated files, retention and refresh policy |
| Tool plan | exact approved versions, commands, scope, side effects, smoke checks, missing/manual actions |
| UI enhancement | enabled/disabled, FE scope, browser adapter, local startup/auth/data/evidence plan |
| Refactoring | full canonical skill and eight references; audit scope, approved guidance/analyzers, verification policy |
| Code explanation | canonical six references, approved read-only discovery capability or source fallback, optional renderer/reference-only skill plan |
| Delivery / notes | per-root delivery policy, one feature task-record parent and other-workflow notes location |
| File changes | create, retain, approved diffs; existing customizations |
| Limitations | missing roots, discovery/dispatch, test environment |

**Stop 0:** wait for explicit approval of the configuration and exact file changes. Approval covers exact setup files and separately enumerated tool actions only if the developer explicitly approves both. Before Stop 0 no installs, downloads or settings changes. After Stop 0 execute approved tool actions via tools.md during setup; any unapproved install, global change or changed version requires separate approval. Do not edit application source, run daily workflows, commit, push or write to external issue services during setup. Only separately approved authentication and read-only integration smoke queries to named resources are allowed after Stop 0. Treat existing instruction conflicts as a reconciliation proposal, not an overwrite.

## 2. Load only the required modules

| Module | When to read |
|---|---|
| [setup/workspace.md](setup/workspace.md) | Always; workspace and repository mapping |
| [setup/shared-configuration.md](setup/shared-configuration.md) | Always; canonical sources and wrappers |
| [setup/agents.md](setup/agents.md) | Always; roster and role templates |
| [setup/best-practices.md](setup/best-practices.md) | Always; project-specific guidance acquisition and refresh |
| [setup/tools.md](setup/tools.md) | Always; detect, approve, install/configure and smoke-test required tools |
| [hosts/github-copilot.md](hosts/github-copilot.md) | Copilot selected |
| [hosts/cursor.md](hosts/cursor.md) | Cursor selected |
| [hosts/claude-code.md](hosts/claude-code.md) | Claude Code selected |
| [hosts/codex.md](hosts/codex.md) | Codex selected |
| [setup/lifecycle-controls.md](setup/lifecycle-controls.md) | Always; policy and controls |
| [setup/evals.md](setup/evals.md) | Always; choose applicable evaluation cases, execute only with approval |
| [setup/validation.md](setup/validation.md) | Always; acceptance checks and maintenance |
| [templates/runtime/](templates/runtime/) | Copy approved runtime content; not setup instructions |

## 3. Execute approved tool setup and generate files

Use [setup/tools.md](setup/tools.md) as the only installation procedure. First install approved missing prerequisites in dependency order; reconcile tool-specific native config and selected approved vendor skills (when applicable) with the approved file plan (after home is established). Run smoke checks only with approved scope. Record versions, actual paths and capabilities. Missing tools or manual/admin actions remain PENDING/BLOCKED; do not mark dependent workflows ready or silently skip required setup. Reuse already verified tools. Do not change application code or run unapproved actions. If the proposal changes, obtain revised approval before continuing.

After Stop 0 execute the approved source acquisition and generate the project knowledge library using setup/best-practices.md; reconcile any missing sources before declaring readiness. Follow shared configuration and selected host guides. Copy the four complete core runtime skill directories (including all six explain-code and eight refactor-code references), the complete `enhance-ui` directory only when enabled, and the common workflow references, complete lifecycle directory and complete practices directory to the workflow home, including the hidden `.agents` directory; generate local AGENTS.md, scoped rules, useful technical skills, shared roles and native agent entries from confirmed facts. Resolve placeholders; do not leave guessed paths or commands. All runtime references must resolve to installed project files, not this setup package. Preserve existing approved policies. No role for excluded or reference-only areas (unless an explicitly read-only investigation role is approved).

Choose one discoverable entry per host and enabled logical skill; do not count official browser/technical skills as daily workflows; reuse the same canonical body. If discovery/wrappers cannot be validated, stop that host's setup or offer the documented manual invocation fallback. Do not create duplicated copies silently. Re-running setup with unchanged answers should produce no substantive changes.

## 4. Validate and hand off

Follow [setup/validation.md](setup/validation.md) and the tools.md smoke checks. Report selected enabled daily skills (four core, fifth only with writable FE and opt-in), and readiness separately for each host and tool. Report actual results and explicitly distinguish generated from runtime-verified. Give per-host startup and invocation examples, canonical files to customize, and any manual action. Do not claim native sub-agent dispatch, model choice or cross-root access unless observed. Ask the developer to review the diff and commit themselves.

## Daily use after setup

- Copilot / Cursor / Claude Code (when slash skills are discovered): `/implement-feature quick Add tooltip`, `/implement-feature standard APP-101`, `/implement-feature extended APP-102`, `/fix-bug APP-103`, `/explain-code simple How does login work?`, `/explain-code technical Trace login across FE and BE`.
- Codex: `$implement-feature quick Add tooltip`, `$implement-feature standard APP-101`, `$implement-feature extended APP-102`, `$fix-bug APP-103`, `$explain-code simple How does login work?`, `$explain-code technical Trace login across FE and BE` (or select the skill through the host UI).
- Refactor: `/refactor-code audit backend` or `$refactor-code apply src/services` in Codex (use native invocation); audit stops at findings, apply requires exact Stop 1 approval.
- If UI enhancement is enabled: `/enhance-ui Improve mobile itinerary` or `$enhance-ui Improve mobile itinerary` in Codex; use approved native invocation/fallback. Start the local app and inspect real UI before proposing edits; no installation during runtime.
- The main agent owns approvals, delegation and integrated verification for feature/bug/UI/refactor work. `explain-code` is read-only and does not enter implementation, review or delivery gates. Technical agents remain scoped. Do not load this coordinator again for daily work.

## v1.8 engineering capability handoff

Report capability readiness per root, host and environment using the generic tool profiles: source-control, discovery/index freshness if selected, issue reads/comment policy, provider and CI read/delivery policy, browser and optional capabilities. Include exact canonical runtime reference paths and manual fallbacks. Never infer readiness from installation alone.

## Architecture refactoring setup (v2.0)
Install the complete refactor-code directory including both organization references. Reuse existing framework, styling and design-system conventions and record confirmed preferences in target-root instructions. Offer no mandatory frontend framework or CSS library. For UI-affecting refactor apply, verify selected browser capability even when enhance-ui is not installed; source-only audit remains available. Use generic tool profiles for any separately approved dependency or browser setup. Preserve local customizations and approval gates.

## Project knowledge acquisition (v2.5)
Follow [setup/best-practices.md](setup/best-practices.md) during every setup and approved refresh. Inspect roots and existing standards; for empty projects ask for intended stack/version and unresolved choices. Prepare source acquisition and generated knowledge file plan before Stop 0. After approval retrieve authorized official/internal material, generate concise project-specific references and index, and record actual source/coverage status. No stock technical catalog is copied. Reconcile removal of old stock catalog only after approval, preserving custom rules and historic task records. All selected hosts must resolve the generated index; report incomplete or blocked coverage honestly.

## Feature task persistence (v2.2)
During setup, ask for the feature record parent relative to the single workflow-home root (suggest `docs/development/` only if no existing convention) and whether record files are local-only or eligible for explicitly approved delivery. Record in home AGENTS.md; verify containment/access and commit policy without creating task folders at setup. Install the complete feature skill directory, including task-record.md and all four nested templates (including JSON), not just Markdown files. At runtime each task requires confirmation of the exact ID/name, folder and record-write grant. Do not infer approval from setup. For upgrades, reconcile existing notes without silent migration. Validate folder collisions, revision gates, persistence failure and resume in a disposable authorized fixture. Other workflow notes are unchanged.

## Execution monitoring (v2.3)
Include the canonical `workflow/execution-monitoring.md`, updated skill entries, shared delegation instructions and feature template/checkpoint updates in the approved generation plan. Inspect selected hosts for actual progress reporting and native dispatch visibility where available; use ordinary chat as fallback. No extra service, telemetry, installs, new agents or automatic active task migration. Validate each enabled skill resolves the canonical monitoring reference, and report observed vs untested host behavior. Feature records retain schema_version 1 with optional monitoring projection; preserve local customizations and existing gates.

## Lifecycle quality (v2.4)
Include the entire canonical workflow/lifecycle directory, revised shared routing and feature templates in the Stop 0 file plan. Generate a concise authority/control profile in home AGENTS.md or linked approved appendix; no mandatory separate policy file. Use setup/lifecycle-controls.md for decisions and tools.md for any approved tool installation. Validate control assurance per host/action and eval cases; do not run live deployment or production tests. Upgrades preserve existing records and do not silently migrate state. Runtime review-feedback and maintenance handoffs use the existing skills and approvals. Report generated, tested and unverified separately.

## Document-grounded feature brainstorming (v2.6)
Include the complete feature directory with [brainstorming.md](templates/runtime/.agents/skills/implement-feature/references/brainstorming.md) and updated intent/spec templates in the approved file plan. Use [setup/tools.md](setup/tools.md) for the optional upstream composition; resolve dependency paths and immutable revision during setup and validate the actual selected host. Record provider, load mode, approval, paths/revision, shared-doc policy and fallback in AGENTS.md. Do not add a daily command, runtime agent, full upstream plugin or mandatory tool. Existing task records are not migrated or forced to repeat discovery. Validate the new scenarios in setup/validation.md.

## UI consistency and redesign (v2.7)
For enabled enhance-ui, confirm authorized route/role scope, design-system sources, test fixtures, shared consumer boundaries and optional concept capability (native, approved vendor skill/tool, internal/manual, or built-in). Reuse existing browser and knowledge profiles. Record provider details and concept-only restrictions separately from browser readiness; no provider required for preserve mode. Copy all eight UI references; validate both modes and no-edit audit modifier. Follow setup/tools.md for approved provider acquisition. No application source changes during setup.
