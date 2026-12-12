# AI Agent Workflow Setup v2.9

**Complete fresh-install kit · Skill composition · Manual provider maintenance**

Our setup kit defines how software development is coordinated. Approved marketplace skills define how specialized engineering activities are performed.

This is the complete current kit, not a patch or an update guide. No previous kit, installed marketplace skill, fixed technology stack or separate orchestration service is required. It supports new and existing projects, monorepos and multi-repository workspaces, and Codex, Cursor, Claude Code and GitHub Copilot (subject to verified host capabilities).

## 1. Start here: fresh setup

1. Extract this entire archive into a location accessible to your coding assistant. Preserve hidden directories, particularly `templates/runtime/.agents/`.
2. Open your application repository or the relevant multi-root workspace in your preferred coding assistant. For a greenfield project, open the intended project location.
3. Give the assistant access to the extracted kit and say:

   ```text
   Use this kit and setup for me.
   ```

4. The assistant reads [coordinator.md](coordinator.md), inspects the project and existing capabilities, and asks only for unresolved choices. For a new project it asks about the intended stack, architecture and constraints instead of inventing them.
5. Review the proposed roots, roles, models, project rules, tools, providers, paths, permissions and validation plan. **Stop 0:** approve the exact setup changes and any required network/install actions before they occur.
6. The assistant generates the canonical project configuration, acquires only selected approved dependencies, creates any required host entries, and validates actual readiness. Review its evidence and any blocked or unavailable capabilities.

Setup does not modify application source, commit, push, update issues or deploy. Do not blindly copy generated host examples or install all candidate providers. If a host lacks a capability, use a verified fallback or block the dependent operation. After setup, the native main agent coordinates daily work; the setup archive is not a runtime dependency.

## 2. What the kit provides

| Layer | Responsibility |
|---|---|
| Setup | Detect the project, choose workspace scope, generate project-specific configuration, install approved tools and skill providers |
| Custom workflows | Five development commands plus a manual maintenance command; define stages, inputs, outputs and approval gates |
| Specialist providers | Approved existing skills for brainstorming, planning, debugging, execution, testing, review, explanation, refactoring and design |
| Project context | Stack-specific engineering guidance, repository rules, architecture, checks, role/model preferences |
| Execution | Native main agent and supported, scoped technical subagents; no custom runtime orchestrator |
| Governance | Canonical task records, policy authority, evidence, monitoring, approval gates and optional verified controls |

```mermaid
flowchart TD
    U[Developer] --> M[Native main agent]
    M --> W[Custom workflow skills]
    W --> P[Approved specialist providers]
    W --> G[Governance and monitoring]
    P --> K[Project knowledge and tools]
    K --> A[Main agent or technical subagents]
    A --> C[Application code and tests]
    C --> V[Verification and independent review]
    V --> G
```

A workflow defines **what happens next**. A provider defines **how a specialist activity is performed**. Project knowledge defines **which engineering standards apply**. A tool performs an operation; a skill supplies instructions, not necessarily a separate agent or executable. The main agent owns coordination, decisions, state, approvals and reconciliation.

## 3. Complete package structure

```text
ai_agent_workflow_setup/
├── README.md
├── coordinator.md
├── VALIDATION-v2.9.md
├── setup/
│   ├── project.md
│   ├── tools.md
│   ├── knowledge.md
│   ├── validation.md
│   └── guardrails/
│       ├── check_frozen.py
│       └── test_check_frozen.py
├── hosts/
│   ├── codex.md
│   ├── cursor.md
│   ├── claude-code.md
│   └── github-copilot.md
└── templates/runtime/.agents/
    ├── providers.json
    ├── workflow/
    │   ├── providers.md
    │   ├── execution.md
    │   ├── governance.md
    │   ├── verification.md
    │   ├── execution-monitoring.md
    │   ├── project-knowledge.md
    │   └── development-tools.md
    └── skills/
        ├── implement-feature/
        │   ├── SKILL.md
        │   └── references/
        │       ├── task-record.md
        │       └── task-templates/
        │           ├── intent.md
        │           ├── spec.md
        │           ├── plan.md
        │           └── state.json
        ├── fix-bug/SKILL.md
        ├── explain-code/SKILL.md
        ├── refactor-code/SKILL.md
        ├── enhance-ui/SKILL.md
        └── update-skills/SKILL.md
```

