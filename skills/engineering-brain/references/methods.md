# Choose the experiment, then the deliverable

These are fallback procedures when a specialist is unavailable. Use current project contracts and actual tools; the procedure is not evidence that the tools exist.

## Diagnose a failure

Reproduce the original symptom at a known candidate and environment. Distinguish plausible causes with predictions: an action was never requested, a tool returned an unknown outcome, ownership was lost, or a running process stopped advancing. Choose the cheapest probe that separates them. A passing retry is evidence of intermittency, not a repair.

Correct the mechanism at its owner. Verify the original failure and valid neighboring behavior. If another failure remains, preserve it and change hypotheses. Deliver the authorized fix with candidate-bound evidence and unresolved limits.

## Improve performance

Define the user-visible stopwatch, workload and target. Record raw baseline runs, failures, cold/warm conditions and machine load. Include waiting, queues, coordination, retries and release delay when they are inside the user's wait.

Profile before tuning. Remove unnecessary work, then test alternative algorithms, data structures, caching or parallelism while preserving required behavior. Interleave comparable runs where possible. Include cache misses, memory and changed workload costs. A faster local check does not establish faster delivery. Tiny samples do not establish stable tail latency.

For 100x, retain that target and the same denominator. Report the validated factor and remaining limiting work if it remains unmet. Do not move work outside the stopwatch or weaken checks.

## Simplify or replace architecture

Map rules to their owners, callers and stored state. Compare the current design, a targeted replacement and a broader rebuild against the same contracts. Choose a representative slice containing a real caller, persistence or effects, and meaningful failure handling.

Implement an isolated experiment when authorized, rather than stopping at a diagram. Measure change effort, concepts removed, performance, recovery and migration cost. A local success supports a local replacement; broader claims need broader evidence.

Migrate one complete boundary: establish the supported operation, prevent new bypasses, move callers, verify meaningful failure paths, remove the old implementation and enforce the boundary. Temporary side-by-side implementations need a cutover and deletion condition. A new feature may have no old path to remove.

For “delete half,” freeze what is counted. Do not hide moved code, drop behavior, delete tests or confuse formatting with simplification. Continue removing unnecessary categories while the supported contracts hold.

## Convert defect history into properties

Inventory the available defect corpus: issue, failing revision/input, fix and expected behavior. Report missing history. Group by mechanism without losing individual coverage.

Derive properties from the requirement, not the candidate's output. Generate relevant sequences and boundaries; retain useful example regressions. Show that the check rejects an actual prior defect or a meaningful mutation and accepts valid behavior. Do not force every bug into a property if a focused example or native integration check addresses it better. Keep every corpus item covered or explicitly dispositioned.

## Find and verify invariants

Extract candidate rules from requirements, transactions, ownership changes, refusal paths and incidents. Separate safety from progress and state the assumptions for each.

Try to violate the rule with generated inputs, controlled schedules, a state-machine model or a proof appropriate to the question. For each result retain a counterexample or the theorem/bounds, assumptions and implementation mapping. A bounded search is not an unbounded proof, and proving a model does not prove that deployed code implements it.

## Repair delivery

Trace one actual change through submission, integration, checks, promotion and consumer availability. Identify the owner and wake-up for each transition. Measure work, waiting, coordination and release delay separately.

Treat an unknown acknowledgement as unknown, not absent or successful. Reconcile durable evidence before a retry. Exercise interruption, duplicate work and a moving candidate where they affect the failure. Then observe repeated real completions with every intervention retained. Respect the existing run budget and required gates.

## Review evidence

Read the intended behavior and artifacts before the author's conclusion. Check what ran, skipped, changed or failed on the candidate that will actually be used. Inspect edited tests and fixtures for changes in the meaning of success.

Use a known-bad case to challenge a consequential guard. Follow up on a material unresolved risk rather than adding reviewers indefinitely. Another agent agreeing is not an independent oracle.

## Coordinate agents

Find the serial bottleneck and genuinely independent ready work. Give each worker a bounded outcome, current inputs, owned surface, interface assumptions, acceptance and delivery boundary. Keep one integration owner and verify the combined candidate.

Preserve decisions, authority, candidate and evidence at a handoff. Reconcile stale state on resumption. More workers cannot repair missing ownership or create a durable scheduler.

## Assess repository readiness

State the task, concurrency, actual hosts and versions, edit model, authority and delivery destination. Inspect a representative task and its real path before expanding into an audit. Evaluate relevant context, ownership boundaries, execution environment, independent acceptance, integration, recovery, permissions and delivery economics.

Separate a documented rule, an implemented mechanism, exercised behavior and actual operational evidence. Keep unknowns distinct from demonstrated absence, and retain contradictory results. A strong average cannot compensate for a failed critical transition; avoid a universal readiness score.

Give a verdict for the requested mode: demonstrated in scope, suitable for a bounded trial, blocked by an observed defect, or unknown for lack of consequential evidence. A project may support two supervised workers while unattended release remains unproved. Tool installation is not a pass criterion.

Prioritize the smallest repair to an unsafe effect, measured critical-path blocker or recurring intervention. Use the existing tracker. For authorized remediation, preserve the contract, fix the owner of the mechanism, verify the original failure and valid behavior, and finish the requested delivery. Reassess affected claims without restarting the entire audit.
