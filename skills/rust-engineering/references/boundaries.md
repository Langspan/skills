# Rust boundary decisions

## Tasks and child processes

Extract the small owned input a task needs rather than extending a broad borrow or cloning an entire state. Determine who owns completion, cancellation and cleanup after dispatch.

A Tokio join handle and its task have separate lifetimes. The linked Tokio documentation states that dropping a handle detaches the task, and abort cannot interrupt an already running blocking closure. Put a required deadline on cancellable I/O or an observed cooperative shutdown path. Confirm the exact behavior in the checkout's installed version.

For child processes, account for pipe backpressure, bounded reads, timeout, kill and wait, including initialization errors. Distinguish a successful empty listing from a failed or killed listing.

## Cancellation and drop

For a select branch, identify state inside the dropped future, state owned elsewhere and effects already committed. Cancellation safety is operation-specific. Preserve retry identity and prevent partial work from silently disappearing or repeating.

Rust struct fields drop in declaration order. Use that fact deliberately where guards or dependent resources require ordering; do not rely on a destructor to report fallible durable completion.

## Wire and persistence

Separate transport failure, join failure, application refusal, absent record and decoding failure. Preserve machine-readable shape and request identity when adding human-readable context.

A receipt query that fails is not equivalent to no receipt: treating both as absence can replay an already completed effect. Test an interrupted write, reopen a disposable database and check both state and receipt.

## Terminal ownership

Track raw mode, alternate screen and input ownership through partial initialization, normal exit, error, interrupt and disconnect. A widget rendering test cannot prove native cleanup.

## Types and dependencies

A newtype can keep durations and timestamps distinct, while retaining an existing serialized representation. Check units, bounds and wire compatibility. Multiple wrappers that accept any value can add conversions without enforcing an invariant.

Use the repository's platform ports and safety policy. Inspect enabled features, transitive effects, advisories, license and replacement cost before adding a dependency.

## Primary and historical references

- [Rust API type-safety guidelines](https://rust-lang.github.io/api-guidelines/type-safety.html).
- [Tokio JoinHandle](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html), [task cancellation](https://docs.rs/tokio/latest/tokio/task/) and [select cancellation safety](https://docs.rs/tokio/latest/tokio/macro.select.html), checked 4 December 2026; use documentation matching the target's locked version.
- [Rust destructors](https://doc.rust-lang.org/reference/destructors.html).
- [SQLite transactions](https://sqlite.org/lang_transaction.html).
- [Original LangSpan boundary examples](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/rust-engineering/references/boundaries.md).
