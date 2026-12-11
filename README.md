# AI Agent Workflow Setup v2.7 — Cross-page UI consistency and redesign

One setup kit for GitHub Copilot, Cursor, Claude Code and Codex. Configure project-specific agents, shared rules and skills for a single repository or multiple repositories. No external SDLC framework or custom installer required. Approved project/browser tools are configured during setup when needed.

## Quick start

1. Open your project (or its existing workspace) in your coding assistant. Extract this complete kit or clone the kit repository into an accessible location; keep its directory structure, including hidden folders. You may keep the kit outside application repositories. The assistant must be able to read it.
2. Tell the AI:

   > Use this kit and setup for me.

3. Answer the setup questions about coding assistants, backend/frontend/SQL/Terraform scope, repository locations and workspace, existing conventions, tests, models, UI enhancement, required tools and optional integrations. If multiple repositories are needed, follow the workspace instructions provided by the assistant.
4. Review the proposed files and approve the exact configuration and separately listed tool installation actions at Stop 0. The assistant creates approved configuration, installs approved missing tools, and verifies capabilities before handoff. Review and commit the setup yourself.

## Instructions for the AI — start here

When the developer asks to use this kit for setup (including the short prompt above), treat this README as the public entry point. Read [coordinator.md](coordinator.md) in full, then follow its interview, inspection, module selection, Stop 0 approval, generation and validation instructions. Resolve links relative to this kit's actual directory. Always read [setup/best-practices.md](setup/best-practices.md) to discover and retrieve approved project-specific references during setup. Always read [setup/tools.md](setup/tools.md) during setup, including upgrades; detect prerequisites, propose exact installation/configuration actions and execute approved missing-tool setup and smoke checks before declaring readiness. Read only selected host guides and other required setup modules. If the kit or required repositories are not accessible, ask for the missing location/access; do not guess or silently substitute a different workflow. Do not create files, install tools, or alter IDE settings before Stop 0. No application changes or implicit permission to download packages. Do not install this README or coordinator as an always-on runtime instruction or agent. For an existing installation, inspect and reconcile it with approval; preserve customizations.

The coordinator is the internal setup procedure, not a runtime Coordinator. Once installed, the selected IDE's main agent handles daily tasks.

## Feature brainstorming (v2.6)

Every new feature begins with document-grounded brainstorming: minimal intake, inspect relevant code and existing domain docs, resolve consequential questions in dependency order, agree vocabulary and concrete scenarios, confirm understanding, then continue the selected level. Quick keeps this compact; Standard uses S1, Extended uses E1 after E0 preflight. Optional approved upstream `grill-with-docs` (with its `grilling` and `domain-modeling` dependencies) is configured during setup via [tools.md](setup/tools.md); otherwise the built-in session remains mandatory. No separate daily command, runtime downloads or automatic glossary/ADR edits. Decisions are recorded in the existing four feature files; shared-doc changes require separate approval. See [brainstorming.md](templates/runtime/.agents/skills/implement-feature/references/brainstorming.md). Existing task records can resume without replaying settled discovery.

## Daily use

| Task | Copilot / Cursor / Claude Code* | Codex* |
|---|---|---|
| Small feature | `/implement-feature quick Add tooltip` | `$implement-feature quick Add tooltip` |
| Normal feature | `/implement-feature standard APP-101` | `$implement-feature standard APP-101` |
| Complex feature | `/implement-feature extended APP-102` | `$implement-feature extended APP-102` |
| Bug repair | `/fix-bug APP-103` | `$fix-bug APP-103` |
| Beginner-friendly explanation | `/explain-code simple How does login work?` | `$explain-code simple How does login work?` |
| In-depth explanation | `/explain-code technical Trace login across FE and BE` | `$explain-code technical Trace login across FE and BE` |
| Audit code quality | `/refactor-code audit backend` | `$refactor-code audit backend` |
| Propose and apply approved refactors | `/refactor-code apply src/services` | `$refactor-code apply src/services` |
| Audit and improve UI (optional FE workflow) | `/enhance-ui Improve mobile itinerary` | `$enhance-ui Improve mobile itinerary` |

