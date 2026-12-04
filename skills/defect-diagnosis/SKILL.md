---
name: defect-diagnosis
description: "Find a defect's cause through a reproducible symptom and discriminating probes. Use when a command crashes, output is wrong, a test flakes, a native adapter fails, or the explanation of a failure is still uncertain."
---

# Defect diagnosis

Obtain a check that reaches the reported failure, then use it to distinguish causes.

## Protect the investigation

Read the target repository's instructions and testing policy. Resolve its diagnostic commands from current docs or its adapter. Redact secrets and private data in artifacts. Keep existing acceptance intact; use an isolated copy for fault injection or destructive reproduction.

## Method

1. Recover expected and observed behavior, environment, version and the original episode. Inspect code or form provisional hypotheses as needed to obtain a reproducer; do not treat a plausible explanation as a confirmed cause.
2. Seek the smallest reliable check that reaches the symptom: a focused test, native CLI with fixture, event/payload replay, minimal harness, generated inputs, bisect or same-input old/new comparison.
3. Confirm the check fails for the reported reason. Narrow its selection and pin time, seed or state where possible. Prefer fast, automated feedback without replacing the real failure with an easier nearby one.
4. For intermittent behavior, repeat the trigger, introduce controlled load or schedules, and preserve failing runs. Measure occurrence; do not turn a retry that passes into a fix.
5. Shrink the case by removing irrelevant inputs, configuration and actors while re-running. Retain every actor or event needed for the failure.
6. List plausible competing explanations with a prediction that could refute each. Use as many as needed to discriminate the case; a fixed count of hypotheses is unnecessary ceremony.
7. Probe one interpretable change at a time. Prefer debugger or boundary observation. Give temporary instrumentation a unique marker and track its removal.
8. Write a regression at the level of the failure. Observe red, apply the fix, observe green, and rerun the original case. A single-actor test cannot establish a multi-actor correction.
9. If no available level can observe the defect, record the missing seam or inaccessible environment as a finding. Use software-architecture or request the specific artifact/access needed; continue independent authorized work.
10. Remove temporary instrumentation and throwaway harnesses or keep them in a clearly intended diagnostic location. State the evidence for the confirmed cause.

## Evidence

Report reproducer and environment, red/green observations, minimized case, alternatives and distinguishing probe, remaining uncertainty and cleanup. If reproduction is unavailable, report attempts and the affected limit; do not claim the cause was established solely by reading code.

Use regression-elimination for broader historical coverage, invariants-and-concurrency for ordering and performance-engineering for slow paths.

## References

- [Provenance and MIT notice](references/provenance.md) for the original LangSpan adaptation of Matt Pocock's diagnosing-bugs method.
