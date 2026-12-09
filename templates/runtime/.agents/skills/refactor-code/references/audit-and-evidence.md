# R2 — Evidence-driven code audit

Use the context-and-design and delegation-and-workspace shared practices. Inspect high-value paths first: frequently used code, actual duplication, deeply coupled modules, risky resource handling and user-selected hotspots. For each candidate:

1. Locate current root/path/symbol and actual line range. Capture the minimal exact snippet (redact sensitive values and label any omission), snapshot and caller/test references. If using analyzer output, record exact version, command, rule, scope and result; verify findings manually. Never invent a tool run or rely on an index alone.
2. Map to P-ID, explain what the current code actually does and how it conflicts with the applicable guidance. Different style alone is insufficient. Explain concrete maintenance cost, unnecessary work or risk, not vague claims. Use existing test/log/metric evidence if available; distinguish static inference from runtime observation. Check conventions and alternative explanations.
3. Propose the smallest equivalent change; compare evaluation count/order, mutation/identity, return types, exceptions, resource lifetime, side effects, public contracts and edge cases. Check all relevant consumers, reflection/configuration and serialization before deleting or renaming. If equivalence cannot be established, mark needs investigation or separate behavior change, not safe refactor.
4. Assess impact (high/medium/low with rationale), confidence (confirmed source / inferred / unverified), risk (low/medium/high), effort (small/medium/large). Rank high-value low-risk verified findings first, group identical occurrences only when equivalence is individually checked. Do not invent numerical quality scores or metrics. Separate format-only cleanup; avoid changing generated code.
5. Collect rejected/false-positive/deferred candidates and why. Limit report to an agreed number of meaningful recommendations; summarize additional candidates and coverage rather than burying user in lint output. No minimum number of findings. If no justified improvements, say so.

Finding evidence record: `RF-xx | snapshot | root:path:lines / symbol | P-ID | observed issue | before | proposed after | impact/confidence/risk/effort | invariants | consumers | verification | recommendation status`.

Exit: every proposed finding has current source evidence, a specific applicable rule or explicitly reasoned local improvement, a bounded alternative and verification plan. Missing evidence is labeled; no unsupported claims.

## Organization and frontend candidates
Apply [code-organization](code-organization.md) and, where applicable, [frontend-architecture](frontend-architecture.md). For broad audits include a module/component inventory and at least assess whether architectural findings exist; do not manufacture findings. Trace concrete import/call edges and multiple responsibilities, not file length. Record source-only responsive hypotheses as inferred, not browser observations. Keep proposed framework or styling-system adoption distinct from behavior-preserving refactoring.
