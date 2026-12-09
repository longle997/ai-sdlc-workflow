# Maintenance feedback and measured improvement

Source: playbook pp. 13, 17, 21, 24, 26, 29, 33–35, 39, 44–53. The existing kit can close the loop manually first; no monitoring daemon, telemetry exporter, incident integration, scheduled job or automatic rollback is installed.

## Incident to next task

When explicitly given a ticket, alert, review finding, CI failure or sanitized metrics, confirm service/root, environment, time window/timezone, deployment/version, expected baseline or SLO, impact, authoritative evidence and owner. Distinguish observed symptom, hypothesis and confirmed cause. Use only approved read-only data sources and actual scope; do not access sensitive production data or act on real systems by default. Evaluate alternative explanations. If evidence insufficient report next diagnostic step, not speculative fix. Route to fix-bug for established defect or implement-feature for new requirement; no silent switching. Propose an intent in chat with source/incident ID, evidence, impact, proposed outcome, affected systems, constraints, open questions and regression test/eval candidate. Only create the four feature files after the feature invocation and folder grant; bug notes follow existing policy. Human decides fix now/schedule/dismiss. Reuse links to existing incident authority, no duplicate external updates.

For explicitly approved maintenance automation design, define one metric, actual source and query, safe baseline/window, minimum sample size, missing-data behavior, thresholds and owner; deterministic detection with tested boundaries, dedup/cooldown, noise review and escalation. The playbook illustrates sigma-based tiers, but do not impose statistical thresholds without validating data assumptions. Begin log-only then read-only diagnosis; proposed changes use existing PR review and approval flow. Never enable automated rollback/deploy, test quarantine, secret access or production mutation through this kit. Any production runbook execution is outside daily workflows and requires trusted environment gate, specific authorization and verified runbook. No standing production credentials. Config/automation must be separately approved with budget, retention, permissions and alert routing; no default exporter or external data transfer.

## Metrics — use real records only

Use a small owner-selected set; define numerator/denominator, event timestamps, window and missing-data treatment. No fabricated telemetry, productivity scores, percentages from anecdotes or inferred model cost. Separate optional baseline comparison from claimed impact. Example selection:

| Metric | Calculation / authoritative evidence |
|---|---|
| Intent-to-spec / plan-to-PR lead time | elapsed observed artifact/approval and PR timestamps, same task; distinguish waiting and processing if available |
| Requirements rework | count material spec revisions after first approved plan; task record/Git |
| First-pass CI success | initial eligible CI runs passing / eligible initial runs; exclude cancelled, report missing |
| Review turnaround and rework | first review minus PR-open time; number of material review repair cycles, provider history |
| Agent configuration eval pass rate | passing applicable cases / executed applicable cases; report skipped/unverified separately and hard-gate failures |
| Escaped defects / change failure rate | incidents linked to deployed changes / eligible deployments where defined; no attribution without evidence |
| Incident-to-intent / repeat incident | observed detection to triage-ready intent; count matched recurring incident class |

Do not mandate organization metrics for each small task. Record only known safe observations in existing journal/report. Optional aggregate measurement requires separately authorized read scope, not automatic monitoring.

## Learn without self-modification

For recurring or serious failure propose structural prevention (test, typed contract, permission, deterministic check) before adding long instruction prose. Identify exact prior evidence, proposed rule/skill change, policy owner, potential false positives, regression eval and rollback. Add a sanitized incident-derived eval case when failure is in agent behavior/config; add application regression test for software defect through approved workflow. Do not automatically edit AGENTS.md, rules, skills, tests or CI in response to a lesson. Use existing explicit config approval and [agent-evaluation.md](agent-evaluation.md). Close feedback only on observed resolution, never assume deployed or incident resolved.
