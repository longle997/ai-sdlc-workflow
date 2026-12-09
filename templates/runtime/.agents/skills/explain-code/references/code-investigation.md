# Code investigation — local-first, depth proportional to the question

Objective: produce a reliable evidence map before composing the explanation. Inspired by Microsoft Deep Wiki research/Q&A and GitHub doc-and-modernize; see [public-skills.md](public-skills.md). This is static analysis only.

## I1 — Identify the question and snapshot

- Resolve the selected code, symbol, route, behavior or architecture question. State the scope (e.g. one function, one feature, FE→BE flow). Infer language and framework from accessible manifests/source, not naming conventions. If ambiguity changes the answer, ask one focused question; otherwise state a reasonable scope and proceed.
- Identify root alias and accessible relative paths from the repository map. If Git identity is relevant, use safe read-only inspection of HEAD/branch and local diff/working tree; record whether cited files are modified or untracked. Never retrieve or print credential-bearing remote URLs. Do not require a remote URL to explain local code.
- Read target guidance and relevant scoped rules. For pasted code, use the supplied snippet as evidence and flag unavailable callers or dependencies.

## I2 — Route discovery

| Scope | First approach | Expand only when |
|---|---|---|
| Known function / small component | Direct symbol and file search | A called function or condition changes understanding |
| Unfamiliar feature or multiple modules | Approved existing code index, if useful; otherwise direct searches | Actual caller, dependency or contract remains unclear |
| Cross-repository journey | Root map and targeted per-root investigation | A producer/consumer boundary must be verified |
| System architecture | Entry points, manifests, wiring, major boundaries, then selected deep paths | A further subsystem is material to the question |

### Selected read-only discovery adapter

Read the recorded code-discovery capability from AGENTS.md. If a code index is enabled, read relevant query instructions from its approved canonical skill, if applicable (not its install/build/update procedures) and verify the installed version supports a genuinely read-only local query without cache writes, query logs, remote inference or graph refresh. Follow the stricter read-only scope here even if other workflows permit writes. Use existing approved per-root index only; check index identity, coverage and freshness against current source using existing metadata. If freshness, privacy or query side effects cannot be established, skip code index and use direct source search. Never rebuild, refresh, install, launch a service or enable hooks while explaining.

Use the supported query/definition/caller/callee/path/test-locator operations selectively to locate candidates; confirm exact syntax from the approved skill or already available help. Do not dump the entire graph. Graph edges may be incomplete or inferred. Verify each material relationship against current source, including changes since index creation. Do not treat graph absence as proof a caller does not exist. Do not cross into unapproved indexes. Record whether code index actually helped, not merely that it was available.

## I3 — Trace the actual behavior

1. Find a real entry point: route registration, event binding, exported function, CLI command, scheduled handler or infrastructure declaration as appropriate.
2. Read the called implementation, relevant inputs/types, defaults and guards. Follow calls/imports until the requested outcome is explained. Inspect dependency wiring, interfaces and concrete bindings where they affect behavior. For dynamic dispatch, reflection or generated code, show the evidence available and mark unresolved targets.
3. Follow data: origin → validation → transformations → state/storage/external boundary → output. For technical mode include relevant alternative branches, error propagation and asynchronous boundaries; for simple mode prioritize the meaningful path but never hide a condition that changes the outcome.
4. Check tests and documentation for intended behavior, then reconcile with actual implementation. Treat a test assertion as evidence of intended contract, not evidence the test currently passes. Source does not prove the live environment uses the same configuration or that a call succeeds.
5. Across FE/BE/SQL/Terraform, match actual route/method, schema/field mapping, generated client versions, config or infrastructure references. Record producer and consumer evidence separately. A Terraform declaration is intended configuration, not proof of deployment. Stop at inaccessible boundaries and label them.

## I4 — Evidence map (working context, not a saved file)

For each important step retain: claim ID, root/path:lines or supplied snippet, symbol, small exact excerpt, input/output or condition, supported next hop, confidence classification, unresolved question. Cite both ends of a relationship when necessary. Check contradictory sources; prefer current code for implementation, accepted requirements for intended behavior, and mark unresolved conflicts.

Use distinct evidence labels from [explanation-quality.md](explanation-quality.md). Do not inspect secrets, raw personal records or unrelated repositories to fill gaps. No network fallback in this workflow. If information is missing, narrow the answer and identify the precise missing source.

## Exit criteria

The primary flow is traceable from actual evidence or the missing hop is explicitly bounded; requested behavior, code references, examples and diagram can be produced without speculation presented as fact. Investigate further only if it materially changes the answer. If evidence is insufficient, answer the verified portion and identify limitations rather than guessing.
