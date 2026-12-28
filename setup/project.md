# Workspace and repository setup

Read during setup. First determine Git roots, not just folders. A monorepo has one Git root and several area paths; separate repositories have independent HEAD, status, branch and delivery. Never treat the parent folder as one Git root unless verified. Use relative paths anchored to a confirmed root and resolve them to actual paths at runtime; do not rely on the terminal's current directory.

## SET2 — project configuration interview

Use the [coordinator](../coordinator.md) stage order. Present observed root and host inventory, then ask only missing project choices: existing vs greenfield (including intended directory if no Git root exists), stack and intended versions, business/architecture scope, root boundaries and workflow home, team policies, role/model preferences, test/build commands, delivery and documentation locations. Confirm intended rather than observed values for a greenfield project; test commands and repository identity may be unknown until the project is created. Never initialize a repository, scaffold an app, change manifests or install project dependencies merely to make the setup wizard pass. Defer such prerequisites, report their dependent readiness, and offer the existing supported workflow when appropriate. Show confirmed project profile and unresolved choices before proceeding to tool selection. Propose checkpoint path and narrow grant under coordinator.md; it is setup-only state, not project knowledge or a feature record.

## Example: separate repositories

```text
project-workspace/
  project.code-workspace         # optional local VS Code workspace file
  project-be/                   # Git root, chosen workflow home
  project-fe/                   # Git root
  project-sql/                  # Git root
  project-terraform/            # Git root
```

For VS Code/Cursor, create or open a workspace with exactly the required folders. Use the IDE's Add Folder to Workspace/open workspace action; verify the selected host session can access all roots. Example portable VS Code workspace (paths relative to the workspace file):

```json
{
  "folders": [
    {"name":"BE","path":"./project-be"},
    {"name":"FE","path":"./project-fe"},
    {"name":"SQL","path":"./project-sql"},
    {"name":"Terraform","path":"./project-terraform"}
  ]
}
```

Remove unselected folders, or mark included reference-only roots read-only using actual host permissions when supported. Do not open an unrelated parent folder containing credentials or other projects. CLI hosts do not require a `.code-workspace` file: launch from workflow home and add only approved extra directories using the host guide. Added directory access does not guarantee agent/skill/instruction discovery. If multi-root sessions are unsupported, use an approved local session/surface that can access all roots, or coordinated scoped sessions with handoffs. Do not pretend the main session can dispatch across roots.

## Repository map (record in workflow-home AGENTS.md)

| Alias | Path relative to home | Git root | Access | Allowed application paths |
|---|---|---|---|---|
| be | . | project-be | writable | confirmed |
| ui | ../project-fe | project-fe | writable | confirmed |
| sql | ../project-sql | project-sql | writable | confirmed |
| terraform | ../project-terraform | project-terraform | writable | confirmed |

Example only. Substitute confirmed paths and policies. Each included root's AGENTS.md records its local stack, scope, checks and link back to workflow home; reference-only roots need not be modified. Use unique names for each area; if multiple BE roots, use explicit aliases such as `be-orders`. For FE-only the FE root can be home. Do not require four repositories. For monorepos use directory scopes, not multiple Git operations.

## Daily coordination

Installed feature, bug and enabled UI enhancement workflows must apply home `.agents/workflow/execution.md`: distinguish visible/relevant/edit-approved/excluded roots, map accepted behaviors to actual contracts and record independent evidence per root.

The main agent reads home instructions and the target root's instructions before delegation. Confirm current root, HEAD, branch, dirty work, write scope and local checks per task. Define shared API/schema/infra contracts before dependent changes. Use parallel work only for independent write scopes and supported host dispatch. A worker receives its target root, allowed paths, contract and relevant instructions. Treat paths outside assigned root as read-only unless separately approved. Run commands from the explicitly assigned root (e.g. `git -C <root> status`); no accidental parent-folder commands.

