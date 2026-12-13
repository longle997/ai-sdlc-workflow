# Package validation — v2.13 interactive setup and authentication

Baseline: complete v2.12 fresh setup ZIP. This release adds an instruction-driven SET1–SET10 interactive setup interview, exact action approval manifest, per-tool authentication checkpoints, non-secret local checkpoint/resume procedure and readiness handoff. The checkpoint is generated only with separate permission; it is not a new shipped file or runtime dependency. The comprehensive README and all four host guides cover fresh setup. No new tool or marketplace provider was selected or installed for a real project.

## Static checks and tests

| Check | Result |
|---|---|
| Package files | 33 (unchanged) |
| Relative Markdown links outside fenced blocks | 175/175 resolved |
| Markdown code fences | 34 balanced pairs |
| JSON files | 2/2 parsed; coordinator checkpoint example also parsed |
| Canonical skill names | 7/7 match directories |
| Runtime tree | 20/20 files byte-for-byte unchanged, including all seven skills, provider registry, task templates and shared protocols |
| Guardrail scripts | Byte-for-byte unchanged; 13/13 existing unit tests passed (`python -m unittest discover -s setup/guardrails -v`) |
| Provider registry | 20 capabilities, 22 candidate entries, no active bindings; unchanged |
| Setup stages | SET1–SET10 present |
| Prior explicit evaluation IDs | 60 retained; all prior evaluation content preserved |
| New setup acceptance scenarios | SW01–SW15 defined, NOT RUN |
| ZIP integrity / extracted content comparison | PASS at packaging |

## Scope and limitations

The wizard is Markdown guidance for the selected native main agent, not executable setup software. [Coordinator](../coordinator.md) and [setup validation](../setup/validation.md) define the interview, precise authorization, authentication and resume contracts. No real host setup, installation, provider acquisition, authentication, account access, checkpoint/resume trial, user interview, smoke action, external call or model eval was executed. Existing guardrail tests exercise only the frozen-file comparator, not setup. Cross-host behavior, credential handling, idempotence, permission enforcement, code quality and token/cost savings are unverified. Exact commands, approved tool/provider versions and authentication methods must be resolved during actual setup. Missing or denied authentication, provider, app or host capabilities must be reflected as pending/blocked with explicit fallbacks. No background services, automatic checks, new runtime agents or mandatory dependencies introduced.
