# R1 — Resolve language and framework practices

Objective: create a task-specific rule catalog, not a universal style checklist.

## Source hierarchy and applicability
- Follow binding company/project rules and supported runtime/contract constraints. Identify contradictions; do not silently override local policy. Flag actual safety or correctness hazards separately even if local convention permits them.
- Consult official language specification/documentation, standard-library semantics, version-specific release notes, framework maintainers' guides, and approved analyzer rule docs. Use approved internal sources first when required. Public skills are useful investigation patterns, not proof that a rule applies to a language. Community contributions remain community even in a vendor-hosted collection.
- Resolve exact section/rule ID, URL or approved local file, relevant version, retrieved date/revision when available, recommendation strength (requirement / guidance / heuristic / preference), prerequisites, exceptions and applicability. Do not equate latest docs with installed versions. If offline, use verified local rules and disclose missing upstream validation. Do not send proprietary source to public search or external analyzers.
- Only load relevant references. Use public-skills.md for starting points, then verify specific rules. Do not install or invoke upstream skills during runtime; adapt concepts within this workflow. Optional tool/skill setup uses generic setup/tools.md with approval.

## Investigation dimensions (choose applicable)
- Language idioms: meaningful naming, collection iteration, resource lifetime, null/optional and error semantics, type narrowing and supported syntax; do not prefer terseness over clarity.
- Framework correctness: component/state lifecycle, transactions, dependency injection, request validation, async cancellation and resource ownership as actually used.
- Organization: for broad or structural scope apply [code-organization](code-organization.md); for frontend apply [frontend-architecture](frontend-architecture.md). Evaluate actual component/module responsibilities, dependency and state boundaries, styling systems and version-compatible framework conventions.
- Maintainability: meaningful duplicate business rules, cohesion, unnecessary indirection, unreachable code (prove no dynamic use), complexity that obscures invariants. Avoid arbitrary function-length or SOLID quotas, DRY across unrelated business rules, speculative patterns and blanket formatting.
- Performance: use observed complexity/allocations or approved measurement. Do not claim latency/memory improvement without measurement. Concurrency, ordering, evaluation count, exceptions and side effects are behavior.
- Tests and compatibility: stable interfaces, serialization, persistence, locale/timezone, rounding, permissions and API contracts. Public API changes, fixes, migrations and upgrades are separate work.

## Rule record
`P-xx | stack/version | rule/title | authority type | exact source/section | observed applicability | exceptions | status (verified/local-only/unverified)`

Output: small catalog mapping rule IDs to audit questions. Exit: each normative recommendation has a verified applicable source or is explicitly classified as local/heuristic/unverified, not described as official best practice.

## Shared quality catalog
Use the [engineering quality catalog](../../../workflow/practices/engineering-quality/README.md) to supplement these discovery dimensions. Select domains based on the inventory, verify exact rule applicability and source version, and use its task-local record format. Report what was inspected versus excluded; the catalog is not a requirement to produce a finding for every rule.
