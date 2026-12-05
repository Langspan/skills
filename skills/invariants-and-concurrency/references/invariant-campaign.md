# Discover implicit invariants; prove them or find counterexamples

Treat the request as executable investigation across the requested system. Construct and run suitable proofs or models, seek counterexamples and repair confirmed defects within existing authority. A property list or diagram is a starting artifact, not the result. Preserve the ambition while stating the limits of discovery and proof.

## Map the obligations

Start from requirements, public contracts, state transitions, database constraints, ownership, authorization, resource lifetimes, retries, crash recovery and incidents. Trace actors, durable effects, acknowledgments, clocks, deadlines and trust boundaries. Inspect assumptions encoded in callers, comments, assertions and recovery paths; implementation behavior can be the defect.

Maintain a coverage map by subsystem and boundary. For each candidate invariant, record its source, precise statement, constrained code locations, assumptions, verification method, artifact identity, outcome and remaining correspondence gap. Look for contradictory requirements before proving an invented resolution.

Separate safety, functional correctness, consistency, eventual progress and starvation freedom. State input, scheduling, delivery, failure, clock and availability assumptions. For asynchronous progress, name the durable pending state, owner, wake-up mechanism, retry policy and observable terminal outcome. Reconcile unknown durable effects before treating a retry as safe, including replay under a verified idempotency contract where applicable.

## Execute the strongest suitable method

1. Choose existing tools appropriate to the claim: proof obligations, a transition model, bounded model checking, deterministic schedules or fault injection. Verify tool/runtime availability and record actual commands and versions; reading a skill does not install a prover.
2. Model the decisions that matter, including competing actors, duplicated/reordered delivery, expiry, lost acknowledgment, cancellation, crashes, moving bases and recovery where relevant. Keep irrelevant detail out without abstracting away the suspected failure.
3. Connect model states and transitions to implementation decisions, including authoritative effect points, persistence and retry identity. Record any unmodeled adapter, storage, clock or cancellation behavior. A proof over an abstraction does not automatically establish the running implementation.
4. Execute the artifact. Check that preconditions and meaningful transitions are reachable. Seek a shortest counterexample; preserve the tool output and reproduce the trace against the implementation where feasible.
5. Classify the finding: a false proposed invariant, a model error, a specification conflict or an implementation defect. Correct the model or implementation from evidence and rerun; retain rejected formulations and why they failed. Do not weaken an intended invariant merely to pass.
6. For liveness, establish eventual completion under stated assumptions with a suitable argument or exploration. A reachable successful trace, absence of forbidden states or a heartbeat does not prove all eligible operations eventually progress. Check recovery after the interruptions covered by the claim.
7. Change technique when exploration stalls: shrink to a decisive subsystem, derive an inductive invariant, alter the abstraction or inspect a controlled schedule. Keep the full coverage map and deferred obligations; do not quietly narrow the original claim.

Retain counterexamples as regressions at the level where they occur. When a tool or specification is missing, state that limitation and continue independent obligations within the user's budget and actual resource limits.

## Report exactly what is established

| Outcome | Permitted claim |
| --- | --- |
| Proof completed | Property proved for the artifact under listed assumptions; state implementation correspondence |
| Exhaustive bounded exploration | All represented executions checked within the stated actors, state/depth and fault bounds |
| Counterexample found | Property refuted for this model/history; distinguish reproduced implementation defects |
| Sampled execution | These tests or schedules passed or failed; no exhaustive or formal proof claim |
| Unresolved | Missing specification/tool, unfinished argument, state explosion or unverified correspondence |

Deliver executable proof/model artifacts, source identities, tool versions and commands, properties and assumptions, explored bounds, counterexamples, repairs and authorized delivery evidence. Bind results to the final candidate and rerun affected obligations after changes.

If the literal goal remains unmet, report the strongest validated results, uncovered boundaries, unresolved obligations, failed methods and next discriminating approach. A complete inventory only covers what was discovered; it cannot establish that no undiscovered invariant exists. Preserve this limit even when every listed property has been proved.

Source: Engineering Brain, supplied `03-02-Agent-Briefs-and-Worked-Cases.md`, “Campaign 4 — Find the implicit invariants; prove them or break them,” and `02-01-Engineering-Methods.md`, sections 4, 6 and 7, read 5 December 2026. This is a method for producing evidence, not a claim that a system has already been proved correct.
