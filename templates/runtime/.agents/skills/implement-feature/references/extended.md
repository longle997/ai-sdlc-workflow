# Extended flow (full Shift-Left)

1. **Intent (WHY):** clarify problem, user, desired outcome, boundaries and non-goals. Save to the task note and wait for confirmation. Do not proceed to specification until accepted.
2. **Specification (WHAT):** define observable behavior, numbered ACs, edge cases, compatibility, security and unresolved decisions. Update the note and wait for confirmation of this revision.
3. **Plan (HOW):** technical design, trade-offs, contracts, area dependencies, verification mapping, write scope, rollout/migration considerations and risks. Update the note; Stop 1 approval of the exact plan.
4. **Implementation:** delegate approved slices, record evidence and progress in the note, run required tests and integrated verification. Present implementation results and evidence for developer confirmation before moving to final independent review. That confirmation is not delivery permission.
5. **Review:** fresh independent review of actual final diff and evidence, security assessment and AC verification. Present the findings and updated note; obtain Stop 2 before delivery.

Use one Markdown note (see shared workflow reference) as the inspectable artifact for all stages, rather than a state machine or mandatory collection of files. Do not dump intent, spec and plan into one approval. If an accepted requirement or plan materially changes, invalidate affected approvals and evidence, revise the note and return to the earliest affected checkpoint. Routine fixes within approved scope need no separate product decision; relevant checks/review still need rerunning.
