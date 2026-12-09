# Visual explanations — select diagrams by question

Objective: communicate real structure or behavior, not decorative or guessed architecture. Use the evidence map as input. Prefer in-chat Mermaid when the host supports it; plain structured text/table fallback is required if rendering is unavailable. No file generation, external renderer or application execution during ordinary explain-code.

| Question | Diagram | What must be evidenced |
|---|---|---|
| How does a basic concept work? | Small flowchart | Input, meaningful action, result |
| How do calls or events interact? | Sequence diagram | Caller/callee, messages, alternatives, known order |
| What components exist and connect? | Layered component flowchart | Actual imports/wiring/dependencies; not implied call order |
| How does a business rule decide? | Decision flowchart | Conditions and actual branches |
| How does data relate? | ER diagram | Keys and cardinality supported by schemas/constraints |
| How does status change? | State diagram | Valid transitions, guards and events |
| How are types/classes related? | Class diagram | Actual composition/interface/inheritance |
| How does an algorithm transform values? | Data-flow or compact step flow | Actual operations and intermediate values |

## Build the diagram

1. Choose one question and one visual purpose. Start with the smallest useful overview; technical mode may add a separate deeper diagram. For simple mode prefer ordinary labels and explain jargon; technical mode use real symbol names and boundaries.
2. Build nodes from evidence; map each meaningful edge to a real call, data transfer, relationship, branch or declared connection. Label edges with action or condition, and avoid confusing a dependency arrow with temporal order. Include known error branches if relevant; label incomplete/unverified edges distinctly, do not present them as fact. Group repositories or external boundaries only if evidenced.
3. Use short labels, stable unique IDs, simple syntax and theme-friendly defaults; avoid unnecessary hardcoded colors, HTML labels, unsafe characters and clickable actions. Do not embed secrets, user data, network resources or full source dumps. For sequence diagrams use clear participants, meaningful messages and `alt`/`else` for real alternatives; use `autonumber` when it aids the walkthrough. For ER/state diagrams do not invent cardinalities/transitions.
4. Add a visible source legend immediately after each diagram, e.g. `Sources: be:src/...:12-20 (caller); sql:...:8-13 (constraint)`. Replace placeholders with verified references. Mark a conceptual teaching diagram as conceptual and map its simplified steps to source.
5. Check that nodes, edges, branch labels and example agree with the source; check syntax structurally (fences, declared participants/IDs, closed blocks, supported diagram type). Do not claim render validation unless actually performed through an approved capability without side effects. If the host cannot render or the reader cannot view a diagram, include a compact ordered flow or table conveying the same relationships. Avoid forcing a diagram count.

Illustrative syntax only (not project evidence):

```mermaid
flowchart LR
    Input["Input"] --> Check{"Valid?"}
    Check -->|"Yes"| Result["Return result"]
    Check -->|"No"| Error["Reject input"]
```

## Optional visual artifacts — outside read-only default

If explicitly requested and approved, hand off an agreed sanitized diagram to the host's renderer or an already configured local Mermaid CLI; agree on destination, format and any execution/write permissions first. Use [public-skills.md](public-skills.md) for optional Excalidraw provenance and safe integration. No automatic file writes, renderer installation, external diagram services or upload. If a tool is missing, return to setup/tools.md via the developer-approved setup process, not runtime installation. State whether the artifact was actually rendered and inspected; never fabricate it.
