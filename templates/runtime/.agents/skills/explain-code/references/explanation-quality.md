# Explanation quality — evidence and acceptance

Before answering, reconcile the output against the code actually inspected. This is a lightweight self-check, not implementation review or a new sub-agent requirement.

## Evidence labels

| Label | Meaning | Example |
|---|---|---|
| CONFIRMED | Directly established by inspected source or explicitly supplied existing evidence; specify kind | A method returns a value on a visible branch |
| INFERRED | Reasoning supported by evidence but not directly established | A design trade-off not documented by authors |
| UNVERIFIED | Missing code, inaccessible root, dynamic configuration, deployment or runtime behavior | Which implementation is selected in production |
| ILLUSTRATIVE | Synthetic example, analogy or simplified model, not actual observed result | Example expense split using invented values |

Static confirmation does not prove execution or current test success. Existing test assertions establish expected behavior; historical logs are scoped to their recorded environment/time. Use these labels where a material distinction is needed, not on every sentence. Prefer accurate qualification over confidence scores or invented precision.

## Source citation contract

Use `root-alias:relative/path:lineStart-lineEnd` plus symbol, e.g. `be:src/services/example.ts:18-27 — calculate()`, illustrative format only. For pasted snippets use 'provided code' and verified line numbers if available. If line numbers unavailable, give path/symbol and state limitation. Cite exact current local code; dirty files cannot be reliably linked to a remote commit. Remote links are optional and only appropriate for an already verified matching immutable revision and supported URL format; no network retrieval during this skill. Never expose private remote credentials. Short excerpts must preserve actual syntax, clearly identify omissions and redactions, and be distinct from illustrative pseudocode. Keep references close to claims and diagram legends.

## Final check (both modes)

| Check | Acceptance |
|---|---|
| Scope | Correct target and mode; approved roots only |
| Evidence | Material claims and diagram relationships supported or qualified; real source paths/ranges verified |
| Code | Snippets actually read, short and correctly mapped to steps; no invented code presented as source |
| Behavior | Conditions, branch order, data transformations and outcomes consistent; no unverified runtime claims |
| Example | Synthetic input traced correctly against source; result labeled static/illustrative |
| Visual | Right diagram type, readable labels, source legend, honest render/fallback status |
| Teaching | Simple: plain language, purpose, stepwise explanation. Technical: actual call/data trace and relevant alternatives/trade-offs |
| Privacy | No credentials, personal records, unrelated code or external transmission |
| Read-only | No installs, graph builds/refresh/log writes, app/test runs, network actions, files, commits or task notes |

Fix any incorrect reference or unsupported claim before responding; where evidence remains missing, limit the claim and specify what is needed. Do not claim a PASS for checks not performed. For complex investigations give a short 'scope and limitations' statement including unavailable roots, stale graph fallback or static-only evidence; for simple questions keep it proportional. No arbitrary minimum number of citations or diagrams.
