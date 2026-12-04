# Evaluation protocol

Before the first scored run record:

- Question and the decision the result supports.
- Representative tasks and consumers, including negative-trigger cases.
- Immutable task/base/skill/harness identities and independent acceptance contract.
- A/A repeats, randomization unit, A/B order, sample-size rationale and budget.
- Known-good, known-bad and ambiguous-input controls.
- Environment prerequisites, permissions, process cleanup and interruption accounting.
- Artifact correctness, submission completion, workflow outcome and human effort separately.
- Missing-data policy, stop condition, protocol-change rule and every launched attempt.

Use one JSON record per attempt with protocol, task, arm, attempt, status, artifact_accepted, delivery_accepted, elapsed_seconds, tokens, cost_usd, accounting_complete and raw artifact references. Use null for unavailable values. Preserve cache categories and provider billing semantics when available.

The repository summary tool reports descriptive totals. It cannot infer causality, impute missing cost, establish significance or certify a grader.

## Historical source lessons

[LangSpan PR 1136](https://github.com/Langspan/LangSpan.dev/pull/1136) found that focused core checks could pass while lifecycle consumers remained wrong. [PR 1137](https://github.com/Langspan/LangSpan.dev/pull/1137) exposed runner and proxy limitations in a consumer-cue pilot. These motivate qualification; they do not establish that skills generally help or hurt. Read current repository conclusions before reusing numbers.

The supplied archive includes harness comparisons (December 3), skill ablation (November 27), design comparisons (October 24), reasoning settings (October 19) and domain benchmarks. Their rankings and prices are not current configuration defaults.