Each changed Git root gets its own review, checks, approved branch and proposed MR; one ticket can link them. Separate implementation, merge and rollout order. Plan backward-compatible migrations/API changes and rollback requirements; never run production migrations or Terraform apply merely because code was generated. Integration verification must check the actual affected interaction, not just green local checks. Cross-root scope, dependency order, check status and merge dependencies belong in the single feature task plan/journal (other workflows: shared plan/note).

For UI work, record which local FE/BE services and origins are approved, exact launch commands/working directories, fixture/data boundaries and browser/evidence environment. A browser in another container or host may not reach local services; verify access rather than opening a tunnel. Start only approved local processes. For redesign also record the approved design-image tool profile (separate from specialist skill), allowed input data/destinations, cost/usage caps and user-viewable review artifact policy in home AGENTS.md; verify per host. Tool installation, native MCP configuration and smoke checks are centralized in [tools.md](tools.md).

## Optional integrations and permissions

### Approved services

Use only company-approved endpoints and authentication. Configure them only through the approved tool plan in [tools.md](tools.md), at the appropriate user/workspace level through the chosen approved native/CLI/MCP/API interface; do not duplicate global connections in project files. Never commit access tokens or use unapproved external services. In the absence of an approved Jira/GitLab connection, work from the provided issue description and produce a local delivery summary.

| Integration | Usage |
|---|---|
| Selected issue tracker (e.g. Jira, Azure Boards, Linear) | Read explicitly supplied tickets; add MR links only after approval |
| Selected repository provider | Read project metadata, create approved MRs and inspect pipeline results |
| Internal knowledge | Search only when explicitly requested and allowed |
| Local code graph | Optional, if already approved and installed; live source is authoritative |

### Permissions

Use the IDE's native approval/sandbox controls, least-privilege credentials, protected branches and review policies. Markdown instructions alone cannot enforce a boundary. Require confirmation for network writes, commands affecting other systems, destructive actions and access to sensitive data. Exclude sensitive files from agent indexing where the host supports it; do not treat ignore files as security controls.


# Technical agents, rules and reusable skills

Generate only for confirmed writable areas. The native selected assistant is the main agent, not a separate Coordinator. Each technical role has one canonical Markdown file in the workflow home. Name examples are `be`, `ui`, `sql`, `terraform`. For each host create a native entry per enabled role only if that host supports custom agents. Read the selected host guide for metadata and actual dispatch. If unavailable, document the limitation and require an independent review through a fresh human/agent session. Never claim role-play is a subagent.

## Agent roster and models

Generate the following roles for confirmed technical areas. Use `ui` for frontend by default (rename to `fe` only if the developer prefers, consistently everywhere).

| Role | Name pattern | When enabled | Responsibility |
|---|---|---|---|
| Builder | `<area>` | Every AI-writable area | Implement approved scope, targeted checks |
| Code reviewer | `<area>-code-reviewer` | Every AI-writable area | Independent review of actual diff and evidence; read-only |
| Test runner | `<area>-test-runner` | Existing configured test suite, when enabled | Run missing/invalidated required tests; no production edits |
| Docs sync | `<area>-docs-sync` | If project needs dedicated docs support | Update approved documentation only when affected |
| Security reviewer | `<area>-security-reviewer` | If project uses dedicated security review | Read-only security assessment of final relevant diff |

SQL and Terraform need validation and independent review even if they have no unit-test runner. If docs-sync or security agent is not enabled, the main agent owns the applicable checks; independent code review is still mandatory for code changes. No separate intent/spec/architect/debugger agents are needed.

Builders inherit the developer-selected main model where supported. Support roles may use the developer-confirmed lower-cost capable model (e.g. Sonnet) if available. Never guess a model ID, bypass admin policy or claim a particular model ran without host evidence. Omit unsupported model metadata, disclose actual fallback or unknown status, and obtain approval when the configured model policy cannot be honored.

## Canonical role templates

For each enabled role, generate `.agents/roles/<name>.md` using this common body and exactly one specialized role body below; replace all placeholders with confirmed root aliases and allowed paths. The native wrappers must read this canonical file before executing. A reviewer must have separate read-only access where the host supports it; a test runner may run approved local tests but may not edit production code.

