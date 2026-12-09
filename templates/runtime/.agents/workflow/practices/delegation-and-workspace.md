# Bounded delegation and multi-repository delivery

Use when planning scope or handing off work. Keep the existing technical agents; no new lifecycle agents or worker profiles required.

## Workspace boundaries

For each task, determine actual Git roots and current worktrees. Distinguish visible, relevant, explicitly approved for edits, and excluded. A directory granted to a host is not authority to modify it. Record alias, root, branch/HEAD, relevant pre-existing changes and untracked files, instructions and available checks. Avoid secrets; do not widen access. Reference-only roots stay unchanged. One AC list and one note, independent evidence and delivery targets per Git root.

Map each behavior to real contracts, owners, consumers and dependencies. Identify API field/error changes, database constraints/migrations, infrastructure inputs/outputs and rollout compatibility where relevant. Separate code implementation order from merge and rollout order. Prefer compatible staged transitions when needed; never alter applied migrations casually or apply Terraform as a check. No assumption that SQL, BE, FE and infra always run in that order.

## Worker decision

Delegate bounded work to an existing specialist if the result is useful and scope, expertise or independence justify the cost. Keep tiny sequential investigations inline. Required independent review cannot be replaced by self-review. Parallel execution only when dependencies are settled, allowed write paths do not overlap, actual host supports safe isolation, and the parent can integrate results. If not, execute sequentially. Do not start a worker merely to represent a workflow step.

Give each worker the existing shared brief plus accepted revision, root snapshot, concrete file/symbol references, dependencies, exclusive write paths, intended test seam and required output. Workers may not expand scope, change contracts, authorize themselves or deliver changes. Parent checks the returned evidence against live files, resolves integration and owns the final outcome. Observe actual host dispatch; report inline fallback honestly.

## Integration

Review local diffs and check affected cross-root behavior (e.g. FE request vs BE response, migration vs ORM, infra output vs runtime config). Record actual integrated checks or NOT RUN, not an assumption from local green checks. Proposed MRs include per-root branches, dependencies, CI status if observed and safe merge/rollout constraints. No global Git transaction is assumed.
