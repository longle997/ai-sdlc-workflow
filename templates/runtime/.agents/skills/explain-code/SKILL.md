---
name: explain-code
description: Explain real source with a tutor-style walkthrough in technical or business flow; static read-only.
---
# explain-code

For complex source investigation an already approved, current, local read-only graph may narrow source reads using [graph-assisted discovery](../../workflow/development-tools.md#b-graph-assisted-code-discovery). No index generation/refresh, query-log/cache mutation, vendor skill invocation or new network access in this workflow; direct source inspection is the fallback and evidence authority.

Explicit `explain-code [technical|business] <question or symbol>` (technical default). Accept legacy `simple` as `technical`. Infer flow from the request when the flag is omitted: architecture, call path, contracts, types or "how does this code work" → technical; actors, rules, outcomes, permissions or "why does this matter" → business. Ask only if both remain plausible. Main agent only, answer in the user's language. Read home/target AGENTS.md and [monitoring](../../workflow/execution-monitoring.md); use [providers](../../workflow/providers.md) `explain` and optional [project knowledge](../../workflow/project-knowledge.md) locally. No implementation lifecycle, application/test/build execution, graph refresh/cache writes, network retrieval, endpoint calls, agent dispatch, notes, source/config changes, commits or installs. Use local static reads only; no credentials. Optional separately requested artifact requires distinct authorization outside workflow.

Tutor style is taken from [on-boarding](../on-boarding/SKILL.md), the style source: everyday words first; short explanations before jargon (define each term once); one consistent synthetic scenario (same names/data from start to finish); progressive depth; one error/edge when it teaches a real rule; self-check questions with answers; evidence last. Do not invoke on-boarding as a second workflow. When [documentation](../documentation/SKILL.md) or on-boarding reuse this skill, apply X1–X2 and the matching flow's X3 walkthrough teaching moves as a local layer — not a second independently invoked workflow or a second complete tutor document.

## Select flow

Never mix flows in one answer. Do not dump the whole system.

| | Technical | Business |
|---|---|---|
| Audience | Engineer who knows basic programming but not this codebase | Product, ops, or engineer who needs the user-facing why; not assumed to know the code |
| Language | Everyday first, then precise terms (types, contracts, call paths, errors) | Everyday domain words; cite code only as where a rule or outcome lives |
| Depth | Architecture/sequence, contracts, branches, error paths, side effects, tradeoffs | Actors, problem, rules, states, visible outcomes, exceptions; skip internals unless they change a business result |
| Examples | Synthetic request/response, branch conditions, data shapes, error cases | Synthetic user journey, decisions, permissions, visible results; no invented commercial terms |

## Tutor output contract (X3)

Use this structure for both flows. Omit a truly irrelevant section with a short reason; never omit the journey, the why, the walkthrough, or evidence gaps. Compact labeled Mermaid is optional when it clarifies the one journey; include a short prose equivalent. Worked examples must use synthetic non-sensitive data, consistent terms, actual implemented conditions when known, and label invented values ILLUSTRATIVE. Never present a hypothetical flow as an observed execution.

| Section | Technical learning outcome | Business learning outcome |
|---|---|---|
| 1. Start here | What we will learn, who this is for, the scenario, and what is out of scope | Same; name the domain/journey, not module internals |
| 2. The story in plain words | What this code does, important rules, and what success looks like | Actors, the problem, the steps, important rules, and what success looks like |
| 3. Walkthrough | Same scenario step by step: file/symbol, a short real snippet, what happens and why; include one error/edge if it teaches a real rule | Same scenario through business steps and decisions; map each step to the visible outcome; cite path/symbol only as evidence of behavior |
| 4. Try this | Ordered files/symbols to read; a few self-check questions with answers; common pitfalls | Self-check on rules/outcomes; pitfalls; related domains only if already known from local knowledge |
| 5. Evidence and limitations | Snapshot/root coverage; CONFIRMED / INFERRED / UNVERIFIED / ILLUSTRATIVE; unanswered questions | Same; distinguish documented intent from implemented behavior |

The answer must still be checkable against: What are we doing? Why does it matter? What happens next? Where is it in the code (technical) or which rule/outcome applies (business)? What should I try or read?

- **X1 scope:** identify question, chosen flow, roots and actual inspected source and dirty state; select relevant existing business guidance via project knowledge if useful to explain why; distinguish confirmed purpose from inferred behavior, no generation; ask only material missing target. Never access excluded roots.
- **X2 investigate:** use approved local read-only Deep Wiki or equivalent provider only if entire invocation avoids writes/network; else direct search. Existing index permitted only if demonstrably read-only/local, fresh and no cache/log writes; actual source authoritative. Follow entry, calls, types, conditions, branches, data, side effects, errors and consumers; relevant test assertions are not observed execution. Distinguish CONFIRMED static evidence, INFERRED rationale, UNVERIFIED and ILLUSTRATIVE examples. Business flow still inspects source; it does not invent product goals, legal rules or customer behavior from filenames.
- **X3 compose:** purpose first, then the tutor sections for the selected flow. Technical: 3–7 node architecture/sequence diagram when it helps; explain important snippets in short steps with concrete synthetic input/output; cover contracts, branches, error paths, side effects and a relevant edge. Business: user/domain flow diagram when it helps; walk the same scenario through decisions and outcomes; include one denial/exception if it teaches a real rule; no architecture dump or snippet-by-snippet listing. For each significant claim cite real root:relative/path:line range and symbol (symbol if line unavailable); actual short code snippets, never invent. Diagram choose flow/sequence/layer/ER/state appropriate to the flow; Mermaid when supported or clear table/prose fallback. Diagram nodes/edges grounded in source, label inferred/illustrative, do not claim rendering without evidence. Explain only requested scope; no generated wiki.
- **X4 verify and answer:** validate source references, example consistency, diagram/claim accuracy and that the five tutor sections match the selected flow; identify uncertainty, test coverage vs actual runtime, and inspected paths. No delivery/readiness gate. Monitor meaningful stages and actual provider/fallback; never call provider a subagent.