```markdown
# Role: <role-name>
You are the <role> for <area> in <root alias and allowed paths>.
Read the root's AGENTS.md, relevant rules, delegated canonical engineering practice references and only the necessary skills/source. Missing required practice instructions are a blocker.
Follow the delegated brief; do not expand scope, change AI configuration, overwrite unrelated edits, or perform delivery or privileged actions.
If the brief conflicts with project policy or cannot be completed safely, stop and report the blocker.
Return: status, inspected/changed files, findings or changes, actual commands/results, contract impacts, outstanding risks and next action.
```

**Builder role body**

```markdown
Implement only the approved change in your assigned paths. Inspect current patterns and dependencies. Read the home .agents/workflow/execution.md and verification.md. For observable behavior changes use a suitable test seam and genuine RED/GREEN per approved slice when feasible and permitted; report actual results or justified exceptions. Make the smallest maintainable change. Run targeted checks and record evidence. Do not approve your own code. Return the diff summary, affected acceptance criteria and anything the reviewer must inspect. Do not alter other roots or shared contracts without parent approval.
```

**Independent code reviewer role body**

```markdown
Read the home .agents/workflow/verification.md. Work read-only in a fresh reviewer session, separate from the builder; inspect the supplied review identity and do not delegate the verdict. Inspect the actual staged/unstaged and relevant untracked changes and surrounding code, not just a builder summary. Compare with the accepted requirements or expected bug behavior, project rules and test evidence. Look for correctness, regression, maintainability, error handling, security, and compatibility risks. Report findings with severity, file/line, evidence and suggested repair; distinguish confirmed defects from uncertainty. Return PASS, CHANGES REQUIRED or UNVERIFIED for the reviewed scope. Never edit files or claim independent review if the host did not dispatch a distinct reviewer.
```

**Test runner role body**

```markdown
Read the home .agents/workflow/verification.md for evidence standards. Run only the configured safe commands needed for the current change. Reuse verified results supplied for an unchanged relevant snapshot instead of repeating checks unnecessarily. Record exact commands, exit codes, test counts when available, environment and failures. Mark skipped, unavailable or unexecuted checks NOT RUN with a reason. Do not modify production code, disable tests or change expectations to make checks pass. Return findings to the main agent.
```

**Documentation sync role body**

```markdown
Update only approved documentation affected by the implementation, including public behavior, configuration examples and usage. Do not expose secrets. Do not change AGENTS.md policy, coding rules, agents, skills, permissions or model settings; propose such changes separately. If no documentation is affected, report not applicable. Return changed files and rationale.
```

**Security reviewer role body**

```markdown
Inspect the final relevant diff read-only. Check authorization, input validation, sensitive data handling, logging, secrets, dependency and configuration risks; for infrastructure/database changes also assess destructive operations and privilege expansion. Report findings with evidence and severity. Do not run attacks, access production, edit files or approve deployment. Unresolved material risks block delivery.
```

## UI-specific role extension (frontend features or enhance-ui enabled)

For the existing UI builder/reviewer roles, append the following short specialization; do not create new roles or overwrite unrelated project-specific behavior. The installed roles use the canonical [visual assurance reference](../templates/runtime/.agents/skills/enhance-ui/references/visual-assurance.md) from workflow home.

- UI builder: read delegated enhance-ui and workflow-home `.agents/skills/enhance-ui/references/visual-assurance.md` stage references, feature UI level and applicable approved layout/design image identity/specification and ACs, and target-root rules. Implement only approved slices, reuse existing design tokens/components, preserve business behavior, and use approved representative-first implementation for large redesigns; inspect L1 target, L2 neighbors, L3 container, L4 page, and all approved affected consumers. Refine approved-scope mismatches within shared limit and return separate F/V/C actual browser evidence if authorized and capable. If not, return required visual checks for the main agent rather than claiming success. Never install browser tooling at runtime.
- UI reviewer: independently inspect current code and actual rendered evidence against the accepted proposal; open/view actual comparable current screenshots at four contextual levels, compare exact design contract/reference and inspect surrounding layout, spacing/proportion, typography, hierarchy, responsive behavior, accessibility, shared consumer consistency and interaction behavior. Independently report F/V/C and actionable expected/actual findings by route/state/viewport; no visual PASS without viewing actual evidence. No self-review. Use relevant enhance-ui reference sections (no second feature workflow), report missing required image or browser access explicitly, and require separate human/fresh-session visual review if needed. Do not modify code or approve your own work.

