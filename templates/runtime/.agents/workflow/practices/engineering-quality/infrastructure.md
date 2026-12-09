# Infrastructure, configuration and delivery

Use only applicable entries. These are original engineering audit prompts informed by linked maintainer/standards guidance, not quotations or universal requirements. Resolve the exact source section and supported version before asserting applicability. Unless a binding standard, safety invariant or project rule requires it, treat the technique as guidance; evidence and verification are project-specific.

## INF-01 — Use cohesive modules and explicit interfaces only where reusable or isolating ownership
- **Applicability:** Terraform; version and provider-specific.
- **Evidence signal:** Duplicated resource groups, hidden module responsibilities.
- **Technique:** Use cohesive modules and explicit interfaces only where reusable or isolating ownership.
- **Exceptions / trade-offs:** Module moves can change state addresses; migration separately approved.
- **Verification:** fmt check, validate, approved plan and state-address review.
- **Source:** <https://developer.hashicorp.com/terraform/language/style> · <https://developer.hashicorp.com/terraform/tutorials/modules/pattern-module-creation>

## INF-02 — Use version-supported variable validation/preconditions where they express real constraints
- **Applicability:** Terraform configuration.
- **Evidence signal:** Invalid values accepted until late apply.
- **Technique:** Use version-supported variable validation/preconditions where they express real constraints.
- **Exceptions / trade-offs:** validate alone does not prove provider or runtime behavior; plan can access remote systems.
- **Verification:** Safe validation and approved environment-specific plan; never apply during audit.
- **Source:** <https://developer.hashicorp.com/terraform/language/validate>

## INF-03 — Use appropriate base and multi-stage builds
- **Applicability:** Docker builds.
- **Evidence signal:** Large image, build tools in runtime, excessive context.
- **Technique:** Use appropriate base and multi-stage builds; minimize runtime contents and context.
- **Exceptions / trade-offs:** Pinning needs update strategy; verify OS/architecture/native dependencies.
- **Verification:** Build in approved environment, size comparison and runtime smoke test.
- **Source:** <https://docs.docker.com/build/building/best-practices/>

## INF-04 — Use declarative version-controlled configuration and review workload settings against versioned docs
- **Applicability:** Kubernetes; actual cluster/API version.
- **Evidence signal:** Inconsistent manifests, mutable deployment assumptions.
- **Technique:** Use declarative version-controlled configuration and review workload settings against versioned docs.
- **Exceptions / trade-offs:** Changes to workloads can cause rollout or downtime; no live mutation without approval.
- **Verification:** Manifest/schema checks and approved dry-run; rollout risk review.
- **Source:** <https://kubernetes.io/blog/2025/11/25/configuration-good-practices/>

## INF-05 — Evaluate security, reliability, cost, performance and operations against actual needs
- **Applicability:** Cloud architecture.
- **Evidence signal:** Overprovisioned or unreviewed resources; unclear operational ownership.
- **Technique:** Evaluate security, reliability, cost, performance and operations against actual needs.
- **Exceptions / trade-offs:** Do not impose AWS on other providers; use corresponding maintainer framework.
- **Verification:** Document cost/operational tradeoffs and safe validation.
- **Source:** <https://docs.aws.amazon.com/wellarchitected/latest/framework/>

## INF-06 — Use existing lockfiles and approved checks
- **Applicability:** Dependency and release workflow.
- **Evidence signal:** Unreviewed updates or unverified remote pipeline status.
- **Technique:** Use existing lockfiles and approved checks; review dependency updates and actual CI evidence.
- **Exceptions / trade-offs:** No provider or automatic remediation mandated; release/merge/deploy separately approved.
- **Verification:** Lockfile diff, configured checks and actual CI status.
- **Source:** <https://docs.github.com/en/get-started/learning-to-code/finding-and-fixing-your-first-dependency-vulnerability>
