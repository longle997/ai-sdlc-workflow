# R3 — Recommendation and approval format

Present in chat by default. Start with scope, baseline, detected stack and coverage, then prioritized finding table. Each meaningful finding uses the following structure (show snippets, not just file names).

## RF-xx — Descriptive title
- Location: root/path:line range, symbol, snapshot; caller/test references.
- Observed issue: concrete evidence and impact; classify confidence, risk, effort.
- Practice: P-ID and exact source URL/section, supported version and applicability. Explain why it applies in this implementation, any exception and why not leave the existing code alone.

Before (actual inspected source; mark omitted/redacted parts):
```text
<exact snippet>
```
Proposed after (not applied; include enough context to compare):
```text
<minimal candidate snippet>
```
- Comparison: what changes structurally; readability/maintainability benefit; performance only if measured or explicitly predicted; behavior invariants and assumptions.
- Risk and verification: affected callers/contracts, existing checks and proposed characterization cases; unresolved evidence; files to change.
- Recommendation: approve candidate / investigate / defer / separate fix or feature.

## Example (illustrative, not project evidence)
Python, ordinary dict[str, int]; no mutation of mapping during loop. Ruff PLR1733 explains that values already available through items() need not be looked up again. Verify the mapping type and loop behavior before suggesting.
```python
for name, amount in totals.items():
    rows.append((name, totals[name]))
```
```python
for name, amount in totals.items():
    rows.append((name, amount))
```
Avoid redundant dictionary access and use the already bound value. Do not claim measured speedup. Verify empty mapping, multiple entries, order and values; if mapping is custom or mutated by side effects, investigate equivalence first. Source: https://docs.astral.sh/ruff/rules/unnecessary-dict-index-lookup/ (tool-maintainer rule, not mandatory Python language rule).

## Approval proposal (apply only)
Summarize selected RF IDs, exact root/path allowlist, ordered slices, baseline snapshot, unchanged observable behavior, tests before/after, risk, estimated effort, non-goals, branch policy and manual dependencies. Propose only justified changes; offer do nothing or partial selection. Stop at proposal in audit mode. In apply mode wait at Stop 1 for explicit current-scope agreement. A broad request to scan/refactor does not approve edits. If scope or behavior changes, re-propose and obtain renewed approval. Do not mix issue fixes, dependencies, API redesign or formatting sweeps into approved refactor. Exit: audit report delivered, or exact plan approved for implementation.

## Additional output for organization or styling findings
Use [code-organization](code-organization.md) and [frontend-architecture](frontend-architecture.md) as relevant. Show current and proposed file/component trees, ownership and dependency map, exact code excerpts and import/move plan, alternative of retaining existing structure, and test/verification scope. Each new component/hook/service must have a justified cohesive responsibility. For responsive changes compare actual style rules and tokens, not just technology names. Tailwind or another new dependency requires separate approval; do not classify changed layout or behavior as pure refactor. Explicitly report source-only evidence and any required future browser checks.
