# Shared configuration — one source of truth

Read during setup. Share behavior, not native host metadata. Project-specific instructions stay versioned with the project. There is no manual sync of full rule, skill or role bodies and no mandatory sync script.

## Installed layout (example: BE home plus FE)

```text
project-be/
  AGENTS.md                           # home map + BE standing rules
  .agents/
    rules/architecture.md             # BE detailed rule (if needed)
    roles/be.md                       # canonical role
    roles/be-code-reviewer.md
    roles/ui.md                       # shared roles for other included roots
    roles/ui-code-reviewer.md
    workflow/shared.md                # shared quality, delivery, continuation
    workflow/execution-monitoring.md  # shared visible execution progress
    workflow/development-tools.md     # runtime capability-based tool procedures
    workflow/lifecycle/               # lifecycle quality and governance references
    workflow/practices/               # five SDLC process references
    workflow/project-knowledge.md    # runtime resolver
    knowledge/                       # generated during approved setup; not bundled
    skills/implement-feature/SKILL.md
    skills/implement-feature/references/quick.md
    skills/implement-feature/references/standard.md
    skills/implement-feature/references/extended.md
    skills/implement-feature/references/task-record.md
    skills/implement-feature/references/task-templates/ # three Markdown + state.json
    skills/fix-bug/SKILL.md
    skills/explain-code/SKILL.md
    skills/explain-code/references/  # six canonical explanation references
    skills/refactor-code/SKILL.md
    skills/refactor-code/references/ # eight canonical refactoring references
    skills/enhance-ui/SKILL.md          # only if enabled and FE writable
    skills/enhance-ui/references/     # full UI practice/stage references
    skills/<approved-vendor-skill>/   # only if selected and approved
    skills/be-run-tests/SKILL.md        # only if recurring and enabled
  .github/agents/                     # only if Copilot selected
  .github/skills/                     # thin entries when required
  .cursor/agents/                     # only if Cursor selected and supported
  .claude/agents/                     # only if Claude Code selected
  .claude/skills/                     # thin entries when required
  .codex/agents/                      # only if Codex custom agents supported
  CLAUDE.md                           # optional compatibility import
  docs/development/                   # example approved task parent
    APP-101/                          # created at runtime, after confirmation
      intent.md
      spec.md
      plan.md
      state.json
project-fe/
  AGENTS.md                           # FE standing rules and path to home
  .agents/rules/architecture.md        # FE conventions, not BE conventions
  .agents/skills/ui-run-tests/SKILL.md  # local reusable procedure, if needed
  CLAUDE.md                            # only if needed
```

SQL and Terraform follow the same local guidance pattern. All roles and daily workflow skills have one canonical home; technical rules and technical skills belong to their owning root. Native entry locations may change with host capabilities. `.agents/roles`, `.agents/rules` and `.agents/workflow` are **our conventions, not automatic discovery standards**. Only generate selected hosts and areas. Do not duplicate workflow skills across repositories.

## Standing rules and detailed rules

Keep universal working constraints and important local rules directly in `AGENTS.md`. Use detailed `.agents/rules/*.md` only for substantial area-specific content; explicitly tell the worker to read the applicable files before work. Native scoped rule files are optional thin pointers, not copies of the rules. Resolve paths relative to the named target root. If multiple roots' instructions are loaded together, apply only the rules whose scope matches the current root/path. Global host/organization safety policy remains binding; conflicting project instructions require clarification, not silent precedence tricks.

### AGENTS.md template (adapt, do not replace existing guidance)

