# Backend services, APIs and contracts

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## API-01 — Use consistent resource/operation semantics and compatible status/error contract
- **Applicability:** HTTP REST APIs; existing contract.
- **Evidence signal:** Inconsistent resource paths, methods or response status semantics.
- **Technique:** Use consistent resource/operation semantics and compatible status/error contract.
- **Exceptions / trade-offs:** Do not redesign RPC/GraphQL as REST; compatibility changes separately approved.
- **Verification:** Consumer contract, error and integration tests.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design>

## API-02 — Consider bounded pagination/filtering with stable ordering and explicit limits
- **Applicability:** Collection endpoints with growth.
- **Evidence signal:** Unbounded list queries and payloads.
- **Technique:** Consider bounded pagination/filtering with stable ordering and explicit limits.
- **Exceptions / trade-offs:** New pagination can break existing clients; match accepted contract.
- **Verification:** Boundary, empty, ordering and pagination continuity tests.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design>

## API-03 — Consider asynchronous operation with durable status and explicit completion/error contract
- **Applicability:** Long-running operations.
- **Evidence signal:** Synchronous request exceeds timeout or holds scarce resources.
- **Technique:** Consider asynchronous operation with durable status and explicit completion/error contract.
- **Exceptions / trade-offs:** Adds complexity; only for demonstrated long-running need; behavior change.
- **Verification:** Status polling, failure, retries and authorization tests.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-implementation>

## API-04 — Validate at trust boundaries
- **Applicability:** Service boundaries and inbound data.
- **Evidence signal:** Transport object directly used as trusted business input.
- **Technique:** Validate at trust boundaries; keep domain invariants and transport responsibilities clear.
- **Exceptions / trade-offs:** Avoid unnecessary mapper layers; validation changes may reject previously accepted input.
- **Verification:** Valid, invalid, unauthorized and compatibility cases.
- **Source:** <https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html>

## API-05 — Set explicit time budgets and bounded retry policy where safe
- **Applicability:** Remote calls and dependency failure.
- **Evidence signal:** Unbounded waits or retries across multiple layers.
- **Technique:** Set explicit time budgets and bounded retry policy where safe; propagate actionable failures.
- **Exceptions / trade-offs:** Retry only transient and safe/idempotent operations; contract changes separate.
- **Verification:** Timeout and fault injection tests in approved nonproduction environment.
- **Source:** <https://learn.microsoft.com/azure/architecture/best-practices/transient-faults>

## API-06 — Consider circuit breaker or load shedding when failure pattern warrants it
- **Applicability:** Distributed dependency under sustained failure.
- **Evidence signal:** Repeated failing calls exhaust resources.
- **Technique:** Consider circuit breaker or load shedding when failure pattern warrants it.
- **Exceptions / trade-offs:** Not a default for simple local calls; define recovery behavior.
- **Verification:** Failure, recovery and capacity evidence.
- **Source:** <https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker>
