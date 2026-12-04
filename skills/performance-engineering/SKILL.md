---
name: performance-engineering
description: "Improve latency, throughput, CPU, memory, I/O or cost without losing required behavior. Use when profiling a bottleneck, speeding a command or service, cutting agent token cost, or pursuing a measurable stretch target."
---

# Performance engineering

Measure the original workload before editing and repeat it on the final candidate with behavior checks.

## Establish the experiment

Read current project instructions and the relevant adapter. Resolve benchmarks, build mode and test commands from that repository. Name the user-visible path, supported behavior and hard constraints such as durability, authorization and refusal semantics.

Record baseline source identity, workload, hardware, sample count and units. Protect the independent acceptance boundary; a faster wrong result does not qualify.

## Method

1. State the target: latency distribution, end-to-end duration, throughput, allocation, CPU, memory or cost. For a stretch goal, name the assumed limit it challenges.
2. Measure the baseline with raw observations retained, including errors, timeouts and work counts. Interleave comparable baseline/candidate runs where possible. Separate warm and cold conditions.
3. Profile the whole path: CPU, allocation, parsing, subprocesses, filesystem/network, query plans, locks, queues and human waits. Locate the dominant cost before optimizing.
4. Challenge work that need not happen: repeated parsing, reconnection, polling, a round trip, serialization or unnecessary copying. Architectural removal can exceed local tuning.
5. Write competing explanations and the measurement that could refute each. Make one interpretable change, rerun the workload and acceptance checks, then keep or revert.
6. Retain an experiment record with hypothesis, source identity, command, metrics, failures and decision for every attempted change.
7. Escape a plateau with a justified change such as batching, indexing, incremental computation or parallel independent work. Preserve the original contract and distinguish changed assumptions.
8. Repeat the final experiment under representative load and adverse conditions. Choose enough samples to characterize noise; a few interleaved runs are a diagnostic minimum, not statistical proof.
9. Seek an independent challenge of the workload, oracle, build comparability and physical plausibility before making a material performance claim.

## Before reporting

Check that both sides did the same work, errors were counted, build modes match, denominators stayed fixed, the result reproduces within stated variance, and the improvement matters end to end. Report median/range or relevant quantiles with sample counts; avoid unstable tail claims from tiny samples.

Include failed and discarded trials. When a denominator or host usage meter is missing, report it as unknown or a lower bound rather than inventing cost.

## References

- [Storage investigation](references/sqlite-store.md) for query cost, transaction ownership and migration truth.
- [Prompt-cache investigation](references/prompt-cache.md) for agent context and cost.
- [Provenance](references/provenance.md) for original methods.

Use behavioral-equivalence for structural rewrites and delivery-engineering for queue-to-release timing. Continue within the authorized budget; seek a decision before changing durability, authority or scope.
