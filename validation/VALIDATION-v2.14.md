# Package validation — v2.14 human-first feature documentation

Baseline: repository main commit 0981569d50a0a63e4be2a27ff97227b3914b85c2 (v2.13). This release changes the three feature Markdown templates and their composition/editorial gate. All seven skills, provider registry, setup wizard, state schema and approval semantics are retained. No upstream skill is bundled or installed.

## Checks performed

| Check | Result |
|---|---|
| Repository file count | 33, unchanged; versioned report replaced |
| Changed Markdown relative links | 80/80 resolved against proposed tree (excluding this report) |
| Changed Markdown code fences | Balanced |
| Feature plan contract markers | One exact pair; Appendix A inside, journal outside |
| Existing state journal anchors | Preserved |
| Collapsible section tags in templates | Balanced |
| Existing state template, provider registry and guardrail scripts | Not changed by this commit |
| Guardrail unit tests | 13/13 passed against the local v2.13 fresh setup baseline; no guardrail changes proposed |
| Human-first evaluation scenarios | HF01–HF10 defined, NOT RUN |

## Limits

The [task record](../templates/runtime/.agents/skills/implement-feature/references/task-record.md) defines an instruction-driven composition gate, not a deterministic document renderer or validator. The [setup validation procedure](../setup/validation.md) describes behavioral evaluations. No live feature generation, user readability test, marketplace provider invocation, host integration, resume trial or actual approval was tested. The baseline unit tests exercise the frozen-file comparator, not document composition. No claim of improved developer review time or token savings. Existing approved records are not migrated automatically; unchanged hashes and actual approval semantics remain mandatory. The repo update does not edit an application project.