```markdown
# Project guidance

## Project setup
- Setup guide version: 2.4
- Repository/root alias: <alias>
- Technical areas and paths: <area -> path>
- Workflow home: <root alias and path>
- Included/excluded roots: <list>
- Stack and package manager: <confirmed>
- Enabled agents and models: <confirmed roster>
- Test policy: <enabled/disabled, permitted test changes>
- Required local checks: <exact commands or confirmed unavailable>
- Safe test environment: <local/sandbox, prerequisites>
- Delivery: <provider, branch policy, MR target, naming>
- Integrations: <approved service names, or none>
- Enabled daily workflows: <four core; enhance-ui only if approved writable FE>
- Tool capabilities: <capability IDs, selected adapter, host/environment/root scope, actual version/path, verified invocation, allowed operations, evidence/status, fallback; repeat per implementation or link approved Markdown appendix>
- Code discovery: <selected adapter or direct source, actual invocation, per-root index path/snapshot/coverage if applicable, exclusions, privacy/cache/refresh and log policy, fallback>
- Code explanation: <read-only graph query verified or direct-source fallback; host diagram rendering/fallback; optional renderer/version and approved artifact path; optional upstream reference provenance/path; none by default>
- Issue source: <selected tracker or manual, approved site/project, adapter, verified read and comment policy, fallback>
- Git and provider: <per-root actual remote/host/project, branch policy, selected CLI/native/MCP/API adapter, read readiness, commit/push/review policy, manual fallback; no credentials>
- UI enhancement (if enabled): <FE root, approved browser adapter and vendor skill path if applicable, exact safe startup/check commands and cwd, allowed local origins, test account/data policy, local ignored evidence path, capability status; no secrets>
- Feature task records: <one approved parent in workflow home; record commit policy; exact task folder and write grant confirmed per invocation>
- Artifact authorities, policy sources/owners, review policy, control assurance and eval/release boundaries: <confirmed compact profile or linked appendix from lifecycle-controls.md>
- Other workflow notes: <approved path and commit policy>
- Canonical roles: <workflow-home root>/.agents/roles/
- Feature brainstorming: <configured provider; approved revision and canonical wrapper/dependency/companion paths if selected; native/reference/built-in mode; host readiness; shared glossary/ADR location and owner if applicable; separate write authorization required; fallback>
- Existing and canonical rules/skills: <root-relative paths>
- Host discovery/invocation: <confirmed per host>
- Repository map (home only): <alias, relative path, area, access, write scope>

## Working rules
- Read relevant local instructions and existing code before editing.
- Limit changes to approved roots, paths and behavior. Preserve user changes.
- Use only approved dependencies, tools and services; never read or expose secrets.
- Confirm material decisions and the implementation plan before edits.
- Independently review changed code and report actual verification evidence.
- Re-check affected evidence if the code, relevant dependencies or environment changes.
- Do not commit, push, create MRs, modify issues, deploy or change infrastructure without explicit authority.
- Permanent AI instruction changes require explicit approval.

## Project map
<short factual map of entry points, important modules and local conventions>
```
For each root, add confirmed project conventions and require reading applicable detailed rules. Avoid repeating the home map in all roots; other roots link to the home and state their own access boundary. Do not modify reference-only roots just to add configuration. If local rule content cannot be found, ask or stop; never replace it with generic assumptions.

## Project-owned engineering knowledge
Generate and validate the approved reference index using [best-practices.md](best-practices.md). Record its canonical path, root/package mapping, version/coverage status and refresh policy in home AGENTS.md; do not duplicate the notes in every host or root. No generated knowledge folder is copied from the kit. Keep prior task evidence and reconcile old stock catalog/customizations only at Stop 0.

## Skills and runtime content

Copy the approved contents of the package's `templates/runtime/.agents/` tree into the approved workflow home, retaining structure: always four core daily skills, shared.md, development-tools.md, execution-monitoring.md, the complete workflow/lifecycle/ directory and all five process references plus project-knowledge.md; include the complete enhance-ui directory only when enabled for writable FE. Reconcile existing installations rather than deleting disabled skills without approval. Follow [tools.md](tools.md) for official browser skill installation, separate from kit templates. Copy the complete `.agents/workflow/practices/` tree (five SDLC process references only) along with shared.md; do not omit them or duplicate into host folders. The common implementation workflow reference is shared by feature, bug, refactor and enabled UI enhancement skills. Explain-code has its own strictly read-only procedure and does not load the implementation/delivery reference. Copy its entire directory including six references; do not duplicate references into host wrappers. Mode selection loads exactly one of simple.md/technical.md. Public-skill methods are already adapted locally; optional upstream references must follow tools.md and are not required for discovery. Feature SKILL.md loads task-record.md, brainstorming.md for initial discovery, and exactly one level reference; copy all nested task templates including state.json. No duplicated level instructions. Do not create task folders during setup. Core daily skill names are `implement-feature`, `fix-bug`, `explain-code` and `refactor-code`; optional fifth is `enhance-ui` for approved writable FE; manual invocation only, with host-specific policy where supported. Use the `run-tests` example in [agents.md](agents.md) only when tests are configured. Technical skills should be short, area-specific and created only for actual repeatable work. Use unique names (e.g. `be-run-tests`, `ui-run-tests`). A technical skill need not be globally discoverable: a worker can explicitly read the canonical file under its assigned root. Never rely on automatic discovery across Git roots.

### Discovery strategy (per host, per skill)

