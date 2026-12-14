# Package validation — v2.10 onboarding documentation

Baseline: complete v2.9 fresh setup ZIP. Release scope: one new canonical `documentation` skill, setup/host registration, shared provider/governance/monitoring boundaries, documentation evaluation specifications, full README and relocation of the package report into `validation/`. No upstream skill included or acquired. No project repository touched.

| Check | Result |
|---|---|
| Package file count | 33 (previous 32) |
| Internal relative Markdown links | 155/155 resolved |
| Fenced Markdown blocks | 30 pairs, balanced by file |
| JSON parsing | 2/2 valid |
| Canonical skill names | 7/7 directory/name matches |
| Existing skill files | 11/11 byte-for-byte preserved |
| Unchanged files overall | 19 |
| Provider catalog | 16 capabilities, 17 candidates, zero active bindings; unchanged |
| Guardrail tests | 13/13 passed (Python unittest discovery) |
| New documentation evaluation cases | 10 specified, NOT RUN |
| Host registration references and report path | Static checks passed |
| Native behavior and real project documentation | NOT TESTED |

ZIP created from this validated tree; archive integrity and extracted content verified before delivery.

## Behavior to validate at project setup

The new workflow uses the existing local explain-code method and `explain` binding (or direct source fallback); no separate provider required. Project/module, preview/save/refresh, business intent versus implementation, diagrams/examples, source evidence, and exact documentation-only Stop 1 are specified. Preview cannot write; save/refresh permits only explicitly approved Markdown paths. Existing six skill directories, provider registry, task records/templates and guardrail utilities remain unchanged. The setup validation procedure includes DOC01–DOC10 fixtures for actual host trials. These are not executed model tests.

## Limits

Static package checks and guardrail unit tests do not establish actual provider invocation, native discovery, enforcement of Markdown permissions, beginner comprehension, business accuracy on a real project, diagram rendering, end-to-end upgrades, cross-host behavior, code quality or token savings. No native agent trials, provider installs, application builds/tests, browser checks or paid model evaluations were performed. The skill is instruction-based, not a deterministic documentation generator. Exact provider licenses, immutable pins, dependency closure and host capabilities must be validated in approved setup. Project guide paths are proposals, not installed files. Follow the setup validation procedure at `setup/validation.md` from the package root.