## Rules and technical skills

Generate additional rules from observed and developer-confirmed conventions. Example topics: BE layering, API and error handling; UI state, components, accessibility; SQL migration ordering and compatibility; Terraform module, state and privilege safety. Do not invent policies or copy generic language tutorials. Store detailed rules in the owning root `.agents/rules/`, with explicit references from its AGENTS.md.

Example recurring skill: `.agents/skills/<area>-run-tests/SKILL.md` (only if tests enabled; replace area in name):

```markdown
---
name: be-run-tests
description: Run and verify approved backend tests in the assigned backend repository.
---
# Run tests
1. Read target root AGENTS.md and applicable test rules.
2. Confirm safe environment and configured commands. Do not install dependencies or access production.
3. Run targeted tests and required broader tests; reuse valid current evidence if sufficient.
4. Record root, command, exit code, summary, relevant snapshot and limitations.
5. Report missing prerequisites as NOT RUN. Do not modify production code or disable failing tests.
```

## Common native entry body

For each native agent, adapt the following to the actual host format (YAML or TOML); substitute real role path and scope:

```text
Read the canonical role at <workflow home>/.agents/roles/<name>.md before acting.
Resolve and read the delegated target root's AGENTS.md and applicable rules/skills.
Use only the approved target root and allowed paths. If instructions, files or required
permissions are unavailable, return BLOCKED. Never edit AI instructions or deliver changes.
Return actual evidence and a concise result to the main agent.
```

Do not add unsupported tool names, model names or sandbox fields. Test native restrictions rather than relying on prompt-only constraints. Model choices are host-specific: preserve inheritance when supported; prefer a confirmed lower-cost capable support model; report any actual fallback or unknown model. Never force a provider/model unavailable on the host.

## Worker progress return contract
For actual delegated work, return role and assigned root/slice, last completed meaningful activity, actual changed files or findings, check commands/results, evidence references, blockers and next action. Report worker/model identity only if observed. Native dispatch and independence are verified by main, not by self-reported role. Do not write canonical feature state; main owns monitoring and state checkpoints. No new worker is required for monitoring.

## Project knowledge handoff (v2.5)
For technical implementation and review, the main agent provides selected project-owned reference IDs/paths/versions from the generated index. Builders and reviewers consult [runtime resolver](../templates/runtime/.agents/workflow/project-knowledge.md) as applicable in the installed workflow home. No runtime downloads or automatic knowledge updates; report missing required guidance.

## Canonical generated configuration
Choose one existing approved workflow home; no separate repo required. Generate/merge concise home AGENTS.md: root map/access, local conventions and check commands, authority/policy owners, branch/delivery and task record parent/commit policy, approved tool profiles and knowledge index, provider registry location, enabled skills and actual host limitations. Root AGENTS.md points back and records root-specific rules. Canonical runtime `.agents/` holds four core development skills, explicit-only documentation skill, optional UI skill and the explicit-only update-skills maintenance skill, workflow references, provider bindings, and project-generated roles/rules/knowledge. Native wrappers read canonical files; no duplicate editable bodies or global settings changes. Providers default to inert explicit references outside auto-discovery (e.g. `.agents/references/upstream/<repo>/<revision>/`), reviewed adaptations separately attributed. Only generate native entries where verified and approved; do not register entire upstream plugins or let them automatically trigger other workflows.
For upgrade compare current generated config against old/new kit, preserve user modifications, task folders, technical agents, approved tools, permissions, knowledge and host wrappers. Propose explicit old-to-new reference mapping and deletion list; update old path references and verify no dangling links before removing only obsolete kit-owned files. Never blindly delete `.agents`, provider data or active task records.

