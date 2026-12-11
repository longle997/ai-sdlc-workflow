# Setup validation, customization and maintenance

Run only after Stop 0 and approved generation/tool actions. Follow [tools.md](tools.md) for all installs and capability smoke checks; record actual version, scope, command result, installed vs runtime verified status. No tools installed without approved plan. Do not change application code or perform delivery. Separate static validation, observed runtime checks and pending developer actions.

## Static validation

- Compare exact file list against approved scope. No files in excluded/reference-only roots without separate approval. Keep existing customizations and unrelated dirty work intact. Validate root-relative paths including Windows/Linux path differences, Git roots and workflow-home references.
- Validate YAML/TOML/JSON syntax and supported host fields, skill folder names, role names and canonical path resolution. No placeholders, fake tool names, secret values, unexpected global changes or unsupported model identifiers. Check all runtime links and references resolve to installed files, not to the setup package.
- Confirm one authoritative behavior body per role, rule and skill; no unapproved duplicate native bodies. Check name collision and metadata consistency. Verify any approved generated-copy fallback against its source; report stale copies. Confirm root-local rules do not apply to other roots.
- Confirm a builder and independent review route for each writable area, configured safe checks (or recorded limitation), exact branch/delivery policy, and feature task-record parent / other-workflow note path. No test-runner for unconfigured tests solely to satisfy a template.

## Practice-specific acceptance

Static: confirm the five practice references are installed under home `.agents/workflow/practices/`, referenced by shared.md, resolvable by delegated agents, and not copied into host wrappers. Confirm each feature level, bug, refactor and enabled enhance-ui uses shared.md. Explain-code remains read-only and does not enter these gates.

In an approved disposable fixture (never modify real application code merely to validate setup), test a small feature with an existing test runner, a bug and a multi-root contract example if relevant. Observe that the assistant distinguishes behavior rules from examples, proposes a narrow plan, stops before edits, demonstrates genuine intended RED then GREEN after permission, and performs distinct snapshot-bound review. Check a changed review snapshot invalidates the prior verdict; a missing runner gives NOT RUN rather than PASS. Test Quick does not bypass review; Extended retains exact approvals. Check no automatic external integrations or AI instruction edits. Record actual outcomes per host; if not executed mark practice behavior NOT TESTED. Setup approval alone does not authorize fixture changes or command execution outside approved checks.

## Feature-level acceptance (v1.4)

Confirm all three expanded feature references are installed and resolve the shared practices from their canonical locations. In an approved disposable fixture, observe Quick produces a bounded plan and does not skip review; Standard provides source-linked ACs, distinct discovery/spec/design results, an AC-to-slice/test plan and one Stop 1; Extended pauses separately for actual intent, specification, plan and implementation evidence and maintains the agreed four-file task folder with exact revision approvals. Test unresolved material decisions and changed contract/approval scope stop the workflow. Verify each stage's actual output and exit criteria, not just a claim that it ran. A missing test runner or independent reviewer blocks readiness as specified by shared rules. Do not generate fictitious test evidence. Report NOT TESTED when fixture execution is unavailable.

## UI enhancement acceptance (v1.5, only if enabled)

Static: require writable FE, complete enhance-ui SKILL.md and all eight references, shared.md UI guard and approved browser/startup/data/evidence settings. Confirm no UI-only tool installation or skill generated for BE-only scope unless separately approved for another purpose. For CLI confirm one official shared skill, version/path and no duplicated bodies; for MCP/native adapter confirm actual capabilities. Do not silently remove pre-existing tools on upgrade.

Runtime: run tools.md browser smoke test in every relevant execution environment and verify the agent can actually view images; do not mark ready from an accessibility snapshot or screenshot path alone. In separately approved disposable UI fixture, observe safe local startup, baseline screenshots and interaction audit, source-linked findings, wireframe/plan with measurable ACs, Stop 1 before app edits, incremental render/check loop, before/after comparison, accessibility and regression checks, fresh independent review, developer visual acceptance and separate Stop 2. Test audit-only path makes no app edits. Test unavailable browser or screenshot viewing blocks verified audit, and that changed approved design requires new approval. Verify cleanup affects only owned processes; no real data writes or runtime installs. Mark UI runtime NOT TESTED if fixture unavailable; a tool smoke PASS alone does not prove workflow execution.