The 32 files include the setup guides, canonical runtime templates, task templates, guardrail scripts and validation report. Upstream provider files and generated project-specific configuration are not included in this count.

### Setup files (used during configuration)

| File | Purpose |
|---|---|
| [coordinator.md](coordinator.md) | Coordinate discovery, Stop 0, generation and validation |
| [project.md](setup/project.md) | Workspace, root access, technical roles/models, project instructions, checks and delivery configuration |
| [tools.md](setup/tools.md) | Generic tools and approved provider acquisition, exact version pins, dependencies, authentication and smoke tests |
| [knowledge.md](setup/knowledge.md) | Detect existing stack or ask about greenfield stack; generate project-specific best practices from approved sources |
| [validation.md](setup/validation.md) | Setup smoke checks, controls and agent evaluation scenarios |
| [guardrail script](setup/guardrails/check_frozen.py) and [tests](setup/guardrails/test_check_frozen.py) | Optional deterministic selected-file integrity detection; not a security boundary |
| Host guides | [Codex](hosts/codex.md), [Cursor](hosts/cursor.md), [Claude Code](hosts/claude-code.md), [GitHub Copilot](hosts/github-copilot.md); configure only selected hosts |

### Shared runtime files (loaded at relevant stages)

| File | Purpose |
|---|---|
| [providers.json](templates/runtime/.agents/providers.json) | Candidate catalog and actual approved provider bindings |
| [providers.md](templates/runtime/.agents/workflow/providers.md) | Provider resolution, invocation, compatibility, reconciliation and maintenance contract |
| [execution.md](templates/runtime/.agents/workflow/execution.md) | Scope, local changes, slices, delegation, workspace and cross-root coordination |
| [governance.md](templates/runtime/.agents/workflow/governance.md) | Approval gates, policies, artifact authority, delivery, release/maintenance boundaries |
| [verification.md](templates/runtime/.agents/workflow/verification.md) | Test evidence, proof integrity, plan-to-diff reconciliation, independent review |
| [execution-monitoring.md](templates/runtime/.agents/workflow/execution-monitoring.md) | Observed stage, executor, provider, activity, evidence and blockers |
| [project-knowledge.md](templates/runtime/.agents/workflow/project-knowledge.md) | Select applicable generated technical guidance; report missing/stale knowledge |
| [development-tools.md](templates/runtime/.agents/workflow/development-tools.md) | Approved code exploration, issue/repository tools, browser and other capabilities |

## 4. Daily commands

Use slash invocation in Copilot/Cursor/Claude where supported, `$` in Codex, or explicitly read the canonical SKILL.md if native discovery is unavailable. Host support is checked at setup, not assumed.

| Command | Purpose | Default |
|---|---|---|
| `/implement-feature [quick\|standard\|extended] <ticket or goal>` | Develop a feature through brainstorming, specification, plan, build and verification | Standard |
| `/implement-feature resume <ID or path>` | Reconcile durable records and continue existing approved work | Recorded profile |
| `/fix-bug <issue or symptom>` | Diagnose root cause, propose scoped repair, regression-test and review | Evidence-driven |
| `/explain-code [simple\|technical] <question>` | Explain actual code with diagrams, snippets and examples | Simple, read-only |
| `/refactor-code [audit\|apply] <scope>` | Evidence-based quality/architecture recommendations, optionally apply after approval | Audit |
| `/enhance-ui [preserve\|redesign] [audit] <page or goal>` | Cross-page consistency or new visual concepts; verify actual rendering | Preserve; optional skill at setup |
| `/update-skills [check\|upgrade] [all or capability/binding]` | Manually inspect or upgrade installed marketplace providers | Check all, read-only |