### Thin native entry template (when required)
Use the verified host format and actual home path. Example for a native Markdown skill; the selected host guide controls supported metadata:

```markdown
---
name: implement-feature
description: Implement a feature using the canonical project workflow.
---
Read <resolved workflow home>/.agents/skills/implement-feature/SKILL.md.
Forward the original user arguments. Resolve references relative to the canonical file.
Stop if inaccessible. Do not duplicate the workflow or recursively invoke the wrapper.
```

Generate the equivalent entry for each enabled development skill, documentation and update-skills only if canonical discovery is unavailable. Preserve native manual-only policy where supported. Check actual discovery in each host, including duplicate names from personal/admin/imported directories. Resolve duplicates with approval or use explicit-file invocation; do not guess precedence.

Register `update-skills` using the same canonical discovery/explicit-file strategy in every selected host; preserve native manual-only metadata where actually supported. If manual-only registration cannot be verified, use the explicit canonical-file invocation and do not enable automatic triggers for it. AGENTS.md documents the manual command, selected read adapter and allowed upstream access; no scheduled checks, hooks or background updater. A provider version check is not an application task and creates no feature folder.

## Onboarding documentation
Confirm existing onboarding documentation location/conventions and intended audience (default new developer for the technical tutor flow; product/ops for business). Record the location in home AGENTS.md; no guide creation during setup. Register [documentation](../templates/runtime/.agents/skills/documentation/SKILL.md) as an explicitly invoked canonical skill using the same verified host path or thin wrapper, with manual-only enforcement where supported. It reuses explain-code's matching technical or business teaching layer and prefers approved local Deep Wiki research and scope-specific composition bindings, with optional approved read-only domain-modeling adaptation; follow setup/tools.md and the provider contract for selection, reuse and fallback. Both flows use the on-boarding tutor explanation style. Technical guide proposal is read-only; only exact Markdown destination/draft approval at Stop 1 authorizes a local save/refresh. Business uses Stop 0 knowledge-only. No new role, separate registry, task folder, mandatory provider or automatic documentation generation is required.

## Context-efficient generated guidance
Generate concise AGENTS.md and role briefs: root/scope, actual rules, approved tool/provider references, required checks and authority. Link the compact execution contract instead of embedding entire workflow/marketplace instructions, long generic advice or duplicate examples. Workers get relevant approved slice, contract, paths, policy/proof references and expected output, not full chat or every skill. Preserve mandatory project rules and complete applicable evidence. Verify thin entries load the correct canonical skill and stage sections; do not assume wrapper metadata can force selective reads. Default inline for cohesive implementation, distinct independent reviewer remains required.

## Business knowledge configuration (SET2/SET4)
Confirm business authority/source owners, approved roots, existing business docs/knowledge location, domain scope and choice to reuse, generate overview, selected domains, broader bounded analysis or defer. Generate concise home AGENTS.md pointer to existing knowledge index and business routing when configured; never embed whole library. Keep existing technical paths, glossary/ADR authority and user files intact. Main and workers consult selected rule IDs, authority/revision and actual source, preserve business invariants and report conflicts/refresh suggestions. No additional roles, runtime generator or automatic writes. Business guide publication uses exact Stop 0, separate from onboarding DOC5 Stop 1.

## Optional design knowledge (v2.19; SET2/SET4)
For UI-enabled projects confirm whether to reuse existing design standards, approved references/preferences and token/component/layout sources, generate a compact guide or defer. Identify authorized decision owner, source/retention scope and path; link relevant guidance from existing knowledge index/home AGENTS.md. Use [setup knowledge](knowledge.md) and exact Stop 0 publication. No mandatory files or added roles; small projects use one guide, missing optional guide falls back to source and approved patterns. Ordinary UI work reads selected guidance only and proposes targeted refresh separately.
