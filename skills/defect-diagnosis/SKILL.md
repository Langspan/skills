---
name: defect-diagnosis
description: "Find a defect's cause through a reproducible symptom and discriminating probes. Use when a command crashes, output is wrong, a test flakes, a native adapter fails, or the explanation of a failure is still uncertain."
---

# Defect diagnosis

Obtain evidence that reaches the reported failure, then choose the cheapest probe that distinguishes plausible causes. Keep intended behavior, observations and explanation separate; current code may contain the defect.

Match the request: a diagnosis or advice request ends with findings, a firm recommendation and an actionable repair brief. An authorized fix continues through implementation, proportionate verification and the requested delivery boundary. Do not hand the user another prompt in place of doing the repair.

## Protect the investigation

Read the target repository's instructions and testing policy. Resolve its diagnostic commands from current docs or its adapter. Redact secrets and private data in artifacts. Keep existing acceptance intact; use an isolated copy for fault injection or destructive reproduction.

## Method

1. Recover expected and observed behavior, impact, exact revision, environment and original episode. For a running service, CLI or follower, compare the installed version and process state with the inspected source. Retrieve available facts before asking the user; do not treat a plausible explanation as a confirmed cause.
2. Seek the smallest reliable check that reaches the symptom: a focused test, native CLI with fixture, event/payload replay, minimal harness, generated inputs, bisect or same-input old/new comparison.
3. Confirm the check fails for the reported reason. Narrow its selection and pin time, seed or state where possible. Prefer fast, automated feedback without replacing the real failure with an easier nearby one.
4. For intermittent behavior, repeat the trigger, introduce controlled load or schedules, and preserve failing runs. Measure occurrence; do not turn a retry that passes into a fix.
5. Shrink the case by removing irrelevant inputs, configuration and actors while re-running. Retain every actor or event needed for the failure.
6. List plausible competing explanations with a prediction that could refute each. Use as many as needed to discriminate the case; a fixed count of hypotheses is unnecessary ceremony.
7. Probe one interpretable change at a time. Prefer debugger or boundary observation. Give temporary instrumentation a unique marker and track its removal. If an experiment fails, retain its result and choose a different explanation or method; difficulty alone is not a handoff condition.
8. When a fix is authorized, repair the mechanism. Prefer removing a hazardous state, clarifying ownership or improving an API over another caller workaround. Match verification to consequence: a trivial reversible correction may need inspection and the original check; a stateful or recurring defect needs a discriminating regression or equivalent failure-path evidence. Observe the old failure and corrected result where feasible. A single-actor test cannot establish a multi-actor correction, and changing expected output to match the candidate cannot establish the intended behavior.
9. If no available level can observe the defect, record the missing seam or inaccessible environment as a finding. Use software-architecture or request the specific artifact/access needed; continue independent authorized work.
10. Remove temporary instrumentation and throwaway harnesses or keep them in a clearly intended diagnostic location. Stop optional testing once the material remaining risk is resolved and required gates are satisfied. Carry an authorized repair through its requested destination and state the evidence for the cause and resulting behavior.

## Evidence

Report the intended behavior, reproducer/environment, observations, alternatives, distinguishing probe, repair/delivery state, remaining uncertainty and cleanup. If reproduction is unavailable, retain attempted probes and identify the specific missing input, access or seam; do not claim the cause was established solely by reading code. For a stalled asynchronous operation, include owner, durable state, wake-up, bounded retry and visible terminal result; use delivery-engineering for repeated promotion evidence.

Use regression-elimination for broader historical coverage, invariants-and-concurrency for ordering and performance-engineering for slow paths.

## References

- [Provenance and MIT notice](references/provenance.md) for the original LangSpan adaptation of Matt Pocock's diagnosing-bugs method.
