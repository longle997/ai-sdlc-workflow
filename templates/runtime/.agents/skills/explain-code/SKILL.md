---
name: explain-code
description: Explain actual project code with grounded snippets, diagrams and examples in beginner-friendly simple or deeper technical mode, without changing anything.
---
# Explain code

## Invocation and scope

Run only on explicit user invocation. Syntax: `explain-code [simple|technical] <question, file, symbol, selected code or flow>`. Default to `simple` if no mode is supplied. If a clear mode is invalid, ask the user to choose; if no target is supplied, use the selected code or clear conversational target, otherwise ask one focused question. Preserve arguments through host wrappers. This is a read-only learning skill, not an implementation workflow; do not load `../../workflow/shared.md` or use implementation/delivery gates. No additional agent is required.

Read the workflow home's `AGENTS.md`, repository map and applicable target-root guidance. Respect approved roots and access policy; a reference-only root may be inspected when authorized but never edited. Do not search excluded roots or expand access. Prefer the main agent; optional read-only investigation delegation only when justified by scope and available under host policy. Do not invoke builders or test runners.

## Ground the explanation (both modes)

1. Locate the requested symbol or entry point in actual accessible source. Read just enough neighboring code and callers/callees to establish the behavior. Trace real imports, types, configuration, tests and contracts when relevant. Use static read/search operations only; no executing application code, tests, builds, migrations, Terraform, package installs, network calls, writes, commits, task notes or other side effects. Never access or expose credentials, sensitive values or unrelated data. A separate user request for execution or edits is outside this skill.
2. Follow actual control/data flow and resolve important dependencies. For a cross-repository flow, identify each root and verify producer/consumer contracts on both sides where accessible. Do not assume that matching names prove integration. Distinguish confirmed behavior, inference and missing context. If a root, runtime configuration, generated source or dependency is inaccessible, say what cannot be established; do not fabricate behavior.
3. Explain in the user's language unless requested otherwise. Use the project's actual identifiers and keep snippets short. Quote only relevant real code, preserving its syntax. Label every source snippet with root alias + repository-relative path and verified line range (or symbol if line numbers unavailable; state that limitation). Keep excerpts separate from hypothetical examples and mark omissions explicitly. No invented paths, snippets or line numbers. If supplied pasted code has no path, cite the provided snippet instead.
4. Include at least one useful diagram showing actual relationships, order or data movement. Prefer Mermaid `flowchart` for structure and `sequenceDiagram` for interactions. Use short readable labels, quote node labels when needed, keep nodes aligned with the explanation, and do not imply unverified execution, dependencies or timing. If the host supports another diagram format better, use it; when rendering is unavailable, provide a short text flow or table that conveys the same information, not a claim that a diagram rendered. Use real source references in adjacent prose. Add a second diagram only when it clarifies a distinct issue.

## Simple mode — teach a newcomer

Goal: the reader should understand what the code does and why it exists without needing to know the framework or design pattern in advance.

Present in this order, adjusting headings to fit the question:

1. **Big picture:** explain the purpose in one or two plain-language sentences. Define unavoidable terms at first use; use a familiar analogy only when it helps and distinguish it from actual behavior.
2. **Visual flow:** show the main inputs, important components and output in a small diagram (typically 3–7 nodes). Avoid unnecessary implementation internals.
3. **How it works:** walk through the flow in plain language, one meaningful step at a time. After each important step, include a short actual code excerpt with its source reference. Explain the excerpt in ordinary words; do not just repeat the syntax. Show only the lines needed for the concept.
4. **Example:** give one small concrete input/action and explain the expected result. State whether it is illustrative/static reasoning or actually observed evidence already present in the source; do not run it under this skill.
5. **Takeaway:** summarize the essential concept and optionally identify the next source file worth reading.

Avoid unnecessary jargon, long dumps, speculative internals and excessive edge cases. Use more detail only when necessary to avoid misleading the beginner.

## Technical mode — trace the implementation

Goal: help an engineer understand how the actual code works, including interactions, implementation details and relevant trade-offs.

1. **Purpose and scope:** name the entry point, inputs, outputs, dependencies and repositories in scope. Separate confirmed behavior from unknown runtime conditions.
2. **Architecture or sequence diagram:** map the actual component/call flow with identifiers and meaningful boundaries. Include relevant cross-repository or external-service boundaries only if evidenced. An external call appearing in source does not establish its runtime success.
3. **Step-by-step walkthrough:** follow real execution order or explicitly state alternative paths. For each significant step, provide a precise referenced snippet, explain conditions, state/data transformations, validation, side effects represented in the code, return values and error propagation where relevant. Identify asynchronous or concurrent behavior only when supported. Cross-reference definitions and call sites rather than copying whole files.
4. **Worked example:** trace a concrete representative input through the steps to the output, including an error/edge-case path if useful. Show intermediate values or types when they clarify the logic. Clearly label static reasoning or hypothetical values; do not claim execution.
5. **Engineering considerations:** discuss relevant invariants, contracts, assumptions, failure modes, security/performance implications or design trade-offs supported by the code. Distinguish potential risks from observed defects; do not silently convert explanation into a review or fix.
6. **Source map and limitations:** summarize the key referenced files and what could not be verified from accessible static source. State that the walkthrough did not execute code or tests.

Use enough detail for the requested scope, not a line-by-line dump of unrelated code. For large features, explain the primary flow first and identify deeper branches separately.

## Quality check before answering

- The chosen mode and target are clear; no unrelated roots were read.
- Each significant claim is grounded in source or labeled inference/example; source references resolve.
- The diagram agrees with the walkthrough, snippets and actual code, including conditional paths where relevant.
- Simple mode is understandable to a newbie; technical mode contains an ordered trace and worked example.
- No edits, execution, delivery, external calls or other side effects occurred. If the environment cannot provide source access or diagram rendering, disclose the limitation and use a supported fallback.

Return the explanation in chat. Do not generate persistent files unless the user separately requests a deliverable and authorizes its creation.
