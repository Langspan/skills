---
name: regression-elimination
description: "Turn observed and historical defects into durable regression checks. Use when mining bugs, reverts, incidents or CI failures, fixing flaky tests, turning every historical bug into a property test, or preventing a defect class from recurring."
---

# Regression elimination

Count a regression as covered when its check rejects the defective behavior for the right reason and accepts the fix.

## Establish the inventory

Read the target project's testing policy and resolve actual tools from its instructions or adapter. Declare the historical range, incident population or defect set. Keep existing acceptance checks unless a separately justified contract change requires updating them.

## Method

1. Mine issues, fix commits, reverts, incident records and failed CI in the declared range. Include abandoned and unreproduced cases.
2. Record defective revision, symptom, expected behavior, reproducer, impact and source. Group root causes without losing individual examples.
3. Reproduce on the defective revision in an isolated worktree, or inject an equivalent fault into a disposable current copy. Verify the mutation actually took effect.
4. Write a check at the level that reaches the failure. Observe it fail for the matching reason, then pass after the correction. Re-run the original unshrunk case.
5. Generalize with generated inputs or schedules when the class warrants it. Derive the property from intended behavior, an independent model or a meaningful metamorphic relation. Keep the historical example as an anchor. Idempotence, round trips and invariants answer different questions; choose one that detects this defect rather than merely asserting “does not crash.”
6. Inspect vacuous properties, over-restrictive input filters and surviving mutations. Before declaring a mutant equivalent, check reachability, type constraints, result use and whether an observation could distinguish it.
7. For intermittent failures, retain failing runs and isolate nondeterminism in clocks, order, shared state or environment. A retry can expose frequency but cannot repair the cause.
8. Preserve minimized counterexamples, seeds, schedules and actual case counts. Assign every inventory item a status: covered, not reproducible with attempts recorded, out of scope with reason, or unresolved.

## Evidence

Provide the inventory, matching red/green observations, guarded behavior, generated-case bounds and meaningful negative controls. Report missing reproduction or environment access honestly.

Continue with independent defects when one cannot reproduce. Ask for a decision only if expected behavior is unresolved. If no test level can observe the failure, record that architectural limitation and use software-architecture to design an appropriate seam.

## References

- [Provenance](references/provenance.md) for source and adaptation.
- [Every-bug campaign](references/every-bug-campaign.md) when the request covers the full defect history; account for each bug and demonstrate each property reaches its failure.

Use defect-diagnosis to establish the cause and invariants-and-concurrency for timing, retry and multi-actor failures.
