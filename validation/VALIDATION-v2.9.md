# Validation — v2.9 manual provider maintenance

Baseline: actual v2.8 ZIP. Complete fresh-install package, no previous version required. No upstream provider is bundled or installed; empty active bindings are intentional.

| Check | Actual result |
|---|---|
| Custom package files | 31 → 32 (one maintenance skill added; previous validation report replaced) |
| Canonical skill names | 6/6, five existing development skills plus update-skills |
| Relative Markdown links | 116/116 resolve |
| JSON parsing and Markdown fence parity | PASS |
| Provider candidate registry | 16 capabilities / 17 candidates / zero active bindings; manual-only flags checked |
| Existing five skill directories | 10 files byte-for-byte unchanged, including task templates and task record |
| Existing guardrail scripts | both byte-for-byte unchanged |
| Guardrail unit tests | 13/13 passed, actual local execution |
| Maintenance acceptance cases | MU01–MU13 specified, NOT RUN |
| Existing EV01–EV15 / CP01–CP14 | retained, model trials NOT RUN |
| Actual network provider comparison, staging/activation/rollback and host invocation | NOT TESTED |

## Design decisions and limitations
- Default `update-skills` is read-only `check all`; `upgrade` requires exact Stop 0 approval, validation and controlled activation. No check on startup, normal workflow invocation or resume. No scheduler, service, new executable dependency or separate maintenance state file.
- Existing registry schema is extended additively with manual-only policy and approved source/track mapping. Pins are immutable until approved activation; missing tracking metadata means unknown/pinned-only, not latest. No registry writes in check mode.
- Compare relevant upstream source closure rather than repository HEAD alone, including dependency origins and local adapter drift. Preserve prior installed version and recovery information. No application edits, feature records or delivery actions.
- Setup and all four host guides now register explicit-only maintenance using verified host discovery or canonical-file fallback. Exact host behavior, approved network adapter availability and deterministic enforcement remain to be validated in actual project setup. These Markdown instructions are not an automated package manager, security boundary or demonstrated upgrade transaction.
- No application repository, external repository or user installation changed. No upstream updates claimed. Static verification and existing utility tests do not prove model compliance or provider compatibility.

## Fresh-install documentation edition
The README was rewritten as a complete standalone setup and usage guide, not release notes. No runtime, setup module, host guide, task template, script or registry content changed from the v2.9 baseline. All 32 files are included. Rechecked 143 relative Markdown links (all resolved), parsed both JSON files and reran the 13 guardrail unit tests (all passed). The original table above records the earlier v2.9 baseline checks; runtime limitations remain unchanged.
