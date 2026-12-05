---
name: invariants-and-concurrency
description: "State and check safety, liveness, consistency and concurrent behavior. Use for races, deadlocks, starvation, stalled agents, ordering or retry changes, or campaigns to discover all implicit invariants and formally prove them or find counterexamples."
---

# Invariants and concurrency

State what must never happen and what must eventually happen, then seek counterexamples. A finite run establishes only its observed bounds.

## Establish the system

Read the target repository's architecture and authority contracts. Identify actual state owners, effect boundaries and test facilities from current instructions or its adapter. Preserve authority: timing tolerance or progress recovery cannot silently extend an expired grant.

## Method

1. Inventory actors, resources, owners, transitions, clocks, deadlines, durable effects and trust boundaries.
2. Derive each property from a domain requirement or supported contract, with its source and implementation locations. State it as a precondition, postcondition or invariant. Label safety, liveness, starvation freedom or consistency and make environmental assumptions explicit. Existing code can contain the defect; it is not the specification.
3. Name the authoritative point where each operation takes effect. Distinguish derived/stale reads from decisions that require current state.
4. Build adversarial histories: competing requests, duplicate or reordered delivery, retries, lost acknowledgment, stale source, expiry, crash, interruption, moving base and unavailable dependency.
5. Inspect acquisition order and bounded waiting. Draw the wait-for graph for a suspected deadlock. Name timeout, cancellation, cleanup and recovery behavior; retries alone do not remove a cycle.
6. Choose the least expensive useful verification layer: deterministic schedule, property generator, fault injection, real processes/storage, bounded model checking or a formal proof. Use existing tools first; adding a tool follows project policy.
7. Preserve the shortest counterexample and turn it into a regression at the level where it occurs. Confirm that the test distinguishes defective and corrected behavior.
8. Show recovery and progress under the stated assumptions. For asynchronous work, name the owner, durable pending state, wake-up mechanism, retry eligibility and visible terminal outcomes. A heartbeat or reachable success alone does not establish eventual progress for every eligible operation; state the required scheduling and availability assumptions.
9. Report proved, exhaustively checked within bounds, sampled and unobserved properties separately. Identify abstractions between the model and implementation.

## Evidence

Record properties, assumptions, source/model identity, tool/version, explored dimensions and limits, schedules or generated cases, counterexamples and recovery observations. Use deterministic event coordination when possible rather than arbitrary sleeps.

Continue with a different technique when the current one cannot distinguish the suspected behavior, within the authorized budget. Seek a contract decision for changes to authority, consistency or supported semantics.

## References

- [Bounded checking example](references/bounded-check.md) for honest proof scope.
- [Invariant discovery campaign](references/invariant-campaign.md) when asked to find all implicit invariants and prove or refute them; execute proof/model artifacts and track correspondence to implementation.
- [Provenance](references/provenance.md) for the original methodology.

Use behavioral-equivalence for representation changes and regression-elimination for keeping discovered counterexamples.