## 5. Feature development

[implement-feature](templates/runtime/.agents/skills/implement-feature/SKILL.md) uses one lifecycle with three profiles. Brainstorming is the first substantive stage after minimal authorized intake; `grill-with-docs` is the preferred candidate, with its required dependencies or a built-in fallback. The main agent resolves meaningful decisions with the developer, investigates facts in source/docs, and records confirmed decisions rather than inventing them.

```mermaid
flowchart TD
    A[Request and intake] --> B[Brainstorm and confirm intent]
    B --> C[Specify behavior and acceptance criteria]
    C --> D[Plan implementation and tests]
    D --> E{Stop 1: approve exact scope}
    E -->|Approved| F[Build approved slices and test]
    F --> G[Verify and independently review]
    G --> H[Report evidence and limitations]
    H --> I[Stop 2: approve delivery]
    I --> J[Stop 3: approve issue update if requested]
```

| Profile | Depth | Confirmation and review |
|---|---|---|
| Quick | Narrow scope, essential decisions and checks, compact documents | Confirm understanding, combined plan Stop 1, independent review |
| Standard | Structured requirements, contracts, implementation slices and integration checks | Confirm understanding, combined plan Stop 1, independent review |
| Extended | Detailed WHY/WHAT/HOW, alternatives, risks, compatibility and rollout readiness | Separate intent/spec approvals, Stop 1, implementation evidence confirmation, independent system review |

All profiles use the same four durable records and delivery gates. Quick is not permission to skip evidence or independent review. Delegate only where actual host capability and scope justify it; otherwise work inline and report missing independent-review capability.

### Canonical task records

The developer confirms one task folder and its write grant. Example (the parent path is configurable):

```text
docs/development/APP-101/
├── intent.md    # WHY: goal, decisions, scope, constraints
├── spec.md      # WHAT: behavior, rules, acceptance criteria
├── plan.md      # HOW: approved contract and mutable execution journal
└── state.json   # STATUS: revisions, approvals, progress and evidence
```

See the [task-record protocol](templates/runtime/.agents/skills/implement-feature/references/task-record.md) and templates for [intent](templates/runtime/.agents/skills/implement-feature/references/task-templates/intent.md), [spec](templates/runtime/.agents/skills/implement-feature/references/task-templates/spec.md), [plan](templates/runtime/.agents/skills/implement-feature/references/task-templates/plan.md) and [state](templates/runtime/.agents/skills/implement-feature/references/task-templates/state.json). Main agent is the single writer of state and journal; resume reconciles actual repository state, provider identities and approvals. Material changes invalidate affected approvals. Updating the journal alone does not invalidate the approved plan contract. Task records are evidence, not new authorization.

## 6. Other development workflows

| Skill | Main flow |
|---|---|
| [fix-bug](templates/runtime/.agents/skills/fix-bug/SKILL.md) | Investigate actual expected/observed behavior → establish causal evidence → approve minimal repair → RED/frozen regression proof/GREEN or approved evidence exception → verify/review → delivery approval |
| [explain-code](templates/runtime/.agents/skills/explain-code/SKILL.md) | Local static source investigation → source-grounded explanation, diagrams, snippets and examples; simple or technical depth. No edits, tests/builds, remote retrieval or subagent dispatch. |
| [refactor-code](templates/runtime/.agents/skills/refactor-code/SKILL.md) | Detect stack and applicable knowledge → audit source and architecture → show before/after, trade-offs, evidence and verification → optional scoped apply with approval → GREEN–REFACTOR–GREEN for behavior-preserving changes |
| [enhance-ui](templates/runtime/.agents/skills/enhance-ui/SKILL.md) | Observe real UI → find similar elements and shared consumers across relevant pages → preserve or brainstorm redesign → group proposals and obtain approval → implement → verify all approved affected pages and actual screenshots → independent review and visual acceptance |

