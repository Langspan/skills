# Report a bounded check honestly

Before running a model, identify the implementation property, modeled actors and operations, and the abstraction between model and real system.

Record:

- source and model identities, tool version and invocation;
- exploration depth, number of actors/resources and state bounds;
- transition assumptions, clock/deadline representation and fault model;
- visited states or schedules and reduction strategy where reported;
- a shortest failing trace and its implementation reproducer;
- what remains outside the model.

An exhaustive pass within finite bounds leaves longer histories and unmodeled transitions open. A progress claim may also require fairness: an eligible waiter is eventually scheduled. That assumption does not follow from a safety pass.

A proof of an extracted predicate applies to that predicate under its preconditions. Show that the implementation preserves the extraction and assumptions before extending the claim.

Historical examples: LangSpan's [interface hold model](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/crates/langspan-core/tests/interface_hold_model.rs) and [bounded predicate record](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/docs/evidence/hot-path/kani/README.md). Their commands and dimensions belong to that snapshot, not automatically to another checkout.
