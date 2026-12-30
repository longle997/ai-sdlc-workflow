---
name: on-boarding
description: Compose a tutor-style beginner guide in everyday language, one consistent scenario, with optional bounded local runtime observations; preview or save after Stop 1.
---
# on-boarding

For authorized small edits to an existing guide, follow [governance](../../workflow/governance.md#proportional-work-and-ordered-approval-rules); keep the direct edit proportional. Creating new guides still requires scoped write permission.

For complex source investigation an already approved, current, local read-only graph may narrow source reads using [graph-assisted discovery](../../workflow/development-tools.md#b-graph-assisted-code-discovery). No index generation/refresh, query-log/cache mutation, vendor skill invocation or new network access in this workflow; direct source inspection is the fallback and evidence authority.

Explicit `on-boarding [preview|save] <scope or topic>`; infer a focused beginner path from the request, default preview. `preview` returns the tutor draft in chat without writes. `save` proposes one Markdown destination and waits for Stop 1. Use the user's language; assume a newcomer who knows basic programming but not this project unless told otherwise. Everyday words first; one consistent synthetic scenario throughout. Main agent only. Use home and target AGENTS.md, [monitoring](../../workflow/execution-monitoring.md), [governance](../../workflow/governance.md), [providers](../../workflow/providers.md) and applicable local [project knowledge](../../workflow/project-knowledge.md). Microsoft Deep Wiki is the preferred documentation provider family, subject to approved READY bindings. No mandatory provider, tool, template or task state. No application edits. This skill does not replace [documentation](../documentation/SKILL.md) technical or business guides; it is a tutor walkthrough.

## ON1 — Scope and audience

Identify approved roots, beginner audience, desired depth, existing onboarding/docs conventions and source snapshot (HEAD and relevant dirty/untracked files; non-Git identity if available). Inspect existing README, onboarding guides and knowledge index first. Ask only material unknowns (ambiguous target, inaccessible authority, audience or destination). Choose one journey a newcomer can finish in one sitting; do not dump the whole system. Never create a project task folder for this workflow.

## ON2 — Static research (read-only)

Route by capability using the installed registry, not by live marketplace lookup. Main agent only; every provider returns bounded in-memory findings, never writes. Use the following selection once per distinct activity; reuse accumulated evidence, do not run the same investigation twice.

| Activity | Preferred approved provider | Fallback / selection |
|---|---|---|
| Business understanding | `business-analysis` — Matt Pocock domain-modeling, reviewed read-only adaptation | Local business investigation; use existing terms, flag discrepancies, never redesign the domain |
| Source investigation | `code-research` — Microsoft wiki-researcher | Existing `explain` (wiki-qa or equivalent) when suitable, otherwise direct source; choose one research provider, not both |

Report actual binding/revision/mode or fallback per activity. If a required-by-policy provider is unavailable, stop that activity and disclose the gap. Missing optional providers never authorize installing them during the workflow. Reuse the canonical [explain-code](../explain-code/SKILL.md) X1–X2 investigation and the matching flow's X3 walkthrough teaching moves as a local teaching layer, not a second independently invoked workflow or a second complete tutor document. Cite real root:relative/path:line range and symbol; short actual snippets only; redact sensitive literals. Record coverage and inspected snapshot. No app execution, build/test run, network, graph refresh/cache writes or remote actions unless ON3 is separately granted.

## ON3 — Optional bounded local runtime

Default is static-only. A local runtime pass needs an explicit grant: approved local process, fixtures, origin, duration, captured observations and that no production data, secrets, customer records or external writes are in scope. If declined, unavailable or policy-blocked, skip this stage, say so, and keep the guide labeled static. Do not auto-start the app, install runtimes, tunnel, or treat a request to "show me around" as a runtime grant.

When granted, observe only the agreed journey on synthetic/local fixtures. Record what actually appeared (screens, messages, status) separately from static claims. Runtime observations are labeled RUNTIME; they never replace source evidence. Stop at the grant boundary; no extra routes, data writes or credential use.

## ON4 — Compose the tutor document

Select `documentation-onboarding` (broader beginner path) or `documentation-page` (one module/journey) from the registry, or the local tutor structure if none is READY. Pass only reconciled research, optional runtime notes, scope, audience, output contract and existing documentation conventions. Use a reviewed adaptation where upstream mandatory file generation, audience count, formatting, length or rendering requirements conflict. Return one draft in memory; do not create a wiki site, multiple audience guides, separate reports, or install a renderer. Do not treat provider-generated text as evidence. Reconcile any new claims against source in ON5.

Use clear Markdown, short explanations before technical terms, define jargon once, progressive depth and one consistent synthetic scenario (same names/data from start to finish). Preserve existing project documentation style where suitable. Omit truly irrelevant sections with a short reason; never omit the journey, the why, the code stops, or evidence gaps.

| Section | Required learning outcome |
|---|---|
| 1. Start here | What we will learn, who this is for, what the scenario is, and what is out of scope |
| 2. The story in plain words | Actors, the problem, the steps the newcomer will follow, important rules and what success looks like |
| 3. Walkthrough | Same scenario step by step: what to look at, which file/symbol, a short real snippet, what happens and why; include one error/edge if it teaches a real rule |
| 4. Try this | Ordered reading or (when ON3 was granted) local observations; a few self-check questions with answers; common pitfalls |
| 5. Evidence and limitations | Snapshot/root coverage, static vs RUNTIME observations, unanswered questions, inferred/illustrative material and omitted areas |

Worked examples must use synthetic non-sensitive data, consistent terms, actual implemented conditions when known, and label invented values ILLUSTRATIVE. Never present a hypothetical flow as an observed execution. Compact labeled Mermaid is optional when it clarifies the one journey; include a short prose equivalent.

## ON5 — Evidence check, preview and save

Trace each important claim, step, snippet and diagram edge to inspected sources (and ON3 observations when present). Check symbols, paths, links, example conditions and terminology consistency. Verify the guide answers: What are we doing? Why does it matter? What happens next? Where is it in the code? What should I try or read? Mark partial coverage; do not claim correctness of unexecuted code or complete repository coverage. If source changed materially since inspection, re-read affected evidence and revise before approval/save.

`preview` ends here: show the draft and limitations in chat; no file changes. For `save`, show the proposed outline or draft, exact intended path, scope, source snapshot, new vs existing files and evidence/unknowns. Prefer the project's existing onboarding location; if none, propose `<workflow home>/docs/onboarding/tutor-<confirmed-slug>.md`. Paths are examples, not automatic writes. Obtain explicit Stop 1 documentation-only grant for the exact Markdown path (including an approved index edit if needed) and requested guide scope; a request to onboard, a provider recommendation or setup approval is not itself approval of proposed writes. Immediately before saving, recheck the relevant source and guide content. Apply the ordered approval rules before asking again. Ensure destinations resolve within approved writable roots, no traversal/symlink escape; inspect existing files and preserve user edits. If no safe writable path or user declines, deliver preview in chat. No source, tests, configuration, authoritative requirements, task records, provider bindings, Git operations or external publication. No Stop 2/3 side effects in this skill. After approved write, read back the exact doc, verify links and scope/diff, report actual files, evidence, gaps and whether runtime was used. If verification/write fails, report partial/blocked; do not claim saved/verified or broaden permissions.