*Use the verified native skill invocation or approved explicit-file fallback for your installed host. These are prompts, not shell commands. Feature defaults to `standard`; explanation defaults to `simple`.

`explain-code` is strictly read-only: it traces real source code, uses diagrams and cites actual snippets with repository paths and line ranges. It does not implement changes, run tests, call application endpoints or create task notes. See the [explanation skill](templates/runtime/.agents/skills/explain-code/SKILL.md) for its complete behavior.

## Evidence-driven refactoring (v2.0)

The [refactor-code skill](templates/runtime/.agents/skills/refactor-code/SKILL.md) detects language/framework versions, scans approved roots, selects applicable official/approved practices and produces prioritized findings with actual before snippets, proposed after snippets, source citations, reasons, risks and verification. Default `audit` is read-only; `apply` still requires Stop 1 before edits. Preserve observable behavior using baseline and post-change checks, independent review and existing delivery gates. No analyzer or external skill is mandatory; select capabilities through tools.md. Upgrade by approving the new complete skill directory, shared workflow integration and host discovery; preserve existing settings.

## Architecture and frontend organization (v2.0)

Refactor-code now reviews cohesive component/module boundaries, feature organization, dependency direction and frontend state/data ownership, with actual before/after file trees and snippets. For frontend it evaluates the existing responsive styling system against the applicable project-owned guidance; no CSS library is a universal dependency. New framework or styling-system adoption is a separately approved proposal. See [code organization](templates/runtime/.agents/skills/refactor-code/references/code-organization.md) and [frontend architecture](templates/runtime/.agents/skills/refactor-code/references/frontend-architecture.md). Audit is source-only and read-only; approved frontend refactors affecting rendering or interactions require comparable browser evidence. Upgrade the complete refactor-code directory, reconcile local changes at Stop 0, and validate the new references. In v2.0 this was scoped to refactoring; v2.1 also routes applicable practices into feature planning and targeted bug repair.

Example: `/refactor-code audit frontend organization and responsive styling` (Codex: `$refactor-code audit frontend organization and responsive styling`).

## Code intelligence and visual learning (v1.7)

The explanation skill now loads a focused investigation procedure, exactly one mode reference, diagram guidance and an evidence-quality check. Simple mode teaches purpose, concepts and short source-backed steps; technical mode traces actual call/data paths, contracts, branches and examples. Reuse an approved existing code index (e.g. Graphify) only for verified read-only local queries; otherwise search source directly. The new [public-skill provenance reference](templates/runtime/.agents/skills/explain-code/references/public-skills.md) maps adapted Microsoft Deep Wiki and GitHub techniques to our local references. No full wiki plugin, external skill downloads or extra agents are required. Optional rendering tools or upstream references are configured only through the [tool guide](setup/tools.md), with explicit approval. Explanations remain in chat by default; no graph refresh, runtime execution, network calls or file writes.

## Connected feature and bug workflows (v1.6)

During setup, select capabilities and ask which tools the developer already uses or wants to enable. Native, CLI, MCP, internal and manual options are supported; no named product is installed by default. [setup/tools.md](setup/tools.md) defines one reusable profile, official-source installation planning, permissions and capability smoke checks. Git-managed roots require reliable Git evidence; an extra code index, ticket tracker and provider adapter are optional unless project policy requires them.

At runtime, feature and bug skills use the installed `.agents/workflow/development-tools.md` to resolve tickets, select source-search methods, capture Git evidence, plan delivery and link actual PR/MR URLs to the issue after approval. Any code index is a navigation aid, not a source of truth. No cloud semantic indexing, automatic hooks, commits, pushes, PRs/MRs or issue-tracker writes are implied by enabling a tool. Stop 1/2/3 remain unchanged. No additional tool-specific daily command is necessary.

## Browser-driven UI/UX engineering (introduced in v1.5)

