# Data modeling, SQL and persistence

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## DATA-01 — Use appropriate unique, foreign key, check or not-null constraints where invariant requires
- **Applicability:** Relational database; match engine/version.
- **Evidence signal:** Invariant checked only in application; concurrent invalid rows possible.
- **Technique:** Use appropriate unique, foreign key, check or not-null constraints where invariant requires.
- **Exceptions / trade-offs:** Existing bad data and migration locks require plan; not pure refactor.
- **Verification:** Migration on safe fixture; boundary and concurrent writes.
- **Source:** <https://www.postgresql.org/docs/current/ddl-constraints.html>

## DATA-02 — Choose transaction boundary and isolation based on invariant and concurrent behavior
- **Applicability:** Relational transactions; engine-specific.
- **Evidence signal:** Multiple related writes can partially succeed or race.
- **Technique:** Choose transaction boundary and isolation based on invariant and concurrent behavior.
- **Exceptions / trade-offs:** Isolation changes affect locks, throughput and retries; verify actual engine semantics.
- **Verification:** Rollback, concurrent writes, isolation and retry tests.
- **Source:** <https://www.postgresql.org/docs/current/transaction-iso.html>

## DATA-03 — Inspect query plan and actual query shape
- **Applicability:** Query-heavy path.
- **Evidence signal:** Repeated queries, scans or high latency suspected.
- **Technique:** Inspect query plan and actual query shape; consider batching or index changes based on evidence.
- **Exceptions / trade-offs:** Indexes cost storage and writes; EXPLAIN ANALYZE executes query; no production execution without approval.
- **Verification:** Safe fixture plan and measured latency/IO, result equivalence.
- **Source:** <https://www.postgresql.org/docs/current/using-explain.html>

## DATA-04 — Bind values using driver parameter API
- **Applicability:** SQL with untrusted input.
- **Evidence signal:** SQL string concatenation with values.
- **Technique:** Bind values using driver parameter API; allowlist dynamic identifiers separately.
- **Exceptions / trade-offs:** Parameters cannot represent arbitrary SQL identifiers; security fix separately scoped.
- **Verification:** Injection regression tests and equivalent legitimate input.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html>

## DATA-05 — Plan compatible schema evolution and explicit rollout/rollback constraints
- **Applicability:** Schema and API evolution.
- **Evidence signal:** Breaking migration assumes simultaneous deploy of all consumers.
- **Technique:** Plan compatible schema evolution and explicit rollout/rollback constraints.
- **Exceptions / trade-offs:** A schema migration is separate from pure refactoring; destructive operations require authorization.
- **Verification:** Old/new client compatibility and safe migration rehearsal.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design> · <https://www.postgresql.org/docs/current/ddl-constraints.html>
