---
name: usability-research
description: "Observe and improve how people discover, understand and complete a task. Use for confusing onboarding, navigation, labels, error recovery, setup, attention design, or evaluation of task completion without coaching."
---

# Usability research

Observe the task without hints, identify what misled the participant, then test the correction.

## Establish the task

Read the target product's audience, constraints and current behavior. Resolve its test/capture tools from project instructions or its adapter. Define a representative user goal and observable completion state.

Recover existing task observations, support episodes and failed journeys before asking the owner to reconstruct them. Choose research to resolve a specific uncertainty. A simple reversible copy correction may need only a diff and rendered task check; do not require a participant study for every interface change.

Distinguish saved configuration, observed activity and verified behavior. Progressive disclosure should not hide a consequential action, cost or permission.

## Method

1. Choose a few representative tasks with clear end states, including the user's current alternative.
2. Capture a baseline: completion, errors, first choices, hints and elapsed time. Separate service/host latency from confusion or navigation delay.
3. Observe a fresh participant without coaching. Give the goal, not the intended sequence. Record wrong turns, recovery and the point where the interface contradicted expectations.
4. Use a fresh agent as a diagnostic proxy only when appropriate; label it as such. An agent completing a task does not establish usability for the intended human population.
5. Diagnose weak information scent, overloaded choices, missing feedback, hidden consequences, no undo or poor recovery.
6. Fix the cause with a label, sequence, default, affordance or recovery path. More instructions can help, but do not use them to avoid fixing the confusing interaction.
7. Select adverse states that could invalidate the changed interaction: empty, single, extreme, interrupted, error or narrow-screen states. Include keyboard and accessibility needs relevant to the audience and affected controls.
8. Repeat comparable observations and report learning/order effects and sample limits. Keep unsuccessful sessions.

## Evidence

Provide task and population, candidate/environment, baseline/after observations, sample size, first-choice and recovery evidence, changes made and what remains untested. Keep preference, task success and durable product effects distinct; a participant seeing a success message does not establish the underlying operation completed.

Use isolated test data and task-specific configuration/state directories; do not repurpose standard system environment variables in shared tooling. Obtain required authority before contacting people or recording private information.

Use terminal-design or web-design-engineering for implementation, and product-discovery if the user need itself is uncertain.

## References

- [Provenance](references/provenance.md) for source and original principles.
