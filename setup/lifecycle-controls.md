# Lifecycle setup — authority, assurance and optional automation

Always read during setup; this is selection/configuration guidance, not a second installer. Use [tools.md](tools.md) as the sole installation and tool profile procedure. Preserve existing policies and verified tools. The playbook recommends committed artifacts, policy-backed skills, hooks, independent review, continuous evals and feedback from operations; our default is interactive and local-first. Choose per repository, capability and risk; no forced Claude-specific configuration or new runtime service.

## Interview (inspect first, confirm only unresolved decisions)

- Which system is authoritative for intent/requirements, design, plan, code/tests, PR approval, releases and incidents? Existing repository vs external requirement system vs manual. Confirm owners and synchronization/link policy. Keep task record parent and commit policy. Separate external updates and early stage commits require explicit approval; default local until Stop 2. Do not create task directories at setup.
- Which organization policies are applicable, where are authoritative versions, who approves exceptions and high-risk changes? Existing protected paths, test-change policy, allowed tools/sandbox, secret/data boundaries, code-owner and CI requirements. Prefer existing rules; record source/identity and owner or UNKNOWN, never invent them.
- Which proof commands work, what defines success, which test files/fixtures/config are protected once baseline is established? Which required checks apply before delivery? Is a read-only verifier available? What review policy is authoritative? If none propose a compact rule from default rubric, optional and reviewed. No mandatory REVIEW.md if equivalent exists.
- Select assurance per control: advisory only, detective verified, enforced verified, unavailable/unverified. Inspect existing host permission, hooks, Git hooks, CI checks and branch protection (authorized reads only). Ask about existing admin policy; do not change it. Choose optional deterministic protection, configuration eval runner or metrics adapter only when requested/needed. Core skills work without added software; if company requires enforced control and it cannot be verified, affected action is blocked.
- Confirm permitted environments and release owner if applicable. Default no deployment/rollback capability or standing production credentials. Optional CI read-only triage/incident source or aggregate metrics only with separately approved identity/data access and budget.

## Generate concise authority/control profile

Store in existing home AGENTS.md or a single approved Markdown appendix linked there; per-root details belong to the relevant root guidance. Keep always-loaded instructions short; link detailed policy references instead of copying. No extra mandatory registry. Use this adaptable example, resolving placeholders with actual facts:

```markdown
### Artifact authorities
| Artifact | Authority / location | Owner | Revision evidence | Copy/link/update policy |
|---|---|---|---|---|
| Requirements | <actual> | <confirmed or UNKNOWN> | <observed> | <read/link; external write requires approval> |

### Policy / review
- Policy ID / authoritative source / version / owner / applicable roots:
- Material conflicts and escalation route:
- Review policy source and severity rules:
- Test proof protection / required checks and expected outputs:

### Control assurance
| Control | Scope / action / version | Required? | Implementation | Verification evidence / status | Limitation / owner |
|---|---|---|---|---|---|
| Protected path | <actual> | <yes/no> | <existing or proposed> | <observed or UNVERIFIED> | <actual> |
- Config eval policy: <manual/approved runner, cases, threshold, budget, owner>
- Release / metrics: <manual/disabled or approved read scope; no production writes>
```

## Optional deterministic controls

Prefer existing vetted controls. For each proposed adapter/hook/check use generic tools.md profile with exact installed host version, official documentation for hook events/payload/exit semantics, scope, trusted configuration owner, failure mode, security boundary, allowed operations, positive/negative fixture tests, uninstall/rollback and cost. Show exact file/command diff at Stop 0; separate admin actions. No blind copy of playbook sample shell string-matching or host config. Native hooks differ across host surfaces; when unsupported, retain advisory/check/manual fallback and disclose missing enforcement. Never broaden permission to make an eval pass. Configure path permissions/sandbox/managed settings outside agent write control where policy requires strong enforcement. Git hooks are local and may be bypassable; CI/branch protection is distinct and must be observed. Test actual native edits, shell routes and alternate adapters that are in scope, not just a script returning an error. If enforcement not observed label UNVERIFIED or detective only.

The optional portable [frozen-file comparator](guardrails/check_frozen.py) and [self-tests](guardrails/test_check_frozen.py) use Python 3.8+ standard library. Select only if existing approved Python available or separately approved through tools.md. It reads an explicit list of regular non-symlink files under a root and compares SHA-256 with a baseline supplied by the trusted human/check runner. It makes no writes or network calls. Example: `python check_frozen.py snapshot --root <fixture> tests/regression.py` emits JSON to stdout; only an authorized owner may save it outside builder write scope. `python check_frozen.py verify --root <fixture> --manifest <trusted-manifest.json>` exits nonzero for mismatches, missing files, invalid input. Use the exact selected paths including relevant test helpers/config, check selection separately. Do not hash secrets. Copy this optional script only after Stop 0 and record its version; run self-tests in disposable directory before use. No default installation or binding. It is a detective comparator, not sandbox, hook, complete diff check or secure approval token. Agent-writable baselines are not trusted. Use a stable tree with no concurrent or hostile mutation; the comparator is not race-resistant and does not establish file ownership or prevent hardlink access. CI may integrate only with approved trusted manifest source, permissions and checked gate; do not assume local check prevents edits. Keep baseline and results in approved locations, not extra canonical feature files.

## Adoption levels

1. Default: artifact/policy links, plan-diff reconciliation, frozen proof and review rubric by instructions; local checks and human approvals; eval catalog manual, maintenance input supplied by developer.
2. Optional validated automation: existing local guards, CI required checks, isolated worktrees and config evals, provider review reads. Start one control/fixture at a time; report assurance by scope.
3. Organization-managed: admin-owned sandbox, credential restrictions, branch protection, noninteractive jobs and optional deterministic incident detection. Requires separate organization project and approval; do not create unattended deployment or rollback. Use [evals.md](evals.md) and [validation.md](validation.md) for actual acceptance. No setup-time PR, CI trigger or external write unless separately authorized outside normal setup.

Verify native read-only planning mode and worktree isolation only if selected. Record any inability to save authorized Markdown while in read-only mode; use approved narrow record-write path or stop, not broader edit permissions. No auto-accept enabled by default.
