---
name: skill-evaluation
description: Test whether a skill, rule, model setting or harness change improves accepted outcomes at a reasonable cost. Use before promoting guidance, comparing agent setups, or interpreting green benchmarks; qualify the oracle and runner, compare matched conditions, retain failures and report uncertainty.
---

# Evaluate guidance and harnesses

Treat a skill as a testable intervention. Distinguish discovery, changed behavior, artifact correctness, completed delivery and product value.

## Method

1. State the specific failure and intended improvement. Predeclare task population, independent oracle, outcomes, budgets, stop rules and decision threshold. Include tasks where the guidance should not trigger.
2. Pin repository revision, skill contents, model identifier, host version, permissions, dependencies, tool schemas and cache condition. Record what cannot be pinned. Recheck transfer claims after a model or harness change.
3. Qualify the full harness before a comparison: known good candidate, known bad candidate, boundary/unknown case, runner termination, failure propagation, native consumer checks and complete accounting. Blocked sockets or inaccessible dependencies are infrastructure results.
4. Run A/A repeats to estimate ordinary variation. Then randomize matched A/B blocks with fresh workspaces and isolated conversations. Keep tasks, budgets and verification identical. Change one intervention at a time; blind artifact review where practical.
5. Keep expected answers, fix hints and treatment-specific cues out of baseline inputs and reviewer context. Protect the reference separately from the agent's writable workspace. A second model's agreement alone is not independent verification.
6. Measure use separately from outcome: skill selected, relevant action before editing, artifact delivered, native caller behavior, clean termination and accepted end-to-end result. Resolve ambiguous heuristics against raw traces.
7. Keep every launched attempt in the denominator. Record failures, timeouts, incomplete meters, tool calls, cache categories, cost, latency, human intervention and rework. Missing usage is unknown, not zero. Apply the declared stop rule equally.
8. Diagnose before generalizing. A ceiling test cannot demonstrate a correctness gain; a broken grader cannot demonstrate treatment loss. Version protocol changes prospectively; preserve old scores and do not pool incompatible protocols.
9. Promote, narrow, revise or retire the guidance. Require a decision-relevant effect beyond observed noise. A small pilot supports a bounded next experiment, not a universal recommendation.

## Evidence and stop conditions

Return protocol/version, exact artifacts, all attempts, qualification controls, outcomes by task and arm, accounting coverage, observed effect and limits. Read [the protocol checklist](references/protocol.md).

Stop comparisons when the oracle, runner, isolation, required environment or accounting is unqualified. Repair that layer without changing previous scores. Continue useful offline analysis within the existing budget.

Call schema/link checks structural validation. Reserve behavioral and efficacy claims for separately observed evidence.
