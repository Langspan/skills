---
name: multi-agent-scaling
description: "Choose useful parallelism, divide checkable work and coordinate agents within a budget. Use when running a crew, clearing a backlog, splitting independent research or implementation, resolving shared blockers, or deciding whether additional workers improve accepted throughput."
---

# Multi-agent scaling

Add workers while ready, independent, checkable work and review capacity justify them.

## Establish the operating boundary

Read the target project's coordination rules and the host's actual capabilities. Resolve ownership, handoffs and integration through its existing tools or adapter. Respect explicit and implied authorization already present; do not ask again merely because work uses a subagent.

Set a proportionate ceiling for workers, time, cost and further delegation. Keep one record of assignments and acceptance rather than a competing task system.

## Method

1. Define the outcome and independent check for each task and the combined result.
2. Build a dependency graph from the actual work and owners. Group symptoms by cause; do not create one worker per failure before finding shared blockers.
3. Clear the serial critical path. Re-run and regroup the remainder after a shared repair.
4. Pilot a representative task when the worker/model/tool combination is uncertain. Choose workers by needed capability, available capacity and data permissions.
5. Size the crew to ready independent tasks, review capacity and budget. One serial blocker needs one owner. A reported three-to-five-worker suggestion is a starting hypothesis for a particular host, not a target.
6. Assign bounded scopes, inputs, shared interfaces, owners, independent verifiers, stop conditions and reporting paths. Further delegation inherits the parent's budget and authority; avoid uncontrolled recursion.
7. Choose a coordination mode. An ordinary lead may work a bounded slice and wait on a critical dependency. A dedicated routing lead can keep dispatch/message tools only when the host supports it and the workflow deliberately chooses that restriction. Preserve required inspection and verification by assigning them to suitable workers.
8. Keep long work asynchronous when it improves responsiveness. Use bounded waits and recovery for abandoned claims. Route mechanically when the correct owner is known; do not spend model calls negotiating a deterministic rule.
9. Verify each result and the combined artifact. A worker report includes conclusion, candidate identity, actual check and evidence location; the report itself is not acceptance.
10. Measure accepted work per elapsed time and total cost, including idle time, failures, duplication, rework and human review. Shrink or stop when marginal benefit disappears or the checker becomes the bottleneck.

## Evidence

Provide dependency/assignment state, budget use, independent and combined checks, remaining blockers and final stop reason. Distinguish elapsed speedup from compute efficiency.

Do not send private artifacts to another provider without applicable authority. More agents or cross-model agreement cannot establish correctness.

## References

- [Coordination modes](references/lead-and-workers.md) for optional dedicated leads and recoverable handoffs.
- [Worker economics](references/worker-economics.md) for critical-path examples.
- [Provenance](references/provenance.md) for source and empirical limits.

Use invariants-and-concurrency for contention, test-integrity for checker confidence and product-value-research for measured outcomes.
