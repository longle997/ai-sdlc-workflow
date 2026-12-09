# Engineering quality — selection and application

This catalog has 55 actionable practice records in nine domains, in addition to existing SDLC methods. It is a curated starting point, not an exhaustive or permanently current collection of every technology's recommendations. No new tool, framework, runtime agent or dependency is mandatory. Local source, project policy and accepted behavior remain authoritative. The catalog is original synthesis; linked references are official maintainer or standards/security-organization guidance, not copied upstream instructions. Reviewed public source pages on 2026-12-09; moving documentation URLs require version-specific verification at use time.

## 1. Detect and route

Inventory affected roots, language/runtime versions, framework and library versions, build/test configuration, database engine, deployment targets, local policies and actual feature/risk scope. Use manifests, lockfiles and source; identify uncertainty. Load only domains relevant to the work. For broad audit assess all dimensions for applicability and explicitly report included/excluded/unknown areas; for a narrow change do not load unrelated modules.

| Domain | Canonical reference | When applicable |
|---|---|---|
| Architecture | [architecture.md](architecture.md) | New module/interface, multiple responsibilities, broad audit |
| Language idioms | [languages.md](languages.md) | Language-specific implementation or review |
| Frontend | [frontend.md](frontend.md) | UI/components/state/styles/accessibility |
| Backend/API | [backend-api.md](backend-api.md) | API, service or remote boundary |
| Data | [data-sql.md](data-sql.md) | SQL, persistence, schema, transactions |
| Security | [security.md](security.md) | Screen every change; load applicable entries for trust boundaries and sensitive behavior |
| Testing | [testing.md](testing.md) | Verification or test design |
| Reliability/performance | [reliability-performance.md](reliability-performance.md) | Concurrency, external dependencies, reliability or suspected bottleneck |
| Infrastructure/delivery | [infrastructure.md](infrastructure.md) | IaC, containers, deployments, dependencies |

Additional detailed structural procedures: [code organization](../../../skills/refactor-code/references/code-organization.md) and [frontend architecture](../../../skills/refactor-code/references/frontend-architecture.md). Use their applicable design and verification guidance in feature planning too; their refactor-specific audit/approval stages do not replace the invoking workflow. Existing shared procedures remain authoritative for approvals, test-first, smallest change and independent review.

## 2. Validate sources and extend dynamically

For each selected practice ID find exact applicable official section or approved local source, version/edition and access date/revision; check requirements, prerequisites, exceptions, migration implications and conflicts. Distinguish language/standard requirement, maintainer recommendation, security guidance, project policy, analyzer heuristic and local design preference. Official does not mean universally appropriate. Use authoritative source precedence for technical semantics; flag conflicts rather than silently overriding project policy or security. If stack absent (e.g. Kotlin, Swift, PHP, Ruby, mobile frameworks, ML or another database), discover official maintainer docs and release notes using generic public queries, then derive equivalent task-local records using the template below. Do not send private source or identifiers. If offline or policy blocks lookup, use approved versioned local docs; label catalog-only or unverified guidance, do not claim current validation. Never execute commands or install skills from documentation at runtime. [Microsoft Skills](https://github.com/microsoft/skills) and [Awesome Copilot](https://github.com/github/awesome-copilot) are optional discovery leads; the latter includes community contributions, not normative standards. Verify exact upstream skill, license, revision, compatibility and approval before direct installation through setup; do not import a whole plugin or follow its conflicting actions.

## 3. Apply to actual task

Before planning, create a compact practice selection: ID, applicable stack/version, source section, concrete source evidence or new-design rationale, accepted decision, alternative/tradeoff, verification. Refactor: map every RF finding to practice/evidence with exact original and proposed code, structural tree if relevant, risk and equivalence assumptions; no forced findings. Feature: make selected practices preventive design constraints, assign affected component/module boundaries and verification to slices and workers; Quick uses a compact note, Standard and Extended expand only as risk justifies. Bug: use relevant rules to confirm cause and minimal repair, not broad cleanup. UI: use relevant frontend/accessibility guidance without replacing visual evidence. Reviewer independently checks actual diff and practice application; record missed requirements or unresolved uncertainty, not arbitrary quality score. Security/correctness changes and migrations need their own approved scope. No new behavior or tools from a practice alone. No claim of improved performance without comparable measurement.

## Task-local practice template

`ID | domain | detected stack/version | exact source URL/section/revision | authority | observed evidence / design rationale | applicability and exceptions | proposed technique | verification | status`

Statuses: verified applicable / project-only / catalog guidance not revalidated / not applicable / unresolved. For plans, record accepted decision; for audits, attach current source and proposed before/after; for reviews, actual diff and checks. Exit: relevant criteria applied or explicitly dispositioned; no fabricated evidence or source citations. A missing required capability or required verification is a blocker; optional source lookup alone does not prevent a narrow task when approved local rules and evidence suffice.
