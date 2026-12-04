---
name: delivery-engineering
description: "Improve the path from a proposed change to a verified release while preserving assurance. Use when speeding CI/CD, diagnosing queue or build delays, integrating parallel work, or making delivery recovery and release evidence reliable."
---

# Delivery engineering

Measure elapsed delivery through publication, including waiting and failed attempts.

## Protect delivery assurance

Read the target repository's integration, CI, branch, release and rollback rules. Resolve actual commands from its current instructions or adapter. Preserve required checks, review, the evidence for the exact integrated candidate and the documented response to a failing integration branch.

Existing authorization governs implementation. A workflow optimization does not authorize weakening protected checks or bypassing a queue.

## Method

1. Instrument arrival, queue wait, fetch/combine, build, tests, retries, review, landing, promotion and publication. Distinguish wall time from cumulative compute or labor.
2. Separate waiting from computation and warm from cold execution. Include abandoned, failed and retried candidates in the cohort.
3. Find the bottleneck using actual job timings, cache evidence, shard balance and queue records. An apparently fast compiler may be irrelevant when review or admission dominates.
4. Remove unnecessary work and improve balance before increasing concurrency. Consider batching independent changes or speculative runs only while preserving the integrated-candidate check. Discard stale results after a relevant base change.
5. For queue changes, exercise progress, contention, bounded waits, cancellation, dead-holder recovery and moving-base behavior. State fairness assumptions.
6. Confirm that required verification still runs with the same meaningful coverage. Compare selected tests and shard counts, not merely job names or green badges.
7. Trace accepted content through a merge or rewritten promotion into the containing published release. Keep source/tree mappings where a squash changes commit identity.
8. Verify the release path appropriate to the artifact: published status, checksum or provenance, install/smoke behavior and withdrawal when required. Separate implemented, verified, landed and released states.

## Evidence

Report comparable end-to-end and stage durations, sample counts, failed attempts, verification coverage, candidate/promotion/release identity and unresolved waits. A change count, PR count or number of agents is not accepted throughput.

Use performance-engineering for profiling and invariants-and-concurrency for queue semantics. Stop optional optimization once the goal and required gates are satisfied. Reassess a stage that cannot shrink without changing assurance.

## References

- [Provenance](references/provenance.md) for original methods and their LangSpan context.
