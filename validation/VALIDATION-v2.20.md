# AI SDLC Workflow v2.20 · Feature review formats

Baseline [v2.19](https://github.com/longle997/ai-sdlc-workflow/tree/a6b9a08759f0c078ab80db1104859438e8c3d24b). This release updates new feature review documents. It retains the existing modes, authorization rules and record layout.

| Offline check | Result |
| --- | --- |
| python3 -B -m unittest discover -s validation | 5 passed. Intent, Spec, both plan variants, journal boundary and mode references. |
| python3 -B -m unittest discover -s setup/guardrails | 13 comparator tests passed. |
| Baseline comparison | Both execution journals match v2.19 byte for byte. State, provider registry and previous reports unchanged. |
| Documentation | Relative file links in changed Markdown and the new review format anchor checked. |

The [setup validation procedure](../setup/validation.md) includes FR01–FR04. These live host exercises were not run. Static checks cannot establish agent behavior, review quality or actual user approvals.
