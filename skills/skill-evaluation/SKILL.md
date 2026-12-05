---
name: skill-evaluation
description: Test whether a skill, rule, model setting or harness change improves accepted outcomes at a reasonable cost. Use before promoting guidance, comparing agent setups, or interpreting green benchmarks; qualify the oracle and runner, compare matched conditions, retain failures and report uncertainty.
---

# Evaluate guidance and harnesses

Treat a skill as a testable intervention. Distinguish discovery, changed behavior, artifact correctness, completed delivery and product value.

## Choose the claim

- **Structural:** validate metadata, links and packaging. These checks establish no actual host discovery, task behavior or efficacy.
- **Behavioral:** observe whether a pinned skill and host handle a realistic scenario against independent acceptance. A fresh-context smoke check supports only the observed cases.
- **Comparative:** estimate whether guidance improves accepted outcomes, elapsed delivery or intervention cost against matched conditions. Use the controlled protocol below before making an efficacy claim.

Do not require a comparative study for a routine wording correction. Preserve existing gates and choose the least costly evaluation that addresses the changed behavior.

## Build realistic scenarios

1. Start with a real task or faithful reconstruction: user request, repository/base, raw diff, failing input, logs or other decision-relevant artifacts. Define acceptance and critical failures before running the candidate. Include a positive case and a nearby case where the guidance should not trigger or should remain lightweight.
2. Use a fresh conversation and isolated workspace per attempt. Give the minimum task-local context and available tools. Ask the agent to do the task; do not ask it to explain how it would pass an evaluation. For routing cases expose normal discovery metadata rather than forcing the skill's invocation.
3. Keep the diagnosis, intended fix, expected answer, hidden rubric and previous participant outputs out of the solving context. Give the evaluator the independent requirement and raw results. Protect the reference from candidate edits and blind the evaluator to the arm where practical; a second model's agreement alone is not independent verification.
4. Pin task/base/skill contents and record model, host, permissions, tools, dependencies and cache condition where available. Retain full output, tool evidence, actual questions, elapsed time and all failed or incomplete attempts. Distinguish a scenario proposed in a file from a scenario actually run.

## Compare outcomes

1. Predeclare the specific failure, task population, independent oracle, outcomes, budgets, stop rules and decision-relevant effect. Keep acceptance unchanged across arms; changing the rubric versions the experiment.
2. Qualify the full harness: known-good candidate, known-bad candidate that fails for the intended reason, boundary/unknown case, runner termination, failure propagation, relevant native consumer checks and complete accounting. Blocked sockets or inaccessible dependencies are infrastructure results.
3. Run A/A repeats to estimate ordinary variation. Then randomize matched A/B blocks with fresh workspaces and conversations. Keep tasks, budgets and verification identical; change one intervention at a time. Record identities that cannot be pinned and recheck transfer after a model or harness change.
4. Measure use separately from outcome: skill selected, relevant action before editing, artifact delivered, native caller behavior, clean termination and accepted end-to-end result. Resolve ambiguous heuristics against raw traces. Grade actual artifacts and effects, not a participant's claim that it completed the work.
5. Keep every launched attempt in the denominator. Record failures, timeouts, incomplete meters, tool calls, cache categories, cost, latency, human intervention and rework. Missing usage is unknown, not zero. Apply the declared stop rule equally.
6. Diagnose before generalizing. A ceiling test cannot demonstrate a correctness gain; a broken grader cannot demonstrate treatment loss. Version protocol changes prospectively; preserve old scores and do not pool incompatible protocols.
7. Promote, narrow, revise or retire the guidance according to the supported scope. Require a decision-relevant effect beyond observed noise. Confirm promising results on held-out representative tasks; a small pilot supports a bounded next experiment, not a universal recommendation.

## Evidence and stop conditions

Return the claim type, protocol/version, exact artifacts, all attempts, applicable controls, outcomes by task and arm, accounting coverage, observed effect and limits. Read [the protocol checklist](references/protocol.md) for a comparative study. For a smoke check, report the actual scenarios and observations without implying an unrun baseline or effect.

Stop comparisons when the oracle, runner, isolation, required environment or accounting is unqualified. Repair that layer without changing previous scores. Continue useful offline analysis within the existing budget.

Call schema/link checks structural validation. Example files, reviewer scores and plausible prose do not establish effectiveness. Reserve behavioral claims for observed runs and causal efficacy claims for an adequate controlled comparison with independent acceptance.