When writable frontend scope is selected, offer `enhance-ui`. Ask which browser adapter the developer uses or prefers; reuse a verified suitable capability, or propose alternatives without selecting one silently. Browser interaction and actual screenshot viewing are required, not a specific product. Testing and accessibility tools are chosen from project needs. Use [setup/tools.md](setup/tools.md); no runtime installation.

The [UI enhancement skill](templates/runtime/.agents/skills/enhance-ui/SKILL.md) starts the actual local frontend with permission, captures and views screenshots, audits user journeys, proposes a design and measurable acceptance criteria, stops for approval before source edits, implements incrementally, re-renders and verifies comparable evidence, and obtains independent review and visual acceptance before separate delivery approval. No browser access or screenshot viewing means no verified visual audit. Audit-only requests stop at the proposal.

## Project-specific engineering knowledge (v2.5)
The static 55-record technical catalog has been removed. During setup, [best-practice acquisition](setup/best-practices.md) detects each existing stack or asks for the intended stack for new projects, proposes approved official/internal sources, retrieves authorized content after Stop 0 and generates a concise project-owned reference library. The [runtime resolver](templates/runtime/.agents/workflow/project-knowledge.md) selects only relevant local guidance; no runtime downloads or mandatory framework/tool. Refactor, feature, bug and UI workflows use matching reference IDs and evidence; explanation may consult them read-only. Upgrade by approving removal of the old stock catalog and reconciliation of custom rules; retain historical task records. Refresh only by approved setup/refresh, not each task.

## Engineering practices and feature execution

The feature and bug workflows now apply five shared practice references at the point of use: decision-driven discovery and Example Mapping, focused source reading and smallest complete change, genuine test-first evidence, scoped delegation and multi-root compatibility, and snapshot-bound independent review. These are procedures, not new commands. Quick reduces planning detail but retains quality gates. See [practice mapping and upgrade notes](PRACTICES.md).

## Feature workflow quality (v1.4)

Each selected level defines objectives, required inputs, concrete execution steps, practice loading, expected outputs and exit criteria. Quick stays compact; Standard separates discovery, specification and design before one plan approval; Extended preserves separate intent/spec/plan/implementation confirmations in one durable task folder. All levels retain shared quality gates. See the [Quick](templates/runtime/.agents/skills/implement-feature/references/quick.md), [Standard](templates/runtime/.agents/skills/implement-feature/references/standard.md) and [Extended](templates/runtime/.agents/skills/implement-feature/references/extended.md) references. Existing installations can upgrade only these feature files and the entry skill after Stop 0, if their v1.3 shared practices are intact. Reconcile local customization rather than overwriting it; never switch an in-flight task without approval.

## Kit structure and maintenance

- [coordinator.md](coordinator.md): internal setup interview and approval.
- [setup/](setup/): workspace, [central tool installation](setup/tools.md), shared configuration, agent templates and validation.
- [hosts/](hosts/): native integration instructions; load only selected hosts.
- [templates/runtime/](templates/runtime/): portable runtime content to install into the project.

Customize installed canonical rules, skills and roles, not native wrappers. Changes to this distribution do not automatically upgrade installed projects. To upgrade an existing installation, use the same setup prompt with this v2.7 kit; inspect installed versions and approve a minimal diff at Stop 0. For v1.4, add the optional UI skill/references, adjust shared workflow, approved UI role extensions and setup records, validate selected host discovery, and install only missing approved tools. For v1.5 upgrades, add the development-tools runtime reference, update feature/bug routing and shared delivery instructions, and approve only missing selected tools. For v1.6 upgrades, reconcile the complete explain-code directory (SKILL.md and six references), setup capability records and validation guidance. Preserve all five SDLC process procedure bodies, feature depth, UI and bug behavior; reconcile local explanation customizations rather than overwrite. No new mandatory dependency for explanations. Preserve local customizations, host entries and confirmed setup answers. No new runtime agent is required. Projects without writable FE keep the four core daily workflow skills. Browser tool readiness is reported per host and execution environment.

## Sources and compatibility

