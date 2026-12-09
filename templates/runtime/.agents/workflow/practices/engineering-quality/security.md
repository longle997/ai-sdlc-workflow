# Security, privacy and dependency safety

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## SEC-01 — Check authorization server-side on each relevant resource/action
- **Applicability:** Any protected operation.
- **Evidence signal:** Authentication assumed sufficient; object/tenant access missing.
- **Technique:** Check authorization server-side on each relevant resource/action; default deny as appropriate.
- **Exceptions / trade-offs:** Do not change policy silently; distinguish vulnerability from style issue.
- **Verification:** Negative tests for roles, object and tenant boundaries.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>

## SEC-02 — Validate server-side using domain rules and context-specific safe output handling
- **Applicability:** Untrusted input/output.
- **Evidence signal:** Validation only client-side; injection or unsafe output handling.
- **Technique:** Validate server-side using domain rules and context-specific safe output handling.
- **Exceptions / trade-offs:** Validation alone does not prevent injection; preserve accepted valid input.
- **Verification:** Malformed, boundary and hostile input tests.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html>

## SEC-03 — Use approved secret mechanism, least privilege and rotation capability
- **Applicability:** Secrets and credentials.
- **Evidence signal:** Secrets in source, logs, image layers or broad access.
- **Technique:** Use approved secret mechanism, least privilege and rotation capability.
- **Exceptions / trade-offs:** Never print secrets; suspected exposure needs separate incident handling.
- **Verification:** Inspect references/config without values; verify scopes in safe environment.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html>

## SEC-04 — Record meaningful security events with redaction and protected access
- **Applicability:** Audit and operational logs.
- **Evidence signal:** Sensitive tokens or personal data logged; missing security events.
- **Technique:** Record meaningful security events with redaction and protected access.
- **Exceptions / trade-offs:** Minimize personal data and cardinality; retention policy applies.
- **Verification:** Inspect sanitized logs and failure cases; no secret disclosure.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html>

## SEC-05 — Use approved vulnerability/lockfile checks and evaluate supported updates
- **Applicability:** Dependency manifests and lockfiles.
- **Evidence signal:** Known vulnerable package or unreviewed dependency expansion.
- **Technique:** Use approved vulnerability/lockfile checks and evaluate supported updates.
- **Exceptions / trade-offs:** Do not auto-upgrade or install tools; exploitability and compatibility require evidence.
- **Verification:** Advisory ID, affected version, tests and lockfile diff.
- **Source:** <https://docs.github.com/en/get-started/learning-to-code/finding-and-fixing-your-first-dependency-vulnerability>

## SEC-06 — Scope identity to necessary actions/resources and separate duties
- **Applicability:** Cloud identities and permissions.
- **Evidence signal:** Wildcard privileges or shared broad credentials.
- **Technique:** Scope identity to necessary actions/resources and separate duties.
- **Exceptions / trade-offs:** Provider policy and deployment constraints matter; IAM edits separately approved.
- **Verification:** Policy review and authorized positive/negative checks.
- **Source:** <https://docs.aws.amazon.com/wellarchitected/latest/framework/sec-design-principles.html>
