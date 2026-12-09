# Architecture and code organization — R0–R5

Objective: identify concrete structural maintenance problems, not impose a universal folder tree. Required for broad repository/feature audits and organization requests; for a narrow function-level audit record whether structural review is applicable, and load only relevant sections. For frontend work also load [frontend-architecture](frontend-architecture.md). Treat the patterns below as design heuristics; obtain matching language/framework guidance through R1 before describing anything as a standard.

## R0/R1 — Map existing architecture and standards
- Establish actual entry points, feature/module folders, routing, build/discovery conventions, public interfaces, dependency direction, test organization, existing ADRs and shared libraries. Include framework/runtime versions, local rules, and generated/vendor exclusions. Inventory at root level, deepen inspection where justified; report sampled vs fully inspected scope. Use approved existing index or static tools only under audit constraints; validate all edges against actual imports/calls/configuration. Do not start an app, install or write during audit.
- Identify local patterns that already work. For each affected stack find exact maintainer documentation for module/package boundaries, framework conventions and dependency organization, or label the proposed pattern a design heuristic. Respect language visibility rules, module resolution, dynamic imports, framework file-based routing and deployment boundaries. A feature-based layout is one possible choice, not a universal requirement.

## R2 — Structural audit
For each relevant module, trace responsibilities, dependencies, ownership, callers, state and side effects. Look for:
- Low cohesion: one file or object owns several independently changing responsibilities (presentation, validation, domain rules, IO, persistence). Show the distinct functions/blocks and real change/test seams, not just file size.
- High coupling: cross-feature private imports, circular dependencies, shared mutable state or infrastructure details leaking into domain code. Show actual dependency paths, not a hypothetical architecture. Consider impact on callers and lifecycle.
- Duplicated rules or UI patterns: show equivalent implementations and actual consumers; verify they share a reason to change before consolidating. Preserve deliberate differences. Prefer existing abstractions; promote to shared only with evidence of stable common responsibility. Do not create a global `utils` dumping ground.
- Discoverability: scattered files for one feature, unclear naming, misplaced tests or public APIs, import chains through unnecessary barrels. Verify existing build and import conventions before suggesting relocation.
- Unnecessary layering: pass-through wrappers, speculative interfaces, giant shared services, generic components with many unrelated modes. Prefer simpler boundaries. A small cohesive module can remain one file; no line-count thresholds or one-function-per-file mandates.
- Stack-appropriate separation: frontend page/component/data boundaries, backend handlers/domain/persistence when useful and supported, Python packages/modules, SQL migrations/query ownership, IaC modules and state boundaries. Never force Clean Architecture, microservices or any named folder layout onto every project. Distinguish organization problems from architecture migrations and behavior changes.

## R3 — Structural recommendation output (in addition to proposal.md)
For each meaningful organization finding, give RF-ID, root/path:lines, exact current code blocks/imports/callers, and applicable P-ID/source. Explain concrete maintenance consequence, why this boundary is appropriate, and why the status quo or a smaller alternative is not enough. Show before and proposed after trees with only affected files (mark new/move/retain/delete), responsibility map, relevant before/after snippets with imports and contracts, and dependency/state ownership changes. Provide a move map for renames and planned import/routing/test updates. Identify shared vs feature-local ownership and reason for each extracted module. Show projected structure, not invented files represented as observed. Include effort/risk, invariants, test seam and incremental sequence. Avoid recommending an entire repo reorganization based on a small sample.

Example template:
```text
Before (observed paths only)
  feature/page.ext — rendering + data access + domain calculation
After (proposed)
  feature/page.ext — route composition [retain]
  feature/components/... — cohesive UI region [new]
  feature/domain/... — pure calculation, if justified [new]
```
This is an illustration, not an obligatory tree. Show actual names in a real report. For substantial moves list alternative: keep layout and extract only the proven responsibility. Separate dependency/framework/styling migration proposals, including costs and alternatives, from pure structural refactors. R3 audit remains read-only; approve exact files and moves at Stop 1 in apply mode.

## R4/R5 — Execution and verification
Move one coherent responsibility at a time, preserving behavior and public import contracts or agreed compatible re-exports where needed. Check all importers, dynamic resolution, build/route registration, test mocks, DI/configuration, packaging and side effects; avoid shadow modules and cyclic dependencies. Preserve API/schema and runtime semantics. Compare baseline/post tests; build/type/lint when configured. Independent reviewer checks actual before/after module map, imports, dependency direction and behavior evidence. A successful build alone does not prove behavior. Report actual tree changes, residual coupling, deferred migrations and coverage limitations. No mass moves, new frameworks or style-system conversions without separately approved scope.
