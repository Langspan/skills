---
name: rust-engineering
description: "Choose Rust types, ownership, borrowing, error boundaries and resource lifetimes. Use when designing a Rust API, moving work across a task or persistence boundary, handling cancellation or retries, or changing externally visible errors."
---

# Rust engineering

## Establish the contract

Read the target repository's instructions, adapter if present, locked toolchain, lints and public API conventions. Reuse its current check commands and error types. This skill grants no additional permissions or dependency budget.

Pick a real caller that must distinguish two outcomes. Record how it observes each on the base revision. For each acquired resource, identify who owns cleanup after an early return, interruption or lost reply.

Use the smallest verification that resolves the change's material risk while retaining required gates. Reserve process, storage and schedule experiments for behavior that depends on those boundaries.

## Method

1. Choose ownership from the operation. Borrow a path or slice for a synchronous read; move owned data into a persisted event or spawned task. Extract only what a task needs before spawning. Explain a broad clone with measured cost or necessary isolation.
2. Parse untrusted values at the adapter. Use enum variants for outcomes callers must handle differently and a newtype when swapping two primitive values would produce a valid but wrong operation. Preserve existing wire tags and persisted values.
3. Keep valid empty, unknown and failed observations distinct. Propagate the cause with enough context for the caller's recovery. Check that using `?` still performs the required cleanup and retains the error code and retry identity.
4. Trace successful completion, interruption and failure through every resource owner. Name who releases a lock, cancels or joins work, acknowledges a durable write, and restores terminal state. Use explicit fallible completion when the caller must know that flushing or committing succeeded.
5. Inspect cancellation at each await point. In `tokio::select!`, losing branch futures are dropped; effects already performed can remain, and externally owned state can survive. Determine what partially completed work is lost, retained or retried and use the actual API's cancellation contract. Dropping a join handle is not necessarily cancellation of its task.
6. Preserve identity across retry after a lost acknowledgment. A successful mutation can precede an unsuccessful reply. Reconcile unknown outcome through authoritative state, a receipt or replay under a verified idempotency contract; do not turn a failed lookup into absence or replay with a fresh identity. Check duplicates, missing legacy fields and conflicting present fields independently.
7. Build the actual affected targets and exercise the native consumers. Passing a pure core test does not establish that a formatter compiles or that a hook's lifecycle assertion remains sound.

## Evidence

Report the API/ownership choice, protected behavior, relevant successful and adverse cases, source revision or digest, commands, results and untested platforms. Inspect enabled dependency features with the project's normal tools; additional crates follow its dependency policy.

Revisit the design when a caller must infer a private representation or reconstruct a domain decision. Seek a decision only for an unresolved contract, authority or budget change; continue already authorized implementation.

## References

- [Boundary examples](references/boundaries.md) for resource ownership, errors and retries.
- [Source review](references/sources.md) for dated external guidance and adoption limits.
- [Provenance](references/provenance.md) for the original LangSpan skill and adaptation.

Use behavioral-equivalence when the objective is preserving a port's behavior, and software-architecture when deciding who owns the rule.
