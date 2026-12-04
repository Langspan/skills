# Review what the caller can safely forget

## A report must leave decisions responsive

A long report can block the owner of live decisions. Giving a worker mutable storage spreads authority; returning raw rows makes callers reconstruct snapshot rules.

A narrow read-only report operation can own its snapshot and bounded waiting while the decision owner retains mutation authority. Keep calculation policy independent of presentation.

This illustrates:

- **Single responsibility:** group behavior by the reason it changes.
- **Cohesion:** keep a report's window, snapshot and counts coherent.
- **Interface segregation:** grant the reader the capability it needs.
- **Information hiding:** keep schema, transaction ordering and connection flags out of callers.
- **Dependency inversion:** supply time and effects at explicit boundaries around domain rules.
- **Module depth:** judge what one operation lets its caller take for granted, not the number of files.

Use two checks. Attempt a write through the real reader and require refusal; hold a report open and verify the decision path still progresses within the stated bound. Read-only access alone proves no latency guarantee.

## Aggregate status and individual lifecycle differ

An active list and a closed count cannot establish whether one specific operation under one owner completed, expired or was never admitted. Sketch results for active, completed and unknown identities.

A typed exact lookup or authoritative event query can preserve this distinction. If history is incomplete, the result must retain that uncertainty. Independently inferred disposition in each adapter creates contradictory rule owners.

## Structural checks have limits

Inspect actual dependency metadata across targets, kinds, aliases and optional features. A parser that looks only at two manifest sections can miss a forbidden edge.

A structural check can reject an outward dependency without proving domain purity. Complement it with a caller example and a second-change question: if retention changes, which callers must learn the storage representation? If only formatting changes, why would the domain rule change?

Historical evidence: [LangSpan design decisions and controls](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/software-architecture/references/design-decisions.md). Its module names and commands are examples, not required structure for another product.
