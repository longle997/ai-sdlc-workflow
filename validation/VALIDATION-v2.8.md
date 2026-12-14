# Validation — v2.8 skill composition

Baseline: actual v2.7 ZIP. This is a new provider-oriented configuration kit, not a runtime orchestration executable.

| Check | Actual result |
|---|---|
| Package file count | 73 → 31 (57.5% fewer custom files) |
| Markdown words (whitespace split; excludes this report in new version) | 62,284 → 26,404 |
| Runtime Markdown words | 37,115 → 14,283 (61.5% reduction) |
| Relative Markdown links | 102/102 resolve before packaging |
| JSON parse | both templates/registry pass |
| Daily skill names and monitoring/provider routing | 5/5 pass static checks |
| Markdown fence parity | pass |
| Existing four task templates and both guardrail scripts | byte-for-byte unchanged from v2.7 |
| Guardrail comparator unit tests | 13 passed, actual local execution |
| Candidate capabilities | 16; 17 candidate entries; zero active bindings |
| Host behavior, provider invocation, actual code quality, tokens | NOT TESTED |

## Migration decisions
- One feature lifecycle, three profiles, same durable task record schema and templates. Consolidated former level references, brainstorming and task routes; retain task-record.md.
- Removed separate explanation/refactor/UI reference files and consolidated user-specific contracts into each daily skill; retained cross-page audit, redesign selection, screenshots, read-only safeguards and behavior-preserving apply. Detailed specialist methodology moves to approved providers, with bounded local fallback.
- Shared execution, governance and verification combine previously scattered lifecycle/process material. Retain provider-independent tool/knowledge/monitoring references and one new provider contract. Historical release reports not shipped; previous archive remains available. Setup combines workspace/roles/shared config, tools/providers, knowledge and governance/evals. Four host guides retain host-specific instructions.
- Provider registry is a candidate list plus empty bindings, not a lockfile with approved upstream content. No provider files installed or vendored; no immutable revisions/licenses/dependency closure verified in this build. Selected setup agent must review and pin, adapt incompatible behaviors, and validate per host before READY. Candidate upstream paths may change; several main-branch pages reviewed but not every dependency/path.
- Existing EV01–EV15 and CP01–CP14 plus supplemental coverage describe future fixture trials; none of those model runs executed. Static checks cannot establish behavioral equivalence, security enforcement or actual token savings. Lower custom words/file counts do not include installed upstream skills or generated project instructions.
- No project source, external repository, user-installed tools or configuration modified. No automatic migration; reconcile and approve deletions of obsolete kit-owned paths during upgrade.
