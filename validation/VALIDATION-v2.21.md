# AI SDLC Workflow v2.21 · Resource-aware execution

Baseline: v2.20 (1e0ba3dbc419d7eb490aa2eea35517960b7de436). Route each stage to sufficient authorized capabilities, minimize redundant image/environment use and checkpoint safely when budgets block progress. No new provider, runtime engine, task files, approval gates, or feature template changes.

| Offline check | Result |
| --- | --- |
| `python3 -B -m unittest discover -s validation` | 9 tests: existing 5 review-format checks and 4 static resource-routing integration checks. |
| `python3 -B -m unittest discover -s setup/guardrails` | 13 existing frozen-proof comparator tests. |
| Diff review | Existing feature templates, state schema, provider registry and historical release reports unchanged; visual evidence floor retained. |

The [RE01–RE08 acceptance scenarios](../setup/validation.md#resource-aware-execution-acceptance-v221) are live host pilot specifications, not completed tests. No Grok Build VM/browser/model execution or billing comparison was performed. The policy is instruction-based, does not guarantee hard token caps, and cannot control mandatory provider overhead. Token savings are unmeasured.
