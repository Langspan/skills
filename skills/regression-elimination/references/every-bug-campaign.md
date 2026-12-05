# Turn every historical bug into a property

Implement meaningful property-based regressions for the requested historical defect universe. Preserve the word “every”: a few examples or a count of tests cannot substitute for accounting for all defects. Continue through the authorized delivery boundary.

## Build the defect ledger

Inspect accessible fix commits, issues, reverts, incident records, failed CI and existing regression fixtures. Record the scope and history limits before selecting cases. Follow pagination and provenance where available; inaccessible or missing records remain visible gaps. Group common causes without dropping individual bugs from the ledger.

For each defect, retain:

| Field | Required evidence |
| --- | --- |
| Identity and source | Historical record, defective revision, correction and affected contract |
| Counterexample | Original symptom, input/state/history and independently stated expected behavior |
| Property | Domain rule, independent model, state-machine rule or meaningful metamorphic relation |
| Reachability | Generator and schedule bounds, test level, filters and relevant environment |
| Sensitivity | Matching failure on defective behavior and success on corrected behavior |
| Integration | Executable check, retained seed/example, runtime cost and actual verification path |
| Status | Demonstrated property, unresolved, inaccessible or blocked by an unspecified contract |

Existing code and a fix commit are clues to the requirement, not sufficient oracles. Resolve a material contract ambiguity before asserting a property. Continue independent defects while one is blocked.

## Make each property reach the historical failure

1. Recover a real counterexample and reproduce it at the defective revision in isolation. Preserve the original example even after shrinking it.
2. Derive a property that distinguishes the violated behavior. Generate the state or inputs that reach the fault; use real adapters, processes, storage or controlled schedules if a pure function cannot observe it.
3. Demonstrate red for the matching historical failure and green for the correction. When the old revision cannot run, inject a justified equivalent fault into a disposable current copy, verify it took effect, and label the substitution. Do not report that as a run of the historical revision.
4. Check for vacuous passes: generators that never enter the relevant state, filters that remove bad inputs, assertions that restate the implementation, and “does not crash” checks for a semantic defect. A round trip can conceal two matching mistakes; use an independent rule where that risk matters.
5. Shrink failures and retain seeds, schedules, generator bounds, actual case counts and raw results. Challenge meaningful surviving mutations; distinguish unreachable, truly equivalent and inadequately observed faults before classifying them.
6. Revise the check or change the test level when the first method fails. Keep failed attempts and their causes. Integrate useful properties into the existing verification path without weakening acceptance or making required checks impractical.

A single property may cover several bugs only when each historical counterexample or justified fault is demonstrably rejected. Generated cases supplement those anchors; a large case count alone does not establish history coverage. Retry statistics characterize a flake but do not repair its mechanism.

## Account for the complete request

Continue across the inventory while justified methods and actual resources remain; do not invent an easy subset or arbitrary deadline. If a missing seam prevents observation, identify the smallest needed interface or test facility and implement it when authorized.

Deliver properties, the complete defect-to-property ledger, red/green evidence, preserved examples, generator/schedule bounds, runtime cost, candidate identity and authorized delivery receipt. Distinguish implementation from checks actually executed.

Claim “every bug” only for a declared historical universe with every required defect demonstrated. Accounted-for unresolved items are gaps, not coverage. Report demonstrated/total counts, inaccessible history, failed approaches and the next concrete action for each remaining class.

Source: Engineering Brain, supplied `03-02-Agent-Briefs-and-Worked-Cases.md`, “Campaign 3 — Turn every bug we have fixed into a property test,” read 5 December 2026. The ledger supports coverage claims for its declared universe, not completeness of unknown history.
