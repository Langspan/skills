---
name: multi-agent-scaling
description: "Choose useful parallelism, divide checkable work and coordinate agents within a budget. Use when running a crew, clearing a backlog, splitting independent research or implementation, resolving shared blockers, or deciding whether additional workers improve accepted throughput."
---

# Multi-agent scaling

Add workers while ready, independent, checkable work and integration capacity justify them. Optimize completed outcomes and the user's intervention burden, not the number of active agents.

## Establish the operating boundary

Read the target project's coordination rules and the host's actual capabilities. Resolve ownership, handoffs and integration through its existing tools or adapter. Respect explicit and implied authorization already present; do not ask again merely because work uses a subagent. Advice calls for an assignment recommendation and usable briefs; authorized execution calls for dispatch, integration and delivery through the requested destination.

Set a proportionate ceiling for workers, time, cost and further delegation. Keep one record of assignments and acceptance rather than a competing task system.

Use multi-agent-readiness when adoption or scaling depends on an uncertain repository or runtime. Assess only the proposed operating mode and its material constraints. An ordinary bounded delegation does not require a new readiness audit.

## Method

1. Define the user's outcome, authorized destination and independent acceptance for each task and the combined result. Keep one accountable integration and delivery owner.
2. Build a dependency graph from the actual work and owners. Group symptoms by cause; do not create one worker per failure before finding shared blockers.
3. Inspect shared bottlenecks such as an owner decision, build lock, review queue or missing continuation mechanism. Give each blocker one owner while parallelizing genuinely independent ready work. Re-run and regroup the remainder after a shared repair.
4. Pilot a representative task when the worker/model/tool combination is uncertain. Choose workers by needed capability, available capacity and data permissions.
5. Size the crew to ready independent tasks, review capacity and budget. One serial blocker needs one owner. A reported three-to-five-worker suggestion is a starting hypothesis for a particular host, not a target.
6. Assign bounded outcomes, exact input revisions, allowed edit surfaces, shared interfaces, preserved contracts, acceptance evidence, stop conditions and reporting paths. Use isolated workspaces or explicit disjoint ownership where concurrent edits could collide. Further delegation inherits the parent's budget and authority; avoid uncontrolled recursion.
7. Choose a coordination mode. An ordinary lead may work a bounded slice and wait on a critical dependency. A dedicated routing lead can keep dispatch/message tools only when the host supports it and the workflow deliberately chooses that restriction. Preserve required inspection and verification by assigning them to suitable workers.
8. Keep long work asynchronous when it improves responsiveness. Before relying on continuation, identify the actual next owner, wake-up mechanism, durable task state, bounded retry or lease policy and visible terminal outcome. A session timer or chat promise does not supply durable execution. Reconcile abandoned claims and unknown side effects before reassignment or retry. Route mechanically when the owner is known.
9. Inspect each worker result and verify the exact integrated candidate with checks proportionate to its risk and required gates. Passing branches on different bases do not prove their combination. A worker report includes conclusion, candidate identity, actual check, evidence location and remaining uncertainty; the report itself is not acceptance. Refresh affected evidence after integration or base movement.
10. Measure accepted work per elapsed time and total cost, including idle time, failures, duplication, rework and human review. Shrink or stop when marginal benefit disappears or the checker becomes the bottleneck.

## Evidence

Provide dependency/assignment state, budget use, accepted candidate and destination, actual checks, remaining blockers and final stop reason. Include owner, wake-up and terminal handling for pending work. Distinguish elapsed speedup from compute efficiency. Stop optional review and testing once meaningful risk is resolved; continue the authorized delivery instead of ending at worker completion.

Do not send private artifacts to another provider without applicable authority. More agents or cross-model agreement cannot establish correctness.

## References

- [Coordination modes](references/lead-and-workers.md) for optional dedicated leads and recoverable handoffs.
- [Worker economics](references/worker-economics.md) for critical-path examples.
- [Provenance](references/provenance.md) for source and empirical limits.

Use invariants-and-concurrency for contention, test-integrity for checker confidence and product-value-research for measured outcomes.
