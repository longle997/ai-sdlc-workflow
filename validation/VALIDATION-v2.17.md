# Package validation — v2.17 business-aware SDLC

Baseline: v2.16 commit ab57bb8eabb9217bc97ea4fb03483c5b8a73250a. Business mode extends the existing documentation skill; domain-selective B0–B3 routing, rule authority, evidence and existing task-record integration are added. Shared business guidance publication uses exact Stop 0 (existing knowledge-maintenance boundary), distinct from onboarding Stop 1. Preview/audit are read-only. Seven skills, 20 capabilities and 22 candidates remain; no active provider bindings or new mandatory dependencies.

| Check | Result |
|---|---|
| Package files | 47 (33 non-report files, 14 versioned reports) |
| Existing paths removed | None |
| Historical reports v2.4–v2.16 | All 13 retained, original Git blob identities unchanged |
| Changed current files | 24 plus this new report |
| Relative links / Markdown fences | Candidate: 131/131 relative paths resolve, 27 balanced fence pairs across 23 Markdown files; final recheck of 5 edited Markdown files: 17/17 relative paths resolve, 2 balanced fence pairs |
| State template / schema | Unchanged blob; JSON parses, schema 1 |
| Provider registry | JSON parses; compatibility hints only, 20 capabilities, 22 candidates, zero bindings |
| Plan contract and journal | Exact single marker pair; new business references inside approved region; existing journal anchors preserved |
| Guardrail comparator tests | 13/13 PASS, rerun on extracted scripts whose Git blob identities match repository (24.176 s) |
| Business awareness scenarios | BK01–BK14 specified, NOT RUN |

## Limitations

The tests above cover the optional frozen-file comparator, not agent behavior. Static validation checks link paths (not external destinations or every anchor), Markdown fence balance, actual template tag pairs (the task-record protocol's unchanged inline literal `<details>` is an example, not an unclosed HTML element) and selected contract/registry invariants. No live project business knowledge generation, host setup, marketplace invocation, model evaluation, token/cost measurement, or comparative quality benchmark has been performed. Guidance is instruction-driven, not a deterministic authority or context engine. Exact installed provider phase grants still require review. Existing business and technical knowledge paths are preserved; no project migration, source changes, external data acquisition, auto-publication or task-state migration. Missing/conflicted authority is surfaced, not silently promoted. Follow the [setup validation procedure](../setup/validation.md) for controlled behavioral trials. Historical reports describe their original packages, not current validation.

