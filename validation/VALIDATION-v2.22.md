# AI SDLC Workflow v2.22 · Engineering capability boundary

Replacement for the v2.21 change, using v2.20 engineering behavior as the base. The workflow defines proof and required tool capabilities without selecting or managing execution infrastructure. Existing capability/evidence gates, provider bindings, feature records and approval rules remain. The v2.21 report is retained for history.

| Offline check | Result |
| --- | --- |
| `python3 -B -m unittest discover -s validation` | 9 tests (5 review-format and 4 static engineering-boundary checks). |
| `python3 -B -m unittest discover -s setup/guardrails` | 13 frozen-proof comparator tests. |
| Change review | v2.20 documentation/explanation entry points restored; workflow modes, templates, provider registry and UI evidence floor retained. |

[EC01–EC07](../setup/validation.md#engineering-capability-boundary-acceptance-v222) are live acceptance cases, not executed tests. No host lifecycle, Grok Build billing or token comparison was performed. Engineering instructions cannot control provider infrastructure or guarantee usage savings.
