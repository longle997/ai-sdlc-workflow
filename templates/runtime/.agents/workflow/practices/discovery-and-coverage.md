# Decision-driven discovery and behavior coverage

Use for every feature and for disputed/unclear bug contracts. Keep the depth proportional to the task; no additional approval gate. Main agent owns decisions and the accepted behavior list.

## 1. Resolve the important unknowns

- Read the ticket, live implementation, relevant tests and approved decisions first. Separate observed facts, assumptions, recommendations and decisions already accepted.
- Identify choices that change user outcomes, access rights, data semantics, scope or compatibility. For each, note the prerequisite choices, options, recommendation and reason. Resolve facts from source rather than asking the developer.
- Ask only unresolved decisions whose prerequisites are settled. Group independent questions; wait for answers before pursuing dependent questions. Silence is not approval. Routine code choices and test cases are not product questions.
- Restate the agreed outcome and exclusions. Use the existing level's approval gates, not a new ceremony.

## 2. Separate rules from examples

Use lightweight Example Mapping: one story, its behavior rules, representative test examples, open questions. Classify candidates before adding scope:

| Candidate | Treatment |
|---|---|
| Accepted observable behavior or existing mandatory contract | Acceptance criterion (AC) with stable ID and source |
| Boundary/input/failure case exercising a rule | Verification example linked to that AC |
| Material unresolved behavior choice | Ask developer |
| Useful but unnecessary adjacent change | Out of scope; propose separately |
| Unsupported or redundant speculation | Omit |

Do not dismiss a credible security, integrity or compatibility hazard. Investigate it or escalate. For bugs, preserve expected versus actual behavior as the central contract; do not manufacture new requirements from symptoms.

## 3. Produce a single traceable set

For each AC record ID, expected externally observable result, accepted basis (ticket, user decision, existing contract), representative positive/negative checks as appropriate. Map each AC to implementation files/slices and test evidence as work progresses. A new AC or changed expectation needs acceptance; a new test example of an unchanged rule does not. Review against the same complete list, not a condensed substitute.

Example (illustrative): AC-01: an authorized user exports only filtered records (accepted ticket). Check one matching row, an empty result and rejected unauthorized access if the authorization contract applies; do not create three separate export requirements just because three tests exist.
