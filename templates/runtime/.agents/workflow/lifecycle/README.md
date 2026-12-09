# Lifecycle quality controls — v2.4

Apply these references at the existing stages, not as a new runtime orchestrator. Based on the supplied Anthropic *AI-Native SDLC Playbook*, pp. 7–9, 11–53; see the kit's PLAYBOOK-ASSESSMENT.md for the mapping. This kit is provider-neutral and does not implement the playbook's unattended release loop. Existing Stop 0/1/2/3, independent review, persistence, read-only restrictions and organization policies remain binding.

| When | Required reference | Minimum outcome |
|---|---|---|
| Feature/bug/UI/refactor discovery and design | [artifact-and-policy.md](artifact-and-policy.md) | authoritative source, policy/owner and applicability, unresolved concerns |
| Plan before Stop 1, build and verification | [verification-controls.md](verification-controls.md) | executable proof, protected test contract, plan-diff reconciliation, observed enforcement level |
| Before independent review and Stop 2; explicit review-feedback request | [review-and-release.md](review-and-release.md) | risk-based review, current evidence, separate delivery/release status |
| When an incident, operational metric or recurring error is supplied, or at explicit retrospective | [maintenance-feedback.md](maintenance-feedback.md) | evidence-led next intent/bug/eval proposal, no implicit writes |
| Setup/upgrade or explicit AI configuration change | [agent-evaluation.md](agent-evaluation.md) | regression fixture results, scoped approval before config changes |

Main agent reads applicable references before the corresponding activity and passes exact references to workers. Do not reload all references at each stage. Quick uses concise entries, not weaker gates. Feature stores evidence in its existing four-file record; other tasks use chat or existing authorized notes. Refactor audit is read-only; explain-code remains on its separate read-only path and does not gain new runtime permissions. No new daily skill is required. Missing mandatory policy/check or inaccessible required reference blocks affected work; optional automation may remain disabled. Report via existing execution monitoring, with actual executor and evidence; no unobserved telemetry.

Control assurance labels: `ADVISORY` (instructions), `DETECTIVE_VERIFIED` (tested check detects a specific violation but does not prevent it), `ENFORCED_VERIFIED` (tested control blocks the specified operation on the actual path), `UNVERIFIED` (not demonstrated), `NOT_APPLICABLE`. Scope every label to host/version, action, repository, environment and evidence. A skill, JSON file, local script or untested hook is not an enforced boundary. Never claim coverage outside tested paths.
