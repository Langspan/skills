# Earn the scope of an architectural replacement

Evaluate a rebuild seriously without assuming it wins. A request to consider rebuilding authorizes relevant investigation and preparation; implement a representative experiment when that work is authorized. Carry an authorized migration through caller cutover and removal of the superseded path. Do not expand an architecture question into a blanket rewrite.

## Make the decisive claim falsifiable

Inspect the current dependency graph, module boundaries, state/rule ownership, representative change history, recurring defects, critical-path profiles, compile/link fan-out, operational traces and supported client/protocol/storage contracts. Separate implementation effort, verification cost, coordination and promotion delay; a new domain architecture may leave the delivery bottleneck intact.

State the structural claim with an observable consequence. For example: a single owner of admission and lifecycle state should let a new terminal state be added without changes to every adapter. Name what evidence would reject that claim.

Compare three options against the same obligations:

| Option | Evidence to seek |
| --- | --- |
| Keep the design | Can one rule/API/check remove the recurring hazard without migration? |
| Targeted replacement | Does one boundary account for the coupling, failure mechanism or measured cost? |
| Broader rebuild | Do cross-cutting limits persist across representative slices, and does the alternative remove them? |

Judge change effort, concepts/state removed, supported behavior, full-path performance, recovery and integration cost. Include migration, compatibility, dual operation and deletion obligations. Fast code generation or an attractive diagram is insufficient evidence of a cheaper working system.

## Test a representative slice

1. Choose the smallest slice that could falsify the decisive claim. Include a real caller, the owning decision, durable effects and the relevant failure/recovery path. Avoid a toy that omits the hard contract.
2. Pin the baseline and independent acceptance corpus before editing. Separate intended requirements, observed behavior and required repairs; a defect in the old implementation does not become a contract.
3. Implement the alternative in an isolated, reversible workspace or behind a clear boundary when authorized. Preserve formats, identity, authority, failure distinctions and externally relied-on behavior.
4. Exercise the same meaningful inputs and histories. Demonstrate that the comparison rejects a relevant known bad candidate. Record divergence, missing cases, resource cost and changes needed by actual consumers.
5. Attempt the realistic future change used to motivate the architecture. Measure which owners and callers must change; include integration work instead of comparing a finished system with an incomplete prototype.
6. Keep or reject the hypothesis from the evidence. Retain failed alternatives. If evidence is local, recommend the demonstrated boundary; investigate additional representative slices before generalizing to the entire codebase.

Use the existing repository's mechanisms and preserve useful rationale. Another team's choices about comments, timers, APIs or file size do not establish a universal design rule.

## Complete the requested boundary

For an evaluation, deliver the working experiment if authorized, comparison evidence, rejected approaches, migration obligations and a recommendation among the three options. Name precisely what remains untested and which fact would change the recommendation.

For an authorized replacement, migrate the actual callers, qualify data migration and recovery where relevant, remove the old implementation and retire obsolete flags, adapters and rules. Verify the exact integrated candidate. Required compatibility remains a counted obligation; an unfinished cutover remains work rather than a completed simplification.

Report implemented, validated, landed, released and available separately according to the user's requested destination. A successful slice supports that slice; it does not authorize a broader migration or establish production availability.

Source: Engineering Brain, supplied `03-02-Agent-Briefs-and-Worked-Cases.md`, “Rebuild LangSpan: make the architectural claim testable,” and `02-01-Engineering-Methods.md`, sections 1, 3 and 6, read 5 December 2026. The example illustrates a discriminating experiment rather than a predetermined recommendation to rebuild.