1. Prefer native discovery of the canonical `.agents/skills/<name>/SKILL.md` when verified; no wrapper for that host. Codex uses this location natively. For other hosts, check the selected surface and version.
2. When a different native directory is required, create a thin entry there. Its name and short description are discovery metadata only; no full workflow logic. It explicitly reads the canonical skill from workflow home, forwards the user's original arguments, resolves references from the canonical directory and stops if inaccessible. Example (native metadata varies):

```markdown
---
name: implement-feature
description: Implement an approved feature with quick, standard or extended depth.
---
Read the workflow home's `.agents/skills/implement-feature/SKILL.md` now.
Use its instructions with the original user request and selected level.
Resolve references relative to that canonical skill, not this wrapper.
Do not proceed if the file cannot be read. Require explicit invocation and the gates applicable to that skill. For explain-code, preserve read-only scope and do not enter implementation gates. For refactor-code, default audit read-only; apply requires Stop 1 and behavior-preserving evidence. For enhance-ui, require baseline visual evidence and design approval before application edits; preserve separate startup and delivery authorization.
```

3. Validate exactly one effective discovery route per host; some hosts scan other hosts' directories. If duplicate names are found, use verified native filtering/discovery controls or remove redundant entries only with developer approval. Do not assume precedence. If duplicates cannot be eliminated safely, use explicit file-based invocation from the main session and disclose limitation. Never invoke a wrapper recursively or rely on a Markdown link alone to load content.
4. If the host cannot read canonical references, stop or offer an explicit fallback. If developer requires native discovery and approves generated copies, generate them from canonical files using one reviewed deterministic regeneration operation, mark them generated/read-only by convention and verify equality (excluding metadata). Never ask developers to edit copies manually. No automatic global changes, symlinks or hooks by default. If copies are used, the approved regeneration procedure must also be documented and run after canonical edits; report drift instead of silently continuing. This is fallback only, not the default design.

Selected official browser skill, if needed: install once into a confirmed shared location per [tools.md](tools.md), preserve canonical body, explicitly load only if required by the chosen adapter. Use verified thin entries when necessary; no duplicate bodies or extra daily command.

## Agent role entry pattern

Store full role bodies once in home `.agents/roles/<name>.md`. Each host's native agent file contains its native name, short description, supported model/tool policy and an explicit instruction to read the canonical role, target root AGENTS.md and relevant rules/skills. Resolve the workflow home using the confirmed repository map, not guessed current directory. If the subagent cannot read them, return BLOCKED. Host metadata is allowed to differ; role behavior is not. Do not substitute a main agent role-play for independent review.

## Maintenance

Modify canonical rules, skills, common workflow guidance, engineering practices or roles once. Preserve the practice routing and mandatory quality gates when customizing. Re-run discovery and reference checks for selected hosts after changes, and validate discovery metadata if names/descriptions changed. Native entries own only discovery and permissions/model metadata. Do not change shared behavioral instructions as part of normal feature or bug work. Propose policy changes for developer approval. No external framework or synchronization service.

Any selected code-discovery/vendor skill follows [tools.md](tools.md) and uses one canonical approved location. Runtime development-tools.md restricts access to approved scope and privacy/cache policy regardless of vendor instructions. Tool records do not grant permissions; main agent owns delivery; workers receive least-privilege access.

## Execution monitoring
Install exactly one canonical `workflow/execution-monitoring.md` in the workflow home. All enabled daily skill entries explicitly read it, including read-only explain-code (without shared implementation gates). Do not duplicate bodies in wrappers or add always-on agent instructions. Feature templates include the additive monitoring projection in the existing state.json; retain old records and reconcile on authorized resume. Record host limitations in setup acceptance, not as guessed telemetry.

## Lifecycle controls (v2.4)
Read [lifecycle-controls.md](lifecycle-controls.md). Store authority/control profile once and link per-root rules; use existing policy/REVIEW.md if authoritative. Copy complete lifecycle references; explain-code stays read-only and does not load implementation procedure. Optional scripts or hooks are separate Stop 0 selections, never automatically copied to runtime. Preserve existing protections and avoid duplicated policy text.

## UI mode and concept capability (v2.7)
When enhance-ui enabled, record preserve as default; authorized route/role scope and design-system sources; optional concept provider profile/path/version and concept-only permissions, allowed artifact destinations, data policy, dependencies, actual smoke evidence/status and built-in fallback. Copy all eight UI references in canonical directory; no vendor body duplication or new daily command. Keep browser baseline required in both modes.
