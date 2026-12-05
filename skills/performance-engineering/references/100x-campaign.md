# Execute a 100× performance campaign

Treat “make this 100× faster” as a literal execution target. Preserve the requested scope and required behavior. Continue through the authorized delivery boundary; a plan, first speedup or open PR is intermediate when delivery is requested. Honor the user's budget and actual resource limits without inventing a deadline or downgrading the target.

## Freeze the experiment before editing

Record the baseline revision, environment, commands, build mode, workload population, units, stopwatch boundaries and successful work count. Keep raw observations, failures and timeouts. Separate cold and warm runs. Preserve the behavior oracle and baseline outside the candidate's editable expectations.

Define what 100× means for the chosen metric. For elapsed time on the same completed work, compare baseline duration divided by candidate duration. A component benchmark cannot replace an end-to-end target. Include initialization, queues, locks, retries, integration and publication when they fall inside the user's wait; report cumulative compute separately from elapsed time.

## Remove the dominant work

1. Profile the whole path and list competing causes with a cheap observation that could refute each. Inspect raw traces, allocation/I/O data, query plans and wait states rather than optimizing the most visible code.
2. Estimate how much the proposed change could improve the full path. If a component accounts for fraction `f` of elapsed time, eliminating only that component cannot exceed `1 / (1 - f)` speedup under the same workload and other costs. Use that limit to select the next hypothesis, not to declare the entire goal impossible.
3. Challenge work and architecture: repeated computation, serialization, round trips, copying, contention, redundant state, unsuitable algorithms or unnecessary coordination. Preserve the assurance supplied by any gate whose execution changes.
4. State a falsifiable hypothesis, make an interpretable change, repeat the comparable workload and independent behavior checks, then keep or revert. Record every trial, including failed, slow, timed-out and discarded candidates.
5. On a plateau, test a materially different explanation or method: eliminate a stage, change the algorithm, batch, index, compute incrementally or parallelize independent work. Continue while justified approaches and resources remain. Difficulty alone is not a handoff condition.

Keep an experiment ledger with hypothesis, candidate identity, command/environment, observations, behavior result and keep/revert decision. A cache, moved computation or narrower workload must not silently change the original measurement boundary.

## Challenge the final result

Compare the same required work in comparable builds and environments. Repeat representative load and the adverse cases affected by the change. Inspect the oracle, work counts and any changed assertions, filters, retries or normalization. Refresh evidence after integration changes the candidate. Report sample counts and spread; do not claim stable tail latency from a handful of runs.

When the path includes delivery, distinguish work, queueing, coordination and release delay. A promotion repair also needs its required genuine unattended episodes and recovery checks; synthetic speed alone does not establish live progress. Retain every eligible attempt and intervention, and mark insufficient live traffic as pending rather than manufacturing changes.

## Complete or expose the remaining gap

Deliver the implementation, baseline/final measurements, preserved behavior evidence, full experiment record, exact candidate and receipt for the authorized destination. Stop optional experiments once the literal target and required gates are satisfied.

If 100× remains unmet, retain the best validated candidate and report its full-path speedup, gap to 100×, measured limiting factor, rejected hypotheses and strongest remaining approach or concrete blocker. Preserve a resumable record of the current experiment, next action and remaining resources. Do not relabel a narrower success as the requested outcome.

Source: Engineering Brain, supplied `02-01-Engineering-Methods.md`, sections 5–6, and `03-02-Agent-Briefs-and-Worked-Cases.md`, “Campaign 1 — Make this 100× faster,” read 5 December 2026. This is execution guidance, not evidence that a particular system can achieve 100×.
