---
name: delivery-engineering
description: "Improve the path from a proposed change to a verified release while preserving assurance. Use when speeding CI/CD, diagnosing queue or build delays, integrating parallel work, or making delivery recovery and release evidence reliable."
---

# Delivery engineering

Reduce elapsed delivery and human rescues through the requested destination. Separate useful work, waiting, coordination and release delay; preserve failed attempts.

For an advisory request, return the measured bottleneck, recommendation, tradeoff and an executing-agent brief. When repair or delivery is authorized, implement and carry it through the authorized path. A green build or open PR is an intermediate state when the user asked to ship.

## Protect delivery assurance

Read the target repository's current integration, CI, branch, release and rollback rules and existing owner decisions. Resolve actual commands from its instructions or adapter. Preserve required checks, review, evidence for the exact integrated candidate and the documented response to a failing integration branch.

Carry existing authorization forward without repeated permission requests. A workflow optimization does not authorize weakening protected checks or bypassing a queue. Retrieve facts before asking for a missing consequential decision, and prepare that decision concretely.

## Method

1. Define the authorized destination, preserved contracts, timing boundary and acceptance before changing the candidate. Recover existing issues and decisions instead of opening duplicate work.
2. Instrument arrival, queue wait, fetch/combine, build, tests, retries, review, landing, promotion, publication and availability as applicable. Measure time after the last required prerequisite separately from gate time. Distinguish wall time from cumulative compute or labor, and warm from cold execution.
3. Include abandoned, failed, canceled, still-waiting and retried candidates in the declared cohort. Retain manual interventions and distinguish required approvals from prompts or repairs needed to keep progress alive.
4. Inspect actual job timings, locks, queue state and process logs. Compare the running binary or control-plane version with the inspected source before attributing a historical failure or retrying a supposed fix. Find the first transition without an effective owner, wake-up or useful next action.
5. Remove unnecessary work and simplify the failing boundary before increasing concurrency. Compare a focused repair with a control-loop replacement when special cases obscure state ownership. Preserve the integrated-candidate check when batching or speculating; refresh affected evidence after a relevant base change.
6. For stateful queue or follower changes, exercise relevant progress and refusal paths: contention, bounded waits, cancellation, dead holders, restart, duplicate delivery, moving heads and ambiguous remote acknowledgments. State scheduling and availability assumptions. Reconcile unknown effects before retrying; never treat unknown state as permission to merge.
7. Confirm required verification still exercises the same meaningful coverage. Inspect selected cases, changed assertions, filtering, retries and shard counts. Add checks for a concrete remaining risk and stop optional verification when that risk is resolved.
8. Trace accepted content through landing and promotion into the requested release and availability evidence. Keep content/tree mappings when squash or rebase changes commit identity. Check publication, provenance, install/smoke behavior and withdrawal as required by the artifact and scope.

## Own asynchronous progress

Require an actual owner, durable state reference, wake-up mechanism, retry reason and bound, and visible completion or terminal refusal. Verify the deployed mechanism; the skill installs no scheduler. A session cron is not a durable supervisor. Record useful transitions separately from heartbeats, and make exhaustion explain what stopped, who owns recovery and what can resume it. Do not rerun a full gate when it cannot change the refusal.

For the first promotion-progress repair, demonstrate multiple genuine eligible successes under a declared observation window. Keep every attempt, retry, cancellation, stall and intervention, including earlier failed windows after a new repair. Keep controlled fault evidence separate from live episodes. If traffic is insufficient, report **live validation pending** with the observed count and actual continuation owner; never manufacture changes or infer a reliability rate from a tiny sample. Choose the window from current task acceptance rather than making a historical example a universal quota.

## Evidence

Report comparable end-to-end and stage durations, sample counts, all attempts and interventions, verification coverage, installed versions, candidate/promotion/release identity and unresolved waits. State implemented, validated, landed, promoted, released and available separately. A change count, PR count or number of agents is not accepted throughput.

Use performance-engineering for profiling and invariants-and-concurrency for queue semantics. Stop optional optimization once the goal and required gates are satisfied. Reassess a stage that cannot shrink without changing assurance.

## References

- [Promotion progress and recovery](references/promotion-progress.md) for a concrete diagnosis, recovery matrix and repeated-live-observation contract.
- [Provenance](references/provenance.md) for original methods and their LangSpan context.
