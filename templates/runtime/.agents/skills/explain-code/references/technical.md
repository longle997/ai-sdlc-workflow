# Technical mode — evidence-based implementation walkthrough

Objective: explain the real execution and design of the requested code in sufficient depth for an engineer to reason about it. Use [code-investigation.md](code-investigation.md); do not require whole-repository analysis for a small question. Read [diagram-generation.md](diagram-generation.md) for visual representation.

## T1 — Frame the implementation

Identify purpose, entry point(s), actual inputs/outputs and scope. Name the inspected repositories, relevant source snapshot or dirty state, important dependencies and what is outside scope. Explain the engineering problem before the mechanism. Describe architecture only as established by actual wiring and manifests; do not infer a named pattern from a folder layout.

## T2 — Map the flow before explaining internals

For a feature/system, show a component or sequence diagram with actual identifiers, repository boundaries and meaningful labeled interactions. Separate architecture relationships from execution order. For a function, use an algorithm/data-flow or decision diagram instead. If a second diagram adds a distinct perspective (e.g. sequence plus state transitions or ER), include it; do not inflate diagram count. Mark unknown dependencies or runtime conditions explicitly. Supply source references adjacent to every diagram.

## T3 — Walk the real execution path

Use an ordered series of steps, with actual code excerpts and references at each substantive hop. For each, explain as applicable:

| Lens | Questions to answer |
|---|---|
| Entry and contract | Who invokes it? What arguments, types, validation and preconditions apply? |
| Control flow | What condition selects this branch? What are the alternatives and exits? |
| Data and state | What is read, transformed, returned or persisted? What invariants are maintained? |
| Dependencies | What real implementation is bound? Is it a synchronous call, promise, event, queue or external boundary? |
| Errors | Where is an error created, caught, propagated, mapped or retried? What happens on partial failure? |
| Side effects | What writes, external requests, cache operations or transaction boundaries are represented in code? |

Show short exact excerpts with root/path:range + symbol. Follow helper definitions, caller sites, configuration and tests if they materially change the path. State if a condition depends on runtime input/config. Do not claim actual deployed state, ordering, transaction isolation, retry guarantees or concurrency semantics without supporting evidence.

For cross-root flows, include a contract table when useful: producer reference, consumer reference, field/endpoint/event/schema mapping, compatibility observation, unknowns. Trace external dependencies only to the accessible boundary. Separate imported interface from resolved implementation.

## T4 — Worked example and alternatives

Select realistic synthetic data. Trace concrete values/types through the actual steps, show intermediate transformations, resulting response/state or unknown dependency. Include at least one materially relevant error/edge branch for nontrivial logic; do not invent branches if none apply. Label every example as static reasoning or hypothetical input. Existing test fixtures can inform the example but do not assert their current pass status. No application/test execution.

## T5 — Engineering rationale and considerations

Explain the observed design and trade-offs, including relevant patterns, boundaries, invariants, security, performance, complexity, failure modes and concurrency. Separate an observed mechanism from a hypothesized reason for choosing it. If rationale is not documented, say 'possible rationale' and cite the behavior that supports it. No unsolicited redesign, security certification or performance benchmark. Explain existing relevant tests (what they assert, gaps visible in inspected coverage) without pretending exhaustive coverage or execution.

## T6 — Synthesize and verify

Recommended answer structure, scaled to scope:

1. Direct technical answer and purpose/scope.
2. Relevant architecture/flow diagram(s).
3. Ordered code walkthrough (with evidence immediately following claims).
4. Concrete input-to-output example, material alternative paths.
5. Design implications and relevant tests/limitations.
6. Key source map: root/path:range, symbol, responsibility. Local current-source links preferred; remote permalinks only when verified.

Use tables for contracts, branches or structured values when clearer than paragraphs. For large systems, explain the primary flow first, then bounded secondary flows. Avoid line-by-line repetition unless requested; include important details even if the source itself is verbose.

## Exit criteria

A reader can locate the entry point, trace the requested behavior through actual code, explain critical conditions and data transitions, and reproduce the reasoning on an example. Every material claim is supported or explicitly qualified. Unknown runtime behavior stays unknown. Apply [explanation-quality.md](explanation-quality.md) before responding.
