---
name: behavioral-equivalence
description: "Preserve observable behavior through a rewrite, port, refactor, migration or optimization. Use when comparing a new implementation with a frozen reference, narrowing shared responses, or migrating storage, protocols and adapters without unintended contract changes."
---

# Behavioral equivalence

Pin the reference and compare both implementations on the same inputs against the intended contract. The reference can contain the defect; agreement can conceal a shared fault.

## Protect the reference

Read the target repository's supported contracts and resolve its checks from current instructions or an adapter. Record the reference revision and independently specified intended changes. Distinguish required behavior, observed reference behavior and approved repairs before comparing. Preserve acceptance fixtures during implementation; a contract change needs its own explicit reason and expected result.

Inventory outputs, exit codes, errors, refusals, side effects, persistence, identity and compatibility. Classify supported edge cases before deciding which workload is representative.

## Method

1. Characterize the reference with representative real inputs, state histories, native sessions or protocol vectors. Retain outputs and failures before changing the implementation.
2. Run the candidate on the same inputs and histories. Use comparable build modes, configuration, dependencies and environments.
3. Compare externally meaningful behavior. Normalize only fields the contract explicitly permits to vary; never normalize away identity, ordering, error meaning or a missing observation.
4. Classify every divergence as a candidate defect, an approved intended change, unsupported input or unresolved. Keep refused and incomplete cases separate from equal results.
5. Identify code shared by both paths. Add an independent fixture, invariant, specification or other implementation for a consequential shared-fault risk.
6. Map real consumers before narrowing a response. Search beyond capped graphs: dynamically keyed access, macros and test helpers can preserve a hidden dependency.
7. Generate inputs or schedules where the state space warrants it. Keep minimized counterexamples and inspect relevant surviving mutations. Match effort to the supported contract and risk.
8. Build and execute affected native targets on the final candidate. Core correctness does not imply adapter compilation or lifecycle correctness.
9. Keep candidates disposable. Reject or revise a candidate that misses the fixed acceptance boundary. Record supported divergences that cannot be resolved within budget rather than redefining success.
10. When replacement is authorized, exercise migrated consumers on the combined candidate and retire the old path within scope. If only an experiment is requested, report the tested slice and remaining migration obligations; do not call a prototype a completed replacement.

## Evidence

Provide reference/candidate identities, corpus and environment, equal/refused/different/incomplete counts, divergence classifications, unchanged acceptance evidence, consumer coverage and limits.

A proportionate port can leave unsupported exotic inputs out of scope when that boundary is documented. Supported behavior does not become optional because it is inconvenient to reproduce.

## References

- [Consumer contract example](references/lease-consumers.md) for identity, owner and lifecycle disposition.
- [Provenance](references/provenance.md) for the historical source.

Use test-integrity for oracle changes and software-architecture for the owner of a preserved distinction.
