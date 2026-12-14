# Package validation — v2.18 simplified feature planning

Baseline: v2.17 commit 7b57b3d72fea0a338a43debaee83d39716807f20. New Quick and Standard tasks use plan.md and state.json; Extended retains sequential intent, spec and plan approvals. File-first review replaces repeated artifact output in chat. Templates adapt the [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook#sd-s1), retaining exact local scope, acceptance criteria, proof, review and delivery boundaries.

| Check | Result |
|---|---|
| Candidate tree before this report | 48 files; new quick-plan template present |
| Historical validation reports | All 14 original report blob identities preserved in candidate tree |
| Quick and regular plan | One exact contract marker pair each; existing slice, independent review and delivery headings present |
| State template | JSON parsed, schema_version 1; original file unchanged |
| New behavioral cases FP01–FP10 | Specified in [setup validation](../setup/validation.md), NOT RUN |
| Frozen-file comparator tests | Unchanged scripts; NOT RUN for this release |
| Live host, provider, token/quality evaluation | NOT RUN |

Limitations: Static targeted checks only; no full link/anchor audit, fresh installation, independent behavioral execution or measured token savings. New plan-only records explicitly skip intent/spec stages; existing active records keep their prior layout and approvals. Existing Extended post-build evidence confirmation, UI/design gates, independent review and delivery controls remain. State/proof instructions are not deterministic enforcement. No new runtime dependency or provider.
