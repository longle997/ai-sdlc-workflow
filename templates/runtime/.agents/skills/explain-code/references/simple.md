# Simple mode — teach a newcomer

Objective: make the actual code understandable to someone unfamiliar with this project and potentially new to programming. Adapt the depth to the question; default to an accessible vocabulary, not a patronizing tone. Use the evidence map from [code-investigation.md](code-investigation.md), then [diagram-generation.md](diagram-generation.md).

## S1 — Explain the mental model before the syntax

- Start with a direct answer: what it does and why the project needs it. Define unfamiliar terms when first introduced. Prefer concrete actions over abstract framework terminology.
- If useful, use one everyday analogy that maps cleanly to the code. Explicitly distinguish analogy from implementation and do not let it hide a security or business rule.
- Introduce only the necessary actors (e.g. screen, server, database) and explain their role in a short phrase. Do not assume MVC, microservices or an architecture merely because names look familiar.

## S2 — Show the flow

Draw a small diagram (often 3–7 meaningful nodes) with plain-language labels and arrows that describe actions. Show the input, main decisions and output; include a failure branch when essential to understanding. Map diagram labels to real identifiers in the explanation. Avoid irrelevant layers, large architecture graphs or decorative diagrams.

## S3 — Walk through the actual code

For each important numbered step:

- State the action in one short sentence.
- Show a short actual excerpt, usually only the relevant few lines; put its root/path, symbol and verified range directly beside it. Mark omissions with a clear omission note; never silently edit code. Redact sensitive values rather than quoting them.
- Explain the key line in ordinary words: what goes in, what changes, why this step matters and what comes out. If syntax is new (e.g. await, null check, map), explain just the necessary concept. Avoid repeating code in prose or dumping entire files.
- Link the step to the diagram and next step. Distinguish a definition from a call and a declaration from a runtime outcome.

## S4 — Use a concrete example

Choose small synthetic input with no real user data. Trace it through the same steps using the actual algorithm/conditions. Show intermediate values or a tiny table if useful. Apply actual rounding, validation and boundary rules rather than simplifying them away. Label as an illustrative input and statically reasoned result, not an executed test. If a dependency determines the result and cannot be inspected, show the conditional outcome instead of inventing a value.

## S5 — Output shape (adapt headings to scope)

1. **What it is and why it exists** — direct explanation in 1–3 sentences.
2. **How it works visually** — one useful diagram and short legend if needed.
3. **Step-by-step with actual code** — the S3 format, usually 2–6 meaningful steps; smaller for a utility.
4. **Example** — concrete input, key transformations, output or unknown.
5. **Remember** — 1–3 essential takeaways, plus key source(s) or next file to read when useful.

Add a short limitations note if part of the flow is inferred or unavailable. Do not introduce a separate architecture report, critique, glossary of unrelated terms or improvement plan unless requested. If the user asks for deeper detail, offer a focused technical follow-up without switching modes automatically.

## Exit criteria

A beginner can answer: what problem does it solve, what enters/exits, what happens in between, and where is the relevant code? The diagram, snippets and example describe the same actual behavior. Terminology is defined; no generic explanation replaces source evidence. Apply [explanation-quality.md](explanation-quality.md) before responding.