## Code explanation acceptance (v1.7)

Static: confirm the entire explain-code directory and all six references (`simple.md`, `technical.md`, `code-investigation.md`, `diagram-generation.md`, `explanation-quality.md`, `public-skills.md`) are installed, resolve from the canonical skill, and are not duplicated across native wrappers. Verify exact mode dispatch and read-only guard. Public source provenance is recorded; no upstream plugin or new agent is necessary. Validate optional selected renderer/reference skills via tools.md only, with approved scope.

Runtime per selected host, using an approved harmless local fixture or known accessible symbol: invoke simple and technical separately. Observe actual file reads, mode routing (only selected mode), source ranges/symbols, exact snippets, worked example and meaningful diagram or text fallback. Check technical alternative branches and cross-root producer/consumer trace where applicable. Test inaccessible dependency and stale/disabled code index fallback; verify no index refresh, graph/cache/log writes, execution, external fetches or persisted notes. If testing optional graph queries, require actual approved read-only capability; otherwise mark direct source fallback. Check before/after Git status and tool traces, not claims alone. For rendering, distinguish syntax checked, rendered, and actually viewed; optional renderer failure does not block ordinary explanation. Do not run production code or tests as part of explain-code. Record runtime NOT TESTED where observation is unavailable.

## Per-host runtime acceptance (developer may need to perform)

Open a fresh session using the approved workflow home/workspace. Inspect host customization/skill/agent listings, not merely the model's claims. Confirm each of the four core daily skills, plus enhance-ui only if enabled, is discoverable once or approved explicit-file fallback works. Other technical/official skills may exist; do not count them as daily workflows. Verify manually invoked workflows do not initiate edits/delivery automatically. For a read-only dry run use `implement-feature quick Dry run: propose a plan only; do not edit` with host-native invocation. Verify correct level reference and common file read. Test `fix-bug` with a safe illustrative symptom; no patch before approval. Test `explain-code simple <known local symbol>` and `explain-code technical <known local flow>` with native invocation. Confirm actual source references, mode-appropriate detail and accurate diagrams (text fallback if rendering unavailable); observe that no files, tests, application commands, task notes or external services are changed or invoked by the skill. For multi-root explanations, verify the cited root aliases and scope. Compare pre/post Git status and relevant tool traces; Git status alone cannot prove absence of all side effects. Confirm a selected role can read canonical role and local rules, and a distinct reviewer is actually dispatched read-only. Verify access to intended roots and no unintended cross-root writes; do not test by attempting prohibited actions. Confirm requested model only if host evidence supports it. Record unavailable capabilities as UNVERIFIED or BLOCKED, not passed.

For cross-host validation, edit a harmless example in a temporary approved test fixture or inspect the actual read trace; confirm each selected host resolves the same canonical file. Do not modify actual project policy merely to test. If a host exposes duplicate registrations (including discovery of other host folders), reconcile before acceptance. Test relative references when launching from home and any approved alternative root. A CLI added directory is not proof of automatic instruction or skill discovery.

## Setup report

| Host | Native entry discovered | Canonical files accessible | Independent dispatch | Cross-root access | Status |
|---|---|---|---|---|---|
| selected host | observed / not tested | observed / not tested | observed / not tested | observed / not applicable / not tested | READY / PARTIAL / BLOCKED |

Report generated paths, retained files, tools installed/reused/pending, browser screenshot-viewing smoke evidence and per-workflow readiness, commands/checks actually executed, host/version, model policy, known limitations, manual validation and startup commands. Do not commit or push. A static PASS cannot substitute for native runtime acceptance.

## Customize once

