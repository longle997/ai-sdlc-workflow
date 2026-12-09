# Reliability, performance and observability

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## REL-01 — Bound retries with backoff/jitter and total deadline where appropriate
- **Applicability:** Remote dependencies.
- **Evidence signal:** Infinite retries, retries at multiple layers or synchronized retry bursts.
- **Technique:** Bound retries with backoff/jitter and total deadline where appropriate.
- **Exceptions / trade-offs:** Non-idempotent writes need deduplication or explicit reconciliation; no blind retry.
- **Verification:** Transient/permanent failure and duplicate side effect tests.
- **Source:** <https://learn.microsoft.com/azure/architecture/best-practices/transient-faults>

## REL-02 — Design for expected failures
- **Applicability:** Cloud workloads and distributed services.
- **Evidence signal:** No documented failure recovery or capacity assumptions.
- **Technique:** Design for expected failures; use approved recovery tests and capacity evidence.
- **Exceptions / trade-offs:** Do not introduce distributed infrastructure without need; no production chaos tests.
- **Verification:** Nonproduction recovery evidence and explicit limitations.
- **Source:** <https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-design-principles.html>

## REL-03 — Make concurrency ownership, cancellation and resource limits explicit
- **Applicability:** Concurrent Python tasks or analogous runtimes.
- **Evidence signal:** Detached task, hidden error or unbounded work.
- **Technique:** Make concurrency ownership, cancellation and resource limits explicit.
- **Exceptions / trade-offs:** Version-specific structured concurrency changes semantics; compare alternatives.
- **Verification:** Cancellation, ordering, failure and resource cleanup tests.
- **Source:** <https://docs.python.org/3/library/asyncio-task.html>

## REL-04 — Establish baseline, measure bottleneck and compare equivalent workload
- **Applicability:** Performance-critical path.
- **Evidence signal:** Optimization justified only by intuition.
- **Technique:** Establish baseline, measure bottleneck and compare equivalent workload.
- **Exceptions / trade-offs:** Do not add caches or concurrency before understanding correctness and cost.
- **Verification:** Record workload, environment, sample count and measured deltas.
- **Source:** <https://docs.aws.amazon.com/wellarchitected/latest/framework/> · <https://vuejs.org/guide/best-practices/performance>

## REL-05 — Use existing logs, metrics and traces with appropriate correlation and actionable signals
- **Applicability:** Observable services.
- **Evidence signal:** Failures cannot be traced across boundaries.
- **Technique:** Use existing logs, metrics and traces with appropriate correlation and actionable signals.
- **Exceptions / trade-offs:** No new telemetry vendor by default; redact sensitive data and bound cardinality.
- **Verification:** Safe request/failure trace and metric inspection.
- **Source:** <https://opentelemetry.io/docs/concepts/signals/>

## REL-06 — Evaluate cache only against measured need, freshness and ownership
- **Applicability:** Caching in services.
- **Evidence signal:** Repeated expensive reads or proposed cache without invalidation.
- **Technique:** Evaluate cache only against measured need, freshness and ownership.
- **Exceptions / trade-offs:** Stale data, authorization scope and invalidation may change behavior.
- **Verification:** Hit/miss, stale data, tenant isolation and measured load.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/index-best-practices>