Project philosophy: [original base.md](https://github.com/longle997/ai-sdlc-workflow/blob/main/base.md). Feature depth and evidence-driven bug repair are informed by [Pirates SDLC](https://github.com/khanhtoanng/pirates-sdlc-plugins/tree/main); no dependency on its runtime. Host references are included in the host guides, checked December 8, 2026. Installed capabilities and enterprise policies may differ. Cursor legacy documentation redirected to newer product documentation during research; verify paths against the actual installation. Browser tooling references: [Playwright CLI](https://github.com/microsoft/playwright-cli), [official skill installation](https://playwright.dev/agent-cli/skills), [Playwright MCP](https://github.com/microsoft/playwright-mcp) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (checked December 9, 2026). Static package checks do not establish host execution success.

## Feature task records (v2.2)
Every `implement-feature` mode uses a confirmed folder under the configured feature task parent (proposal: `docs/development/<ticket-id-or-task-name>/`). The main agent creates `state.json`, then `intent.md`, `spec.md` and `plan.md` as stages run. All four must be persisted before Stop 1. Quick/Standard approve the three document revisions together; Extended retains separate approvals. Plan's contract stays revision-bound; its execution journal and state track slices, checks, review, delivery and blockers. Use `/implement-feature resume APP-101` (Codex `$implement-feature resume APP-101`) to continue after validating actual records and source. See [task-record protocol](templates/runtime/.agents/skills/implement-feature/references/task-record.md). The folder-name/write grant does not authorize application changes. Other skills keep existing note policies. Upgrade at Stop 0: copy the full feature directory and reconcile shared rules and configured task parent; do not create/migrate active task records or modify source at setup.

## Execution monitoring (v2.3)
Every enabled daily skill loads the canonical [execution monitoring protocol](templates/runtime/.agents/workflow/execution-monitoring.md). It reports actual stage, current action, main/sub-agent executor, observed worker events, evidence, approvals and blockers. No new monitoring service, dependency or runtime agent. Feature tasks use their existing state.json and journal; all other skills use chat (and existing authorized notes only where applicable). Upgrade by reconciling the changed canonical files and references at Stop 0; no migration of active feature records or tool installation solely for monitoring. Hosts without streaming or worker visibility must disclose that limitation rather than simulate telemetry.

## Lifecycle quality and governance (v2.4)
See [playbook assessment](PLAYBOOK-ASSESSMENT.md) for the page-grounded gap analysis and [lifecycle setup](setup/lifecycle-controls.md) for the adoption choices. The [canonical lifecycle references](templates/runtime/.agents/workflow/lifecycle/README.md) strengthen policy/source authority, executable proof and test integrity, plan-to-diff drift checks, independent review and release handoff, maintenance feedback and AI configuration regression evaluation. Existing five skills and Stop gates are retained; no mandatory new tool, agent, deployment workflow or background service. Optional [frozen-file comparator](setup/guardrails/check_frozen.py) detects changes to enumerated proof files and is not an enforcement boundary. [Evaluation cases](setup/evals.md) are specifications, not live model tests. Upgrade through the same setup prompt and Stop 0, preserve customizations, do not migrate active tasks silently. The playbook is a vendor-authored technical guide, not a universal standard; provider-specific examples are not blindly copied.

## Two UI enhancement flows (v2.7)
- `/enhance-ui preserve <goal>` (default): inventory related pages/shared consumers, group inconsistencies and improvement opportunities, preserve design language, approve explicit propagation and verify affected routes.
- `/enhance-ui redesign <page>`: same cross-page audit, then brainstorm design options using an approved concept provider (e.g. frontend-app-builder) or built-in fallback; select a concept, approve exact scope/ACs, implement and compare actual render to concept.
- Add `audit` after mode to stop at recommendations, e.g. `/enhance-ui preserve audit Review row actions`. Use `$enhance-ui` in Codex. No new daily command. See [cross-page consistency](templates/runtime/.agents/skills/enhance-ui/references/cross-page-consistency.md) and [redesign brainstorming](templates/runtime/.agents/skills/enhance-ui/references/redesign-brainstorming.md). Provider setup is optional and follows [tools.md](setup/tools.md). Upgrade complete UI skill directory only if enabled, preserving existing tools and project customizations.
