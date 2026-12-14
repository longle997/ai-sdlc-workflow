# Specification — <task ID and title>

Revision: 1  
Based on: intent.md r<revision>

## 1. Feature overview
<Concise expected behavior, actors and scope reference.>

## 2. Observable business workflow
<Show the primary user journey or state transitions. Use a meaningful Mermaid diagram or concise table when useful. Describe UI behavior, not unapproved visual design or implementation.>

### UX behavior (U1–U3 only)
<Applicable journey, action hierarchy, interactions and relevant loading/empty/error/long-content states, responsive and accessibility expectations. Reference UI ACs in canonical list below; no duplicate list or implementation design.>

## 3. Functional and data requirements
| ID | Observable requirement | Intent / decision reference |
|---|---|---|
| FR-01 | <behavior> | <D-ID or source> |

<Where applicable, include a compact field/input/output table with required/optional, defaults and validation semantics.>

## 4. Business rules and constraints
| ID | Rule / preserved invariant | Accepted basis |
|---|---|---|
| BR-01 | <rule> | <D-ID or authoritative requirement> |

<Reference applicable existing domain rule/invariant IDs and exact accepted authority; distinguish confirmed, observed, inferred and proposed behavior. Map applicable invariants to canonical ACs, no duplicate list. Keep material authorization, compatibility, error semantics and accepted nonfunctional requirements visible. Distinguish deferred/nonblocking choices from blockers.>

## 5. Representative example
<Concrete input, action and result; label illustrative values. Examples do not introduce additional requirements.>

## 6. Acceptance criteria (one canonical list)
| AC ID | Scenario (Given / When) | Expected observable result (Then) | Requirement / rule / accepted basis |
|---|---|---|---|
| AC-01 | <scenario> | <result> | <FR/BR/D/source> |

## 7. Exceptional scenarios and coverage gaps
<Reference relevant AC IDs for boundaries, validation, denial, failure, state, concurrency or compatibility. Do not duplicate the AC list. Identify material unknowns and resolve before approval.>

## 8. Review checklist
<Highlight behavior, material decisions, constraints, exclusions and ACs needing review. Approval receipts live in state.json.>

<details>
<summary>Appendix — Detailed contracts, verification mapping and provenance</summary>

- Authoritative requirements/design source, revision and local copy status:
- Applicable policy IDs, source versions, owners, concerns and disposition:
- Brainstorming decision and terminology references; newly resolved behavior decisions and evidence:
- Detailed applicable input/output, cross-root and compatibility contracts (summarize material effects above):

| AC ID | Verification scenario / example ID | Actual test or manual evidence seam |
|---|---|---|
| AC-01 | EX-01 | <seam> |

<Reference source evidence and nonblocking deferred items; no duplicate requirements or AC definitions.>

</details>