For UI work, preserve mode keeps the existing design language; redesign mode uses approved concept providers where available. Concept selection alone is not implementation approval. Audit modifier in either mode is no-edit. Excluded pages must not be changed indirectly through a shared component without renewed approval. Unreachable pages and unverified screenshots must be disclosed.

## 7. Approved marketplace skills: provider-based composition

The [provider registry](templates/runtime/.agents/providers.json) ships with 16 capability IDs, 17 candidate entries and **zero active bindings**. These are candidates, not installed or automatically approved skills. The setup assistant may reuse another compatible approved provider or use a local fallback.

| Capability | Candidate skill | Source |
|---|---|---|
| brainstorm | grill-with-docs (and reviewed dependencies) | Matt Pocock |
| plan | writing-plans | Superpowers |
| debug | systematic-debugging | Superpowers |
| execute-inline | executing-plans | Superpowers |
| execute-delegated | subagent-driven-development | Superpowers |
| test-first | test-driven-development | Superpowers |
| review | requesting-code-review | Superpowers |
| review-response | receiving-code-review | Superpowers |
| verify | verification-before-completion | Superpowers |
| worktree | using-git-worktrees | Superpowers |
| parallel | dispatching-parallel-agents | Superpowers |
| explain | wiki-qa | Microsoft Deep Wiki |
| refactor | refactor | GitHub Awesome Copilot |
| architecture | improve-codebase-architecture | Matt Pocock |
| ui-concept | frontend-app-builder or frontend-design | OpenAI or Anthropic |
| finish | finishing-a-development-branch | Superpowers |

Setup reviews approved origin, exact immutable revision, licenses/notices, required files and dependencies, operations, side effects, tracking ref policy and host compatibility. Acquire only selected approved missing providers and their necessary closure. No automatic full plugin installation. Prefer local explicit reference loading outside auto-discovery; native invocation or reviewed attributed adaptation is possible after compatibility verification. If no compatible provider is available, use the built-in fallback unless project policy requires the missing provider. Provider contracts prevent automatic handoffs, competing plans and unauthorized side effects at the instruction level; actual enforcement requires verified controls.

Example: during planning, `implement-feature` requests the `plan` capability. A selected approved `writing-plans` binding guides the main agent, but output goes to the canonical `plan.md` and the agent stops for Stop 1. During build, the selected execution and test-first providers guide scoped implementation. Only relevant provider instructions and project knowledge are loaded at each stage. No runtime installation or automatic upgrades.

## 8. Project-specific knowledge and generated layout

The kit does not ship a technology-specific best-practice catalog. Setup detects actual manifests, lockfiles, source, frameworks, versions, architecture and test commands; for greenfield projects it asks about intended technologies. It obtains only authorized applicable knowledge from approved official documentation and local policy, records provenance and version applicability, and generates concise project guidance. Reuse that guidance locally and propose targeted refreshes when the stack or policies change.

Illustrative generated project (not a required fixed layout):

```text
project-workspace/
├── project-be/                      # example workflow home
│   ├── AGENTS.md                    # root map and configuration
│   ├── .agents/
│   │   ├── skills/                  # enabled canonical workflows
│   │   ├── workflow/                # shared protocols
│   │   ├── providers.json           # verified selected bindings
│   │   ├── roles/                   # project-specific technical roles
│   │   ├── rules/                   # project-specific rules
│   │   ├── knowledge/               # generated knowledge/index
│   │   └── references/upstream/     # example approved provider storage
│   ├── docs/development/            # confirmed task-record parent
│   └── src/
├── project-fe/                      # optional independent root
└── project-sql/                     # optional independent root
```

Each included writable area gets an appropriate builder and independent reviewer; test-runner/docs/security roles are generated only as applicable. Models follow developer policy and verified host support. Use one canonical workflow home in an existing repo, with native host entries or thin references where needed. The exact generated paths, tools and roles depend on the project. No requirement to use Graphify, Jira, Playwright, a particular repository provider or a particular model. Browser capability is necessary for verified UI work, but the provider is configurable.

## 9. Approval, evidence and monitoring

