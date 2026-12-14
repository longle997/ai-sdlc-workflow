# Package validation — v2.11 documentation provider composition

Baseline: complete v2.10 fresh setup ZIP. Scope: add optional Microsoft Deep Wiki research/onboarding/page composition and Matt Pocock domain-analysis candidates, route documentation through approved bindings, retain beginner guide and exact Markdown-only approval, update setup and all four host guides. No new custom files or mandatory dependencies; no upstream code or skills bundled. No project files changed.

## Upstream review
Reviewed public main-branch skill pages on 2026-12-12: [wiki-researcher](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-researcher/SKILL.md), [wiki-onboarding](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-onboarding/SKILL.md), [wiki-page-writer](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-page-writer/SKILL.md), [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md). These are candidate reviews, not immutable pin or complete dependency/license reviews. Onboarding prescribes multiple audience files; page writer imposes formatting and rendering requirements; domain-modeling changes shared domain documents. The kit requires reviewed compatible adaptations or local fallbacks instead of executing those requirements outside the local workflow. No adaptations of the actual upstream files have been generated or installed; those depend on the approved pinned revision during setup.

## Static checks and tests
| Check | Result |
|---|---|
| Package files | 33 (unchanged count) |
| Relative Markdown links | 157/157 resolved |
| Fenced blocks | 30 balanced pairs |
| JSON | 2/2 parsed |
| Canonical skills | 7/7 names match directories |
| Existing six non-documentation skill trees | 11/11 files byte-for-byte unchanged |
| Unchanged files overall | 19 |
| Provider registry | 20 capabilities, 21 candidates, zero active bindings; prior candidate entries preserved |
| Guardrail tests | 13/13 passed |
| New provider evaluation cases | 8 specified, NOT RUN |
| ZIP integrity and extracted byte comparison | PASS (checked at packaging) |

## Behavioral limits
DOC01–DOC10 retained (DOC04 updated for provider routing), DP01–DP08 added as fixture specifications. No host/model trials run. Actual local provider acquisition, adapter review, native discovery, behavior, permissions enforcement, diagram rendering, business correctness, beginner comprehension and token savings remain unverified. The registry is declarative, with zero active bindings; project setup must approve exact sources, revision, closure, licenses and per-host compatibility before use. Manual update-skills covers approved installed bindings, not uninstalled candidates. See [setup validation procedure](../setup/validation.md) for operational checks.
