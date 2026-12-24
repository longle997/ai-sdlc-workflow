# v2.24 · Compact checkpoints and opt-in autonomous execution

The complete fresh-install package was tested offline using Python 3. Running `python3 -B -m unittest discover -s validation` passed 31 tests. Running `python3 -B -m unittest discover -s setup/guardrails` passed 13. The new blank state template has 18 lines compared with 113 in v2.23. No token or elapsed-time improvement was measured.

Coverage includes mode-specific records, schema 1 read-only inspection, stale revision and writer protection, recovery after journal append, changed approval bytes, invalid and incomplete slices, pending operation replay prevention, repair, local gate validation, actor and scope changes, stale proof, visual coverage, delivery and merge evidence. Existing engineering boundary, Graphify and frozen proof checks also ran.

These are synthetic local tests. They do not establish live host permissions, distributed exclusion, AI behavior, actual approval validity, visual quality, CI outcomes, deployment or real resource use. Use setup/validation.md for host-specific acceptance. No trigger, agent provider, VM controller or production integration is enabled by this release.
