# Package validation — v2.12 image-first UI redesign

Baseline: complete v2.11 fresh setup ZIP. The release keeps all seven canonical workflows and the 33-file layout, changes enhance-ui to require reviewable design images before redesign approval by default, and adds a separate design-image tool capability and optional Google Stitch specialist candidate. Preserve mode remains the default with no automatic generation. No project-specific redesign, tool acquisition or application change performed.

## Source review
Public upstream descriptions reviewed 2026-12-12: [OpenAI frontend-app-builder](https://github.com/openai/plugins/blob/main/plugins/build-web-apps/skills/frontend-app-builder/SKILL.md), [OpenAI ImageGen](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md), [image concept reference](https://github.com/openai/plugins/blob/main/plugins/build-web-apps/skills/frontend-app-builder/references/imagegen-website-concepts.md), [Google Stitch generate-design](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-design/skills/generate-design/SKILL.md). These describe image generation or screen design workflows, not verified local availability. Exact pinned skill files, dependency closure, licenses, managed API versions, credentials, costs, permitted data and actual host compatibility require approved setup. No upstream files bundled.

## Static checks and tests
| Check | Result |
|---|---|
| Package files | 33 (unchanged) |
| Relative Markdown links outside fenced blocks | 161/161 resolved |
| Markdown code fences | 30 balanced pairs |
| JSON | 2/2 parsed |
| Canonical skill names | 7/7 match directories |
| Other six skill trees, including feature templates | 11/11 files byte-for-byte unchanged |
| Guardrail scripts | Byte-for-byte unchanged; 13/13 unit tests passed (`python -m unittest discover -s setup/guardrails -v`) |
| Provider registry | 20 capabilities, 22 candidates; no active bindings; maintenance policy unchanged |
| Files changed or replaced | 17; no increase in file count |
| New UI image evaluation cases | 10 defined, NOT RUN |
| ZIP integrity / file-by-file comparison | PASS at packaging |

## Behavioral limits
VI01–VI10 in [setup validation](../setup/validation.md) are new behavioral fixture specifications, not executed model/host trials. Prior evaluation cases retained. The Python guardrail tests exercise the existing frozen-file utility, not the image workflow. No actual mockup generated, image adapter installed or tested, paid API call performed, browser interaction verified, or cross-host invocation evaluated for this release. Actual design quality, accessibility, fidelity, permission enforcement, token/cost savings and user review behavior remain unverified. The new default image gate is instruction-based; unavailable generation blocks redesign unless the user explicitly accepts a policy-compatible alternative. Setup must validate each selected host separately. No automatic tool installation, generation or marketplace update checks at ordinary workflow entry.
