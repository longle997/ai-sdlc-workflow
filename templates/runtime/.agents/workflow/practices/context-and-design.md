# Focused context and smallest complete change

Use during scope discovery, planning, implementation and code investigation. The live source and confirmed project instructions outrank cached summaries.

## Progressive reading

1. Start with request, home and target AGENTS.md, actual Git roots/status and applicable skill.
2. Select relevant rules, entry points, symbols and tests. Trace callers, consumers, contracts and configuration only as needed to understand the effect.
3. Expand when a concrete dependency or material uncertainty requires it. Stop when enough evidence supports the decision. Do not scan every repository or send full transcripts to workers.

Existing diagrams, index files or generated code maps are navigation hints. Check their revision and relevant source freshness; reopen live files for decisions. Missing or stale map is not a blocker when source is available. Mark claims as observed, inferred or unknown; supply paths and symbols. Do not create an indexing service or update maps automatically.

## Choose a solution

Before adding code, ask: does the behavior serve an accepted requirement or necessary safeguard? Is there a proven local helper or pattern? Can a standard library, existing platform facility or installed dependency solve it safely? Prefer reuse and straightforward code, then the least new implementation necessary. Add a dependency or new abstraction only for an actual justified need; compare alternatives only for material trade-offs. Avoid speculative extensibility, incidental rewrites and comments that merely repeat code. Retain useful invariant, contract and rationale comments.

Smallest means complete and maintainable, not fewest lines. Include affected callers, shared contracts, tests, configuration and migration compatibility. Fix shared causes once when evidence warrants; do not patch every symptom separately. No removal of validation, security or data protections for brevity. If needed scope exceeds the approved plan, return for approval.

## Plan output

For each meaningful slice give outcome/AC, actual root and paths (mark unknown rather than guessing), intended responsibility or operation, dependencies, test seam and risk. Prefer complete behavior slices over unrelated layer-wide edits. Include a short reason for the selected approach; no weighted scoring or architecture document for routine tasks.
