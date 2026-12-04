# Evaluate guidance rather than its appearance

A skill can be discoverable, well-written and ineffective on a particular task. Keep routing, behavior and accepted outcomes separate.

## Qualify the evaluation first

Freeze representative prompts, acceptance, budgets and intended analysis. Establish that the harness can complete a known-good control, reject a known-bad control, expose the intended tools and report complete usage. Keep the outcome oracle outside candidate control.

Use fresh sessions, matched source state, model/harness versions, tools and permissions. Preserve enough artifacts to reconstruct each attempt without exposing private data. Do not leak the expected answer or suspected fix to a participant.

## Compare

1. Test should-trigger prompts and near misses separately from task execution.
2. Run repeated identical-setup A/A controls to characterize natural disagreement or outcome variance.
3. Randomize matched with/without-guidance attempts. Where judgment is necessary, blind the reviewer to condition and calibrate against known examples.
4. Retain failures, incomplete runs, timeouts and missing usage. Report allocation, actual completion and denominator separately.
5. Compare independently accepted outcomes and full cost/time/rework. Define the minimum decision-relevant improvement in advance.
6. Confirm a promising result on another representative task or held-out set before making general claims.

An A/A control does not have a universal 50/50 expectation. Its expected statistic depends on the metric, tie handling and experimental design. Measure the relevant variability and uncertainty rather than treating a single control result as a universal threshold.

## Keep, revise or retire

Favor context the agent cannot reliably recover from the target repository and procedures that improve decisions in tested conditions. Move deterministic repeatable steps into tools when that improves reliability. Code-enforced constraints are stronger than reminders, but tool permissions and sandbox controls remain separate boundaries.

Before deleting a rule, find why it exists or construct a task where it should matter. Test the relevant behavior without it. A result within noise means no demonstrated benefit under this experiment, not proof of no possible value.

New models and harnesses can change usefulness. Version the guidance and its evidence, keep negative results, and avoid mandatory loading based solely on a successful syntax or routing check.

Historical source: [LangSpan guidance-ablation reference](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/test-integrity/references/guidance-ablation.md). Creator-reported Uber figures there are not results of this collection. The associated provenance includes the retained MIT notice.