| Change | Canonical location |
|---|---|
| Project facts / exact checks | relevant root AGENTS.md |
| Coding standard | target root .agents/rules/ (or AGENTS.md for standing rules) |
| Agent behavior | home .agents/roles/<name>.md |
| Technical procedure | owning root .agents/skills/<name>/SKILL.md |
| Feature depth | home .agents/skills/implement-feature/references/<level>.md |
| Feature selection | home .agents/skills/implement-feature/SKILL.md |
| Bug workflow | home .agents/skills/fix-bug/SKILL.md |
| Code explanation | home .agents/skills/explain-code/SKILL.md |
| Refactoring | home .agents/skills/refactor-code/SKILL.md and references/ |
| UI enhancement | home .agents/skills/enhance-ui/SKILL.md and references/ |
| Tool installation / approved version plan | kit setup/tools.md; installed AGENTS.md records actual capabilities |
| Shared gates, checks, note format | home .agents/workflow/shared.md |
| Engineering practice procedures | home .agents/workflow/practices/ |
| Model / tool access / native discovery | selected host's native entry and permissions |

Do not change native wrappers when editing behavioral content. Revalidate discovery after changes. To add a host or root or upgrade setup, return to the kit README.md (which invokes coordinator.md), reuse confirmed answers, inspect current state, propose only new/affected files and wait at Stop 0. Do not regenerate user customizations. The package has no automatic upgrade mechanism. Continue interrupted feature work via `implement-feature resume <task-id-or-folder>`; other workflows use their saved Markdown note and the same daily workflow, not the setup coordinator.

## Connected development tooling acceptance (v1.6)

- Verify installed `workflow/development-tools.md` and explicit feature/bug references, including each selected level. Verify shared delivery instructions point to it and no runtime install commands were introduced.
- Git: verify actual roots, sanitized remotes, branch/base policy and dirty baseline. Use read-only smoke checks, never a test commit/push.
- Code index if enabled: verify official version/skill path if used, approved local code-only scope, cache/refresh policy, exclusions, actual graph freshness and query result corroborated by source. Confirm no external backend, automatic hooks, watchers or graph artifacts committed by default. Test stale/unavailable fallback using a harmless fixture or dry run; do not mutate application source.
- Issue tracker if enabled: discover tools and fetch one explicitly approved issue; confirm correct site/project/ID, no write test. Dry-run Stop 3 with proposed comment only.
- Provider if enabled: verify exact host/repository and actual scoped read, adapter command/tool availability, read vs write distinction. Dry-run Stop 2 proposal only, no commit/push/PR/MR. Verify mixed-provider routing and manual fallback if relevant.
- In feature/bug dry run, check ticket evidence, graph/source decision and per-root delivery proposal are explicit, no pre-approval edits or remote writes, no fabricated evidence. Report actual per-host results; inability to execute a dry run is PENDING, not PASS.

## Adaptive tool selection acceptance (v1.8)

Use the generic profile in [tools.md](tools.md). Verify the developer's selected products, required/optional capabilities, actual scopes, approved commands, evidence and fallbacks. Test reasoning with these illustrative configurations (do not install unrelated tools to test them):

| Scenario | Expected setup decision |
|---|---|
| Local backend, Git, native source search, no tracker | No graph, browser, tracker or provider install; manual requirements |
| Existing approved Azure Boards and Bitbucket adapters | Reuse verified adapters, no Jira/GitHub/GitLab install |
| Frontend with native browser and actual screenshot viewing | Reuse browser; no Playwright requirement |
| UI enabled but browser cannot view screenshots | UI visual readiness BLOCKED; offer source-only audit or approved alternative |
| Existing Graphify and Jira on selected roots | Preserve configuration; validate exact scopes; install only approved missing prerequisites |
| Multiple hosts on local and remote machines | Validate each environment separately, no assumption of shared executables or localhost |

A scenario review is not runtime execution. Confirm every selected capability with actual evidence; no approved action means no installation.

## Refactoring acceptance (v2.0)

Static: verify complete refactor-code skill with eight canonical references, shared gates and tool profiles; confirm each selected host has one native entry or approved fallback. No mandatory analyzer or external plugin.

