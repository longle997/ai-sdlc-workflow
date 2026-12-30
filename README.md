# AI Agent Workflow Setup v2.25

**Lightweight resume and proportional approvals.** `state.json` is a 14-field resume checkpoint. Existing tasks can be resumed and simplified when record writes are authorized. Task documents contain the current intent, requirements and plan, using plain links. [Advance approval wins](templates/runtime/.agents/workflow/governance.md#proportional-work-and-ordered-approval-rules), small edits need no repeat decision, and only other material edits need additional approval. Initial implementation permission and separate delivery permissions remain required. Interactive is the default; opt-in autonomous execution still needs verified host authority and actual proof.

**Complete fresh-install kit · Interactive setup and authentication · Skill composition · Onboarding documentation · Image-first UI redesign · Manual provider maintenance**

Our setup kit defines how software development is coordinated. Approved marketplace skills define how specialized engineering activities are performed.

This is the complete current kit, not a patch or an update guide. No previous kit, installed marketplace skill, fixed technology stack or separate orchestration service is required. It supports new and existing projects, monorepos and multi-repository workspaces, and Codex, Cursor, Claude Code and GitHub Copilot (subject to verified host capabilities).

## 1. Start here: fresh setup

1. Extract this entire archive into a location accessible to your coding assistant. Preserve hidden directories, particularly `templates/runtime/.agents/`.
2. Open your application repository or the relevant multi-root workspace in your preferred coding assistant. For a greenfield project, open the intended project location.
3. Give the assistant access to the extracted kit and say:

   ```text
   Use this kit and setup for me.
   ```

4. The assistant reads [coordinator.md](coordinator.md), inspects the actual environment, then runs small interview rounds: project and stack, hosts/roles/models, capabilities and tool choices, provider selection and knowledge sources. For greenfield projects it asks about the intended stack rather than inventing it. It shows what is detected, recommended, confirmed and unresolved. Choose reuse, install, configure, manual alternative, disable or defer per capability.
5. Review the exact proposed roots, roles, models, rules, versions, tool and provider actions, authentication methods, commands, paths, permissions, data/cost limits and smoke tests. **Stop 0:** approve the manifest revision or selected action IDs before execution; choosing a tool does not authorize installation. Necessary discovery reads require separate bounded permission if not already authorized.
6. The assistant installs/configures only approved missing prerequisites. If a tool needs authentication, it stops dependent work, shows the supported login steps and asks you to authenticate through the secure official interface. It never asks you to paste credentials into chat. After your confirmation it rechecks actual account/resource access and host readiness. Unaffected approved work can continue if you agree.
7. It generates the canonical project configuration, validates each selected host, and shows installation, authentication, smoke evidence, blockers, fallbacks and next actions separately. A missing login, host reload or manual step remains PENDING, not READY.

### Interactive setup progress and resume

The coordinator displays progress at each meaningful transition; no separate runtime agent, polling or executable wizard. The following is illustrative, not actual installation evidence.

```text
SET1–SET5: discovery, project, tools, providers, Stop 0 — completed
SET6: installation — approved prerequisites checked
SET7: authentication — ACTION REQUIRED (selected issue tracker)
SET8: generate configuration — pending affected actions
SET9: validate — pending
SET10: handoff — pending
```

During the interview the assistant proposes one non-secret local setup-state JSON file (preferably outside the repository) and asks for separate permission to save it. It records confirmed decisions, exact action approvals/evidence and outstanding actions. If interrupted, provide the same extracted kit and say:

```text
Resume setup using this kit and <approved checkpoint path>.
```

The assistant must recheck the live environment and prior approvals, reuse verified work, reconcile partial actions and ask only about changed or unresolved choices. It must not blindly reinstall or replay remote actions. If checkpoint persistence is declined, resume using the previous sanitized proposal and fresh discovery. No checkpoint or setup archive is required for ordinary development.

Setup does not modify application source, commit, push, update issues or deploy. Do not blindly copy generated host examples or install all candidate providers. If a host lacks a capability, use a verified fallback or block the dependent operation. After setup, the native main agent coordinates daily work; the setup archive is not a runtime dependency.

## 2. What the kit provides

| Layer | Responsibility |
|---|---|
| Setup | Detect the project, choose workspace scope, generate project-specific configuration, install approved tools and skill providers |
| Custom workflows | Seven development and onboarding commands plus a manual maintenance command; define stages, inputs, outputs and approval gates |
| Specialist providers | Approved existing skills for brainstorming, planning, debugging, execution, testing, review, explanation, refactoring, design, business analysis and documentation |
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
├── validation/
│   ├── test_feature_formats.py
│   ├── test_autonomy.py
│   ├── test_checkpoint.py
│   ├── test_proportional_edits.py
│   ├── VALIDATION-v2.25.md
│   ├── VALIDATION-v2.24.md
│   ├── VALIDATION-v2.23.md
│   ├── VALIDATION-v2.22.md
│   ├── VALIDATION-v2.21.md
│   ├── VALIDATION-v2.20.md
│   ├── VALIDATION-v2.19.md
│   ├── VALIDATION-v2.18.md
│   ├── VALIDATION-v2.17.md
│   └── Historical validation reports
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
    │   ├── autonomy.py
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
        │       ├── state.py
        │       ├── task-record.md
        │       └── task-templates/
        │           ├── intent.md
        │           ├── spec.md
        │           ├── plan.md
        │           ├── plan-quick.md
        │           └── state.json
        ├── fix-bug/SKILL.md
        ├── explain-code/SKILL.md
        ├── refactor-code/SKILL.md
        ├── enhance-ui/
        │   ├── SKILL.md
        │   └── references/visual-assurance.md
        ├── documentation/
        │   ├── SKILL.md
        │   └── references/business-guidance.md
        ├── on-boarding/SKILL.md
        └── update-skills/SKILL.md
```

The package contains 34 non-report files plus 14 versioned validation reports (48 total). Upstream provider files and generated project-specific configuration are not included in this count.

### Setup files (used during configuration)

| File | Purpose |
|---|---|
| [coordinator.md](coordinator.md) | Interactive interview stages, Stop 0 action manifest, progress, checkpoint/resume, generation and validation |
| [project.md](setup/project.md) | Workspace, root access, technical roles/models, project instructions, checks and delivery configuration |
| [tools.md](setup/tools.md) | Generic tool choices and approved provider acquisition, exact pins/dependencies, per-tool authentication checkpoints and smoke tests |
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
| `/explain-code [technical\|business] <question>` | Tutor-style explanation of actual code; technical or business flow | Technical, read-only |
| `/refactor-code [audit\|apply] <scope>` | Evidence-based quality/architecture recommendations, optionally apply after approval | Audit |
| `/enhance-ui [preserve\|redesign] [audit] <page or goal>` | Cross-page consistency or new visual concepts; verify actual rendering | Preserve; optional skill at setup |
| `/on-boarding [preview\|save] <scope or topic>` | Tutor-style beginner walkthrough: everyday language, one scenario, optional local runtime notes | Preview (draft without writes) |
| `/documentation [technical] [project\|module] [preview\|save\|refresh] <scope>` | Tutor-style technical guide for a new developer: story, walkthrough, reading path | Project overview; propose local save, approval required |
| `/documentation business project` | Tutor-style reusable business overview and selected domain guidance; exact Stop 0 knowledge-write approval | Propose save |
| `/documentation business module <domain>` | Tutor-style scoped business domain guidance | Propose save |
| `/documentation business refresh <project or domain>` | Propose targeted knowledge updates | Stop 0 before write |
| `/documentation business preview [project or module <domain>]` | Preview proposed business knowledge | Read-only |
| `/documentation business audit [project or domain]` | Identify missing, stale or conflicting domain knowledge | Read-only |
| `/update-skills [check\|upgrade] [all or capability/binding]` | Manually inspect or upgrade installed marketplace providers | Check all, read-only |

## 5. Feature development

[implement-feature](templates/runtime/.agents/skills/implement-feature/SKILL.md) uses one lifecycle with three profiles. Brainstorming is the first substantive stage after minimal authorized intake; `grill-with-docs` is the preferred candidate, with its required dependencies or a built-in fallback. The main agent resolves meaningful decisions with the developer, investigates facts in source/docs, and records confirmed decisions rather than inventing them.

```mermaid
flowchart TD
    A[Request and intake] --> B[Brainstorm; Extended approves intent]
    B --> C[Define behavior and ACs; Extended approves spec]
    C --> UI{UI impact U0–U3}
    UI -->|U0| D[Save mode-specific plan and tests]
    UI -->|U1/U2| P[Scoped UX requirements or layout proposal]
    UI -->|U3| V[Image-first design and selection]
    P --> D
    V --> D
    D --> E{Stop 1: approve exact scope}
    E -->|Approved| F[Build approved slices and test]
    F --> G[Verify and independently review]
    G --> H[Report evidence and limitations]
    H --> I[Stop 2: approve delivery]
    I --> J[Stop 3: approve issue update if requested]
```

| Profile | Depth | Confirmation and review |
|---|---|---|
| Quick | Simple plan.md and state.json | One plan approval (Stop 1), independent review |
| Standard | Plan.md with requirements, acceptance criteria, implementation and checks; state.json | One plan approval (Stop 1), independent review |
| Extended | Short intent.md, spec.md, plan.md; state.json | Approve intent → approve spec → approve plan (Stop 1); existing post-build evidence confirmation and independent review |

New Quick/Standard use only plan.md and state.json; Extended uses all four records. Existing records use current documents and actual decisions; old state can be simplified with permission to write. All modes retain delivery gates. Quick is not permission to skip evidence or independent review. Delegate only where actual host capability and scope justify it; otherwise work inline and report missing independent-review capability. Before generating or editing application code, every write skill (`implement-feature` Build, `fix-bug` B3a, `refactor-code` R4, `enhance-ui` U4) applies the approved `minimal-code` provider (Ponytail or equivalent READY binding) or the local skip/reuse/smallest-change ladder; this is a pre-filter, not a replacement for execute providers. Never cut security, validation, accessibility, or required tests.

### Adaptive UI/UX workflow for features

During discovery assess six dimensions (visual scope, layout, interaction, journey, design novelty, cross-page impact) from actual source/patterns and authorized screenshots. Use maximum 0–3 score plus mandatory floors and cumulative escalation, not average. Unknown is not zero. Confirm classification with the Extended intent or Quick/Standard plan and reassess on scope changes. UI impact is independent of development mode.

| Level | Typical change | Required UX route |
|---|---|---|
| U0 | Backend-only, no visible effect | Normal workflow |
| U1 | Existing form checkbox | Reuse pattern, UI ACs, focused browser verification and independent review |
| U2 | New filters/dialog, changed layout/shared component | UX/layout proposal, one compatible design method, cross-page checks and browser refinement; images optional |
| U3 | New tab/page/dashboard, major journey/navigation/design system | Image-first design and selection before Stop 1, actual design fidelity and visual acceptance before Stop 2 |

For U1–U3 reuse [enhance-ui procedures](templates/runtime/.agents/skills/enhance-ui/SKILL.md#reusable-feature-ui-procedure), not a second workflow. Quick/Standard plan records assessment, canonical UX ACs, design and proof; Extended distributes these across intent/spec/plan. State records receipts/checks. U2/U3 use approved specialist or permitted local fallback; U3 requires separate approved working image tool and task generation grant by default. Missing capability is blocked/unverified, not a lower score. Require actual browser evidence and independent review; genuine absent new-target baseline may be NOT APPLICABLE with reason. Setup reports browser and image readiness separately; U0 requires neither solely for backend work. Quick cannot bypass major UI design. No new provider, role, agent or mandatory package dependency.

### Canonical task records

The developer confirms one task folder and its mode-specific write grant. Quick/Standard contain only plan.md and state.json. Extended example (the parent path is configurable):

```text
docs/development/APP-101/
├── intent.md    # WHY: goal, decisions, scope, constraints
├── spec.md      # WHAT: behavior, rules, acceptance criteria
├── plan.md      # HOW: current plan and useful actual results
└── state.json   # STATUS: lightweight resume checkpoint
```

See the [task-record protocol](templates/runtime/.agents/skills/implement-feature/references/task-record.md) and templates for [simple plan](templates/runtime/.agents/skills/implement-feature/references/task-templates/plan-quick.md) (saved as plan.md), [intent](templates/runtime/.agents/skills/implement-feature/references/task-templates/intent.md), [spec](templates/runtime/.agents/skills/implement-feature/references/task-templates/spec.md), [plan](templates/runtime/.agents/skills/implement-feature/references/task-templates/plan.md) and [state](templates/runtime/.agents/skills/implement-feature/references/task-templates/state.json). Main agent writes the checkpoint only when meaningful progress or the next action changes. The current documents are authoritative about their content. Follow the ordered approval rules; an edited ticket does not trigger dependent approvals. Resume uses actual work and user decisions, never authorizes actions by state alone.

### File-first feature review (v2.20)

Use the examples in [Anthropic’s AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) for Intent and Plan. Spec is our adaptation of the requirements and design stage. Each review answers a different question.

| Review | Example for a fictional day picker |
| --- | --- |
| Intent | Travelers lose their place looking for today. Mark the trip’s current day without changing their selection. Which time zone defines today? |
| Spec | Use the trip time zone. AC-01 — When the traveler views another day, today's label remains visible and the selection stays put. Hide the label outside the trip. |
| Plan | Update `src/dayPicker.tsx` and `tests/dayPicker.test.tsx`. Test the midnight boundary first, then render the label. Device time could select the wrong date. Verify AC-01 in two time zones and compare narrow and wide layouts. |

Quick and Standard keep a single plan approval. Extended creates each next file only after the preceding approval. Send the file link and decision request with any blocker only when a new decision is actually needed. Keep the document in the file.

`Plan ready: docs/development/APP-101/plan.md (r1). Approve this plan to start implementation?`

State exists only for resume. It has no approval ledger, document identity or dependency tracking beyond plain IDs/links. For an approved URL-only edit, update the relevant files directly and report the result once. Real application changes still require scoped implementation permission, applicable tests, business/UI constraints and independent review. Existing state never blocks work by itself. Estimated token savings require measurement.

## 6. Other development workflows

| Skill | Main flow |
|---|---|
| [fix-bug](templates/runtime/.agents/skills/fix-bug/SKILL.md) | Investigate actual expected/observed behavior → establish causal evidence → approve minimal repair → RED/frozen regression proof/GREEN or approved evidence exception → verify/review → delivery approval |
| [explain-code](templates/runtime/.agents/skills/explain-code/SKILL.md) | Local static source investigation → tutor-style walkthrough (Start here, story, walkthrough, try this, evidence) in technical or business flow. No edits, tests/builds, remote retrieval or subagent dispatch. |
| [on-boarding](templates/runtime/.agents/skills/on-boarding/SKILL.md) | Scope and audience → static research → optional bounded local runtime → tutor draft → evidence check → chat preview or approved local Markdown save |
| [documentation](templates/runtime/.agents/skills/documentation/SKILL.md) | Scope → discovery → tutor-style technical (DOC) or business (BG) guide with diagrams/examples → evidence check → approved local Markdown save or chat preview |
| [refactor-code](templates/runtime/.agents/skills/refactor-code/SKILL.md) | Detect stack and applicable knowledge → audit source and architecture → show before/after, trade-offs, evidence and verification → optional scoped apply with approval → GREEN–REFACTOR–GREEN for behavior-preserving changes |
| [enhance-ui](templates/runtime/.agents/skills/enhance-ui/SKILL.md) | Observe real UI → find similar elements and shared consumers across relevant pages → preserve or brainstorm redesign → group proposals and obtain approval → implement → verify all approved affected pages and actual screenshots → independent review and visual acceptance |

### Tutor-style on-boarding

Use `/on-boarding preview Checkout` for a draft-without-writes tutor walkthrough, or `/on-boarding save Checkout` to propose one Markdown path and wait for Stop 1. Codex uses `$on-boarding`. Everyday language, one consistent scenario, optional local runtime observations only with an explicit bounded grant. Providers return in-memory findings; main agent writes only after Stop 1. Missing providers use local fallback and are reported, never auto-installed. `/explain-code` and `/documentation` reuse this tutor explanation style; they do not replace on-boarding.

Use `/explain-code technical Trace login` for a developer tutor walkthrough of the code, or `/explain-code business How does checkout refund a customer?` for a domain tutor grounded in the same source. Legacy `/explain-code simple …` is treated as technical. Read-only; no writes.

### Technical and business documentation

Both documentation flows use the same tutor explanation style as [on-boarding](templates/runtime/.agents/skills/on-boarding/SKILL.md): everyday words first, one consistent synthetic scenario, walkthrough, self-check, then evidence.

Use `/documentation project` or `/documentation technical project` for a system overview, `/documentation module Payment` for a focused technical guide, `/documentation module preview Authentication` for a no-write explanation, or `/documentation module refresh Authentication` to propose updates to an existing guide. Codex uses `$documentation`. The technical guide tells the story in plain words, then walks the same scenario through a compact architecture map, real files/symbols, snippets and one error path, then a reading path with self-check questions. Microsoft Deep Wiki is the preferred documentation provider family: wiki-researcher for source research (existing explain/wiki-qa as an alternative), wiki-onboarding for project guides and wiki-page-writer for module guides. Optional approved Matt Pocock domain-modeling supplies business analysis through a read-only adaptation. The canonical explain-code technical teaching layer is reused; no duplicate research. Each guide is one scoped in-memory draft before approval, not a generated wiki site or mandatory four-guide bundle. Missing optional bindings use local fallback. The default is a save proposal to the existing onboarding location or a proposed `docs/onboarding/` path; exact Markdown-only writes require Stop 1, preview requires none.

The business flow (`/documentation business project` or `module <domain>`) teaches the domain to product/ops readers and agents: same tutor sections, everyday domain language, rules and outcomes, no architecture dump. Exact Stop 0 knowledge-only writes; preview/audit never write. No source edits, tests/builds, runtime provider installation, network retrieval, glossary/ADR changes or remote publication. Documentation is a learning aid, not a new requirements authority.

For UI work, preserve mode keeps the existing design language and does not generate images by default. Redesign is image-first: inspect the actual app, generate one or two reviewable proposed design images (and mobile variants when applicable), show them to the developer, revise/select an exact image revision and confirm its design specification, then present the separate Stop 1 implementation plan. Use a verified `design-image` tool (native ImageGen, approved image API/local generator, Google Stitch MCP or equivalent) alongside one approved `ui-concept` specialist skill. Skill installation alone is not an image tool. No generated image is a screenshot of the implementation. If no image tool/viewable result is available, redesign blocks unless the developer explicitly accepts a policy-compatible supplied image or text/wireframe exception; no silent fallback. Audit modifier in either mode prohibits application edits; any concept artifact save or external generation needs separate permission. Excluded pages must not be changed indirectly through a shared component without renewed approval. Unreachable pages and unverified screenshots must be disclosed.

Examples: `/enhance-ui redesign Dashboard` for an image-first redesign; `/enhance-ui redesign audit Dashboard` for visual proposals only; `/enhance-ui preserve Improve action buttons` for consistency fixes without image generation. Codex uses `$enhance-ui`. Before generation approve input data, external destination/creation, budget and artifacts; no actual source edits before Stop 1. Keep selected images distinct from actual before/after browser evidence. At U5 compare the accepted image/specification with rendered screenshots at corresponding viewports and review all affected consumers. A supplied concept image does not imply source edit authorization.

### Visual intelligence and design fidelity (v2.19)

Both enhance-ui modes and feature U1–U3 use the [visual assurance procedure](templates/runtime/.agents/skills/enhance-ui/references/visual-assurance.md). Discover semantically similar controls and shared consumers across authorized routes before proposing edits; record actual coverage, intentional variants and excluded consumers. Review the design objective and bind MUST MATCH / FLEXIBLE / MUST PRESERVE in the existing approved plan, using approved reference patterns or the selected redesign image/spec. Ask only consequential unresolved choices. Large redesigns validate a representative implementation before rollout; small adjustments use focused criteria and no default image generation. Existing U-level floors and approvals remain.

Capture and actually view comparable browser screenshots before/after at target, neighbors, container and page (L1–L4); inspect all approved affected consumers at relevant states/viewports. Evaluate alignment, spacing, proportion, hierarchy, typography, accessibility, responsive behavior, design language and cross-page consistency. Record concrete expected/actual mismatches and separate functional (F), contextual visual (V) and consistency (C) outcomes. Green tests cannot pass failed or missing visual proof. Refine within approved scope using the existing three-round limit, recapture/recheck and obtain independent visual review of current screenshots. Keep final developer visual acceptance where required. Report concise evidence paths and actual coverage rather than duplicate lengthy reports.

Optional project design knowledge may reuse existing standards or compact `design/` guidance under the configured knowledge root (tokens, component/layout patterns, confirmed preferences). Setup or explicit knowledge maintenance only: separate exact Stop 0 for approved guide/index writes; routine tasks never promote one-off feedback into permanent rules. No new required agent, tool, skill, state schema or mandatory task file.

## 7. Approved marketplace skills: provider-based composition

The [provider registry](templates/runtime/.agents/providers.json) ships with 21 capability IDs, 23 candidate entries and **zero active bindings**. These are candidates, not installed or automatically approved skills. The setup assistant may reuse another compatible approved provider or use a local fallback.

| Capability | Candidate skill | Source |
|---|---|---|
| brainstorm | grill-with-docs (and reviewed dependencies) | Matt Pocock |
| plan | writing-plans | Superpowers |
| debug | systematic-debugging | Superpowers |
| execute-inline | executing-plans | Superpowers |
| execute-delegated | subagent-driven-development | Superpowers |
| minimal-code | ponytail | DietrichGebert |
| test-first | test-driven-development | Superpowers |
| review | requesting-code-review | Superpowers |
| review-response | receiving-code-review | Superpowers |
| verify | verification-before-completion | Superpowers |
| worktree | using-git-worktrees | Superpowers |
| parallel | dispatching-parallel-agents | Superpowers |
| explain | wiki-qa | Microsoft Deep Wiki |
| code-research | wiki-researcher | Microsoft Deep Wiki |
| documentation-onboarding | wiki-onboarding | Microsoft Deep Wiki |
| documentation-page | wiki-page-writer | Microsoft Deep Wiki |
| business-analysis | domain-modeling (reviewed read-only adaptation) | Matt Pocock |
| refactor | refactor | GitHub Awesome Copilot |
| architecture | improve-codebase-architecture | Matt Pocock |
| ui-concept | frontend-app-builder, Stitch generate-design or frontend-design | OpenAI, Google or Anthropic |
| finish | finishing-a-development-branch | Superpowers |

Setup reviews approved origin, exact immutable revision, licenses/notices, required files and dependencies, operations, side effects, tracking ref policy and host compatibility. Acquire only selected approved missing providers and their necessary closure. No automatic full plugin installation. Prefer local explicit reference loading outside auto-discovery; native invocation or reviewed attributed adaptation is possible after compatibility verification. If no compatible provider is available, use the built-in fallback unless project policy requires the missing provider. Provider contracts prevent automatic handoffs, competing plans and unauthorized side effects at the instruction level; actual enforcement requires verified controls.

Example: during planning, `implement-feature` requests the `plan` capability. A selected approved `writing-plans` binding guides the main agent, but output goes to the canonical `plan.md` and the agent stops for Stop 1. During build, the selected execution and test-first providers guide scoped implementation. Only relevant provider instructions and project knowledge are loaded at each stage. No runtime installation or automatic upgrades.

## 8. Project-specific knowledge and generated layout

### Business-aware development (v2.17)

The same knowledge index routes technical practices and reusable business guidance. During setup choose reuse, overview, selected domains, bounded broader analysis or defer. Existing technical paths and authoritative requirements stay intact. Business generation is explicit through `/documentation business project` or `module <domain>`; use `preview`, `audit` or `refresh` as described in section 4. [Business guidance procedure](templates/runtime/.agents/skills/documentation/references/business-guidance.md) investigates authorized local requirements/source/tests, uses compatible approved existing research/domain-modeling/brainstorm/composition providers or local fallback, clarifies only material decisions and proposes a tutor-style domain guide plus stable rule IDs. No source/test/config changes. Exact Stop 0 knowledge-only grant before save (also in setup); technical DOC5 remains Stop 1. A save receipt does not confirm inferred rules. No automatic maintenance or provider acquisition.

Suggested generated structure (adapt to existing approved paths):

```text
.agents/knowledge/
  README.md                # canonical routing index
  business/
    README.md              # compact domain IDs, scope hints, dependencies, paths/status
    overview.md            # purpose, actors, product principles
    domains/<domain>.md    # rules, invariants, workflows, permissions, evidence
    glossary.md            # optional, reuse existing terms
    domain-map.md          # optional, avoid duplicate dependencies
  <existing technical references>
```

Rules use stable IDs and explicit authority/status: CONFIRMED, OBSERVED, INFERRED, PROPOSED, CONFLICTED, UNKNOWN. Static source does not establish intended behavior; material conflicts go to the responsible owner. Use actual authority/source revision, coverage and refresh triggers. The runtime [knowledge resolver](templates/runtime/.agents/workflow/project-knowledge.md) selects only relevant domains and sections, not the whole library. Missing optional guidance falls back to scoped discovery; missing required authority blocks affected decisions.

| Business impact | Routing |
|---|---|
| B0 | No business impact; skip unrelated business docs, preserve applicable invariants |
| B1 | One local domain |
| B2 | Interacting domains and relevant dependencies |
| B3 | Core rules, permissions, ownership or critical invariants; authority/owner and proof |

UNKNOWN is not B0. Business impact is independent of UI U0–U3 and technical Q/S/E; no new approval lifecycle. Feature intent references domain impact; spec maps rule IDs to ACs; plan links current guidance and defines proof, review checks preserved invariants. Bug, refactor, UI and explanation select relevant context; update-skills does not. Recommend targeted refresh when knowledge becomes stale, never silently edit shared guidance. Existing planning documents stay intact and old state can be simplified during an authorized resume. Historical release reports describe their own releases. No new mandatory provider, skill, tool or dependency.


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

Each included writable area gets an appropriate builder and independent reviewer; test-runner/docs/security roles are generated only as applicable. Models follow developer policy and verified host support. Use one canonical workflow home in an existing repo, with native host entries or thin references where needed. The exact generated paths, tools and roles depend on the project. No requirement to use Graphify, Jira, Playwright, a particular repository provider or a particular model. Browser capability is necessary for verified UI work; image generation capability is separately required by default for redesign review. Both tools are configurable, and preserve mode can be ready even if redesign image generation is blocked.

## 9. Approval, evidence and monitoring

### Context-efficient daily execution

All four code-writing skills use the [compact execution contract](templates/runtime/.agents/workflow/execution.md). Each one runs the Ponytail/`minimal-code` ladder (or the local skip/reuse/smallest-change fallback) before generating or editing code; never as a replacement for execute-inline/execute-delegated. Read required project/host instructions, the safety section and the applicable stage sections rather than all shared files. Search by symbol/path first, select only relevant provider binding and approved dependency closure, reuse unchanged evidence, and keep tool results/checkpoint deltas concise. When safe range reads are unsupported, read the required full file. No loss of required policy, test, approval, independent review or visual evidence.

| Work shape | Preferred execution |
|---|---|
| Cohesive small/medium change | Main agent inline; existing execute-inline provider when applicable |
| Independent large slices or justified context pressure | Existing execute-delegated with verified scoped workers and compact handoffs |
| Final review | Fresh independent reviewer on actual current snapshot; consolidate overlapping reviews where permitted |
| Interrupted/long task | Existing durable records and optional verified native fresh context; reconcile exact identities before edits |

**Graph-assisted investigation (v2.23).** Graphify is the preferred optional candidate for unfamiliar, complex or cross-component source investigation if no suitable source-navigation tool is already approved. Existing compatible tools remain valid; small known changes use direct source search. Query a current approved code-only graph with bounded results, then inspect actual source. Reuse graphs across tasks only with verified scope, freshness and persistence. See [source-discovery setup](setup/tools.md#optional-graphify-source-discovery) and [runtime discovery](templates/runtime/.agents/workflow/development-tools.md#b-graph-assisted-code-discovery). No mandatory Graphify installation, new skill registry, semantic indexing or automatic rebuild.

**Engineering capability boundary (v2.22).** The workflow specifies required tools and acceptance evidence for the current stage, using the existing UI-impact and verification rules. Use deterministic checks for function and actual viewed contextual images for visual quality. Avoid redundant model inputs and reuse only valid evidence. Environment provisioning, scheduling, VM/browser lifecycle and provider metering belong to the executing host or a separately authorized infrastructure controller; the workflow does not select or manage that infrastructure. See [engineering capabilities](templates/runtime/.agents/workflow/execution.md#engineering-capabilities-and-evidence). No additional runtime optimizer, model switch, telemetry or automatic session reset. Use host-native context management and usage metrics only when supported/observed. A soft budget can trigger a safe checkpoint, not skipped quality gates. See [validation procedure](setup/validation.md) for comparative trials; static instruction sizes do not prove billed token savings.



| Gate | Meaning |
|---|---|
| Stop 0 | Exact setup or provider-maintenance configuration/acquisition/validation actions |
| Stop 1 | Exact local implementation scope, tests and authorized workspace/branch operations; for documentation only, exact approved Markdown paths and draft |
| Stop 2 | Exact delivery actions such as commit, push, PR/MR |
| Stop 3 | Exact issue-tracker comment/update, when requested |

Extended features add distinct intent, spec and implementation evidence confirmations. No automatic merge, deploy or rollback. A provider's recommendation cannot expand permissions. Actual verification includes required checks, test integrity, plan-to-diff reconciliation, independent review and current snapshot evidence. Optional controls include native sandbox/permissions, hooks, CI or branch protection and the frozen-file detector. Distinguish instruction-based, detective and verified enforcement; Markdown is not a security boundary.

The shared monitoring protocol reports the actual stage, executor (main or genuinely dispatched subagent), selected provider/mode, current activity, evidence, blockers and next action. Feature progress is persisted through the task records; read-only, documentation and manual maintenance workflows report progress in chat. No invented worker activity or completion claims.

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

The [setup validation procedure](setup/validation.md) includes interactive setup, authentication and interrupted-setup acceptance, host discovery, provider compatibility, scope/approval checks, test integrity, resume, read-only workflows, UI evidence and image-first review, composition, onboarding documentation, human-first feature artifact, adaptive UI impact, context-efficiency, business-awareness, simplified feature planning, visual assurance/design fidelity and maintenance evaluation cases. See [the latest package validation report](validation/VALIDATION-v2.25.md) and the [historical validation directory](validation/) for tests performed and limitations. No upstream skill is bundled or preinstalled. Exact upstream revisions, licenses and dependencies must be checked during approved setup. Native invocation, agent compliance, end-to-end upgrades, actual code quality and token savings are not established by static package validation.

## 12. Upstream sources and design principles

Candidate maintainer repositories: [Superpowers](https://github.com/obra/superpowers), [Matt Pocock Skills](https://github.com/mattpocock/skills), [GitHub Awesome Copilot](https://github.com/github/awesome-copilot), [Microsoft Skills](https://github.com/microsoft/skills), [OpenAI Plugins](https://github.com/openai/plugins), [Anthropic Skills](https://github.com/anthropics/skills), [Ponytail](https://github.com/DietrichGebert/ponytail). Layout follows the [Agent Skills specification](https://agentskills.io/specification) progressive disclosure principle. Selected candidate main-branch pages were reviewed for the original composition release on 2026-12-11; the four documentation candidate pages were reviewed on 2026-12-12. This is not verification of immutable pins, complete closures or all licenses. Documentation source references: [wiki-researcher](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-researcher/SKILL.md), [wiki-onboarding](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-onboarding/SKILL.md), [wiki-page-writer](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-page-writer/SKILL.md), [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md). Superpowers and Matt Pocock are third-party; Awesome Copilot includes community contributions. Popularity is not organizational approval. No upstream skill instructions are copied wholesale into this kit.

Image-first candidate references: [OpenAI frontend-app-builder](https://github.com/openai/plugins/blob/main/plugins/build-web-apps/skills/frontend-app-builder/SKILL.md), [OpenAI ImageGen](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md), [Google Stitch generate-design](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-design/skills/generate-design/SKILL.md). Public main-branch descriptions reviewed 2026-12-12, not installed/pinned or runtime-tested.

Keep the custom workflow layer focused on coordination, project context, governance, monitoring and verification. Reuse approved specialist expertise, load only relevant context, and validate behavior before claiming quality improvements.

### Framework maintenance methodology
Use [OpenAI skill-creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) for concise instruction design and [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) for evaluation methodology, when exact versions/licenses/closures are approved and available to maintainers. Optional [Superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) is third-party and needs separate approval. These are maintenance references, not installed daily providers; no new registry entry or dependency. Existing executing-plans and subagent-driven-development bindings are unchanged; inspect their pinned compatibility before invoking. Preserve original validation reports in `validation/` cumulatively, append the new versioned report and link it from section 11. Older reports describe historical packages; relative links and file counts reflect their original versions.


## Changelog

### v2.25 — Simplify resume records and approval rules

- Replace task state with 14 fields for resume only. Allow authorized old-state conversion without requiring old metadata to match.
- Simplify intent, spec and both plan templates; use links and current content.
- Respect advance permission first, allow small edits within existing write scope, and ask only about other material edits. Keep implementation, visual acceptance, delivery and setup permissions separate.
- Keep source-of-truth runtime, tutor/onboarding, minimal-code, Graphify, provider maintenance, verification and independent review. Remove task-document checks from the optional autonomous validator; hosts must attest to actual authorized scope and current proof.

See the [validation report](validation/VALIDATION-v2.25.md) for executed checks and limits. For downstream copies, re-sync the canonical `.agents/` files from the accepted v2.25 commit, regenerate host-native skill entries (including `.github/skills/` and `.cursor/skills/` where used), and update the AI SDLC workflow section in `AGENTS.md` and `copilot-instructions.md` with the new version and commit. Preserve project-specific rules, approved provider bindings and task documents. Do not overwrite custom settings or mass-convert task files.