| Gate | Meaning |
|---|---|
| Stop 0 | Exact setup or provider-maintenance configuration/acquisition/validation actions |
| Stop 1 | Exact local implementation scope, tests and authorized workspace/branch operations |
| Stop 2 | Exact delivery actions such as commit, push, PR/MR |
| Stop 3 | Exact issue-tracker comment/update, when requested |

Extended features add distinct intent, spec and implementation evidence confirmations. No automatic merge, deploy or rollback. A provider's recommendation cannot expand permissions. Actual verification includes required checks, test integrity, plan-to-diff reconciliation, independent review and current snapshot evidence. Optional controls include native sandbox/permissions, hooks, CI or branch protection and the frozen-file detector. Distinguish instruction-based, detective and verified enforcement; Markdown is not a security boundary.

The shared monitoring protocol reports the actual stage, executor (main or genuinely dispatched subagent), selected provider/mode, current activity, evidence, blockers and next action. Feature progress is persisted through the task records; read-only and manual maintenance workflows report in chat. No invented worker activity or completion claims.

## 10. Manual marketplace skill maintenance

[update-skills](templates/runtime/.agents/skills/update-skills/SKILL.md) is a separate, explicitly invoked maintenance skill. It is not part of ordinary development or setup-time automatic polling.

| Command | Action |
|---|---|
| `/update-skills` or `/update-skills check all` | Compare all installed providers and report relevant upstream changes without changing local configuration |
| `/update-skills check plan` | Check a selected capability or exact binding |
| `/update-skills upgrade plan` | Propose an exact selected upgrade; acquire, validate and activate only after Stop 0 approval |
| `/update-skills upgrade all` | Propose eligible upgrades individually, never blanket authorization |

Use `$update-skills` in Codex or explicitly load the canonical maintenance skill. Check mode uses approved read access, compares installed and candidate immutable source revisions and relevant file/dependency closures, identifies local drift and compatibility concerns, and returns a recommendation. A newer repository HEAD alone does not mean a relevant skill changed. Missing evidence or tracking policy is reported as unknown or pinned-only.

Upgrade mode proposes exact pins, dependency changes, adapter changes, affected consumers, validation and recovery. Keep the current provider active while staging and validating the candidate. Activate only approved validated changes and retain the previous version for recovery. Defer bindings in active use. No application changes or delivery actions. No scheduler, startup check, daily workflow check, automatic install or background service. The manual skill operates from installed runtime files without the original archive.

## 11. Validation and readiness

The [setup validation procedure](setup/validation.md)
includes host discovery, provider compatibility,
scope/approval checks, test integrity, resume,
read-only workflows, UI evidence, composition and
maintenance evaluation cases.

See the [package validation reports](validation/)
for tests performed, results and limitations.

No upstream skill is bundled or preinstalled.
Exact upstream revisions, licenses and dependencies
must be checked during approved setup.

Native invocation, agent compliance, end-to-end
upgrades, actual code quality and token savings
are not established by static package validation.

## 12. Upstream sources and design principles

Candidate maintainer repositories: [Superpowers](https://github.com/obra/superpowers), [Matt Pocock Skills](https://github.com/mattpocock/skills), [GitHub Awesome Copilot](https://github.com/github/awesome-copilot), [Microsoft Skills](https://github.com/microsoft/skills), [OpenAI Plugins](https://github.com/openai/plugins), [Anthropic Skills](https://github.com/anthropics/skills). Layout follows the [Agent Skills specification](https://agentskills.io/specification) progressive disclosure principle. Selected candidate main-branch pages were reviewed for the original composition release on 2026-12-11; this is not a fresh verification of every upstream path, revision or license. Superpowers and Matt Pocock are third-party; Awesome Copilot includes community contributions. Popularity is not organizational approval. No upstream skill instructions are copied wholesale into this kit.

Keep the custom workflow layer focused on coordination, project context, governance, monitoring and verification. Reuse approved specialist expertise, load only relevant context, and validate behavior before claiming quality improvements.