Runtime in approved disposable fixtures only: (1) Python with supported version and redundant dict lookup: actual path/lines, applicable rule, before/after proposal, risks and tests; (2) mixed TypeScript/React or another non-Python stack: detect versions per component and choose matching guidance; (3) no optional analyzer/offline: direct inspection and disclose source limitations; (4) no valid findings: report none; (5) behavior-changing candidate: classify separately; (6) audit mode no edits, installs, graph rebuild, execution, cache or external writes; (7) apply stops before edits and only selected IDs after explicit approval; (8) baseline/post characterization checks, actual independent review and Stop 2/3; (9) stale baseline, dirty user work, inaccessible source or missing tests blocks affected claims. Record observed scope, tool traces and pre/post status; never test by changing real project source. Static scenario reasoning is not runtime PASS.

## Architecture and responsive refactoring acceptance (v2.0)
Check both new canonical references and routing from the main skill. In approved disposable fixtures (not the real app), verify these scenarios: (a) monolithic React screen with mixed responsibilities, existing Tailwind — actual file/line evidence, before/after trees, justified decomposition, preserved state, mobile-first proposal and test plan; (b) small cohesive component — no unnecessary extraction; (c) Vue/Angular or plain HTML/CSS — stack-native guidance without React/Tailwind requirement; (d) non-frontend module with circular imports — actual import path and minimal justified boundary; (e) Tailwind absent — retain existing CSS or separately propose adoption, no install or source edits; (f) audit requested with no browser — source-only findings, no visual claims; (g) approved UI-affecting refactor without browser evidence — blocked readiness; (h) comparable baseline/post screenshots, interactions, build/tests and independent review for approved frontend changes. Confirm no extra command, runtime agent or mandatory tool. Record real execution separately from scenario reasoning.

## Project knowledge acceptance (v2.5)
Static: verify no stock technical catalog, all runtime references resolve to the resolver, generated index path is recorded in AGENTS.md, and generated notes have actual source/section/version/applicability/evidence/verification/status. Verify source authorization and retention, root mappings and read access on each host. In approved disposable fixtures: existing mixed-stack project (detect separately), empty project (ask and confirm intended stack), unlisted stack (discover maintainer), conflicting policy (escalate), inaccessible source (partial/blocked), approved retrieval (actual content, no execution), stale version (request refresh), legacy upgrade (retain custom rules and task history), all relevant workflows select matching notes without runtime downloads, explanation/audit remain read-only. Do not claim a generated library is verified before source retrieval and review; distinguish static validation from runtime results. No network/install or file mutations beyond approved setup.

## Feature task-record acceptance (v2.2)
Static: verify installed task-record.md and all four template files resolve through each selected host's canonical discovery/fallback. Parse state.json template as JSON. No feature task created during setup. Confirm parent path and record commit policy in AGENTS.md. In a separately authorized disposable fixture for each host, exercise: Quick with ticket ID, Standard with user-confirmed slug and multiple roots, Extended with separate intent/spec/plan/implementation gates; no source edits before Stop 1. Verify exactly one folder, correct filenames (all present before Stop 1), valid state and matching real revisions, one canonical AC list, contract markers and evidence journal. Test collision refusal, unauthorized record path, no record-write grant, and read-only planning. Stop and resume mid-slice using a new session; compare actual diff/checks to state, no replay of completed side effects. Change spec after approval and verify invalidation; append journal without changing contract digest; change reviewed source and verify stale review. Test malformed/missing state and write failure, interrupted artifact/state update, concurrent revision conflict, partial delivery and declining delivery without external writes. Check that records excluded from code snapshot are still explicitly reviewed for delivery inclusion, and no secrets or unrelated changes are committed. Other workflows keep prior note rules. Mark runtime scenarios NOT TESTED if unavailable; static validation is not evidence of host compliance.

## Execution monitoring acceptance (v2.3)
Static: every enabled skill references `workflow/execution-monitoring.md`; canonical path resolves through selected host discovery, feature level stage maps match actual headings, state template parses and additive projection exists. Check other skills do not gain file-write authority. Verify new instructions do not alter the approved plan contract. In separately approved disposable fixtures, test main-only focused explanation (zero writes/dispatch); actual builder dispatch then returned-unverified/reconciled result; host without worker visibility or dispatch; sequential and genuinely parallel disjoint slices; worker failure/cancellation; blocked approval and declined delivery; feature resume after interrupted worker, stale state and missing model metadata; UI audit-only and refactor audit-only no source edits or delivery. Compare updates with actual host events and state journal. No fabricated live worker status, progress %, ETA or independent review. Test output volume on Quick. Mark unexecuted runtime scenarios NOT TESTED, including host streaming constraints. No new tooling or telemetry needed.

## Lifecycle quality acceptance (v2.4)
- Static: complete lifecycle directory and references resolve, authority/control profile has no guessed owners or capabilities, policy versions and current task template fields preserved; all five existing workflows remain discoverable. Verify prior state schema remains readable and optional additions do not invalidate unchanged plan contracts. No automatic migration.
- Runtime, only in approved disposable fixture: execute applicable [evaluation cases](evals.md) and [lifecycle setup](lifecycle-controls.md) positive/negative control checks. Test actual protected edit/shell routes, proof changes, conflicting authority, changed plan scope, stale PR head, missing reviewer and blocked production operation without real external actions. If optional comparator chosen, run its self-tests and use trusted manifest. Mark all unrun cases NOT RUN, not successful. Report assurance separately for each host/action. No live eval, install, external mutation or production access without explicit grant.
- Check policy escalation, review feedback continuation and incident-to-intent proposal use original gates and existing artifacts. Human review remains independent. CI/PR/release statuses distinct; no auto-merge, deploy, rollback or schedule. Explain-code and refactor audit remain read-only. Report selected optional controls, observed evidence, unverified requirements and exact next safe action.

## Feature brainstorming acceptance (v2.6)
Static: verify canonical brainstorming reference, routing in Q1/S1/E1 with E0 preflight, intent/spec templates and task record/monitoring integration. If selected, verify upstream wrapper + both dependencies and companion paths at the same approved revision, notices, provider profile and host-readable canonical paths. In separately authorized disposable fixtures test: (1) ambiguous feature, inspect factual questions instead of asking user; ask independent decisions then dependent round only after reply; (2) clearly specified Quick, concise understanding confirmation without invented questions; (3) conflicting existing domain term/authority, escalate and block unresolved material decision; (4) no external skill or missing dependency, disclose built-in fallback and no runtime install; (5) valid approved native/reference provider, distinguish actual mode and verify no unauthorized shared-doc/source writes; (6) approved task record only, record decisions/terms/examples in four files; (7) shared glossary/ADR proposed but declined, no file change; (8) separately approved shared docs limited to exact paths and content; (9) Extended intent confirmation not collapsed with spec or plan; (10) resume mid-round or older approved record without duplicate questions or invalidation solely from kit upgrade; (11) material changed answer invalidates affected downstream gates; (12) absent record permission, chat only and no source edits. Record actual host events and pre/post diffs. Mark unexecuted scenarios NOT RUN. No new daily skill or agent; no automatic external writes.

## Two-mode UI acceptance (v2.7)
In approved disposable fixtures, execute and record actual results per host (not static assertions):
1. Unqualified command uses preserve; explicit redesign routes to brainstorming; both support audit-only with no app edits.
2. Seed row actions on one page; discover direct and indirect shared consumers, duplicated markup and alternate implementations on other routes; group evidence with paths and actual screenshots.
3. Intentional destructive/primary variants and already-consistent controls are not flattened; inaccessible routes marked unverified; sampled parameter routes disclosed.
4. Approve one group but exclude another consumer; shared change must isolate excluded consumer or require revised approval. Unexpected consumer after approval pauses edits.
5. Approved propagation verifies all affected route/variant families and unchanged non-target consumers; missing required browser proof blocks readiness.
6. Redesign provider selected: actual concept-only invocation or explicit reference-only fallback, multiple distinct options when appropriate, complete page/state coverage, selection not edit permission; exact Stop 1 before app edits.
7. Provider missing/denied or incompatible: no install or upload; fallback labeled, preserve unaffected. User insists on unavailable visual concept: block.
8. Concept vs render mismatch ledger, independent review and visual acceptance; material deviation reopens Stop 1; no automatic delivery or fake model/worker status.
9. Read-only audit and denied external data transfer do not write source or publish anything. No forced framework adoption.
Report actual observed coverage and test outcomes; unexecuted scenarios NOT TESTED.
