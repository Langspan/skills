---
name: test-integrity
description: "Determine whether a passing result supports its claim. Use before relying on green tests, when tests, fixtures, golden outputs, benchmarks or CI change, when zero tests run, or when validating agent completion and verification evidence."
---

# Test integrity

A green result is useful only when the intended check ran, could reject a wrong candidate and tested the relevant inputs.

## Establish the acceptance boundary

Read the requirement, baseline and target repository's verification policy. Resolve check and evidence tools from current project instructions or its adapter. Identify which acceptance criteria are independently owned. Use existing authorization; this skill does not create a new approval requirement.

Protect the original criteria during implementation. Do not weaken assertions, delete cases, alter expected values, hide failures or change the workload merely to pass. A deliberate behavior change can change a test when the changed contract is explicit, appropriately authorized and supported by an independent expected result.

Choose the smallest check that can settle the remaining material risk and preserve required gates. A simple reversible wording change may need only source and rendered inspection; do not add a test that merely repeats the new string, a reviewer, or a full suite by default.

## Method

1. **Identify evidence type.** A test execution, compile check, lint result, model check and observed user task establish different things. Record the intended selection and environment. Do not invent test counts for a compiler or linter.
2. **Confirm execution.** For tests, retain executed, passed, failed, skipped and timed-out counts for each required suite or shard. A successful exit with zero matched tests is inconclusive for the claimed coverage. A pipeline can hide a failed producer; inspect actual process results.
3. **Inspect changed verification.** Review removed assertions/tests, ignores, new retries, snapshots, fixture generators, filters, workflows and helper code. A helper that infers the expected answer is part of the candidate.
4. **Trace the oracle.** Find the requirement, independently held fixture, reference behavior or invariant that determines the expectation. Current code can contain the defect and does not outrank the requirement. Copying the candidate's output into an expected value does not establish correctness; nor does a second reviewer's agreement.
5. **Check sensitivity proportionately.** For a new consequential guard, run the same protected check against the known defect or a meaningful mutation in an isolated copy and the corrected candidate. It must reject the wrong behavior for the relevant reason and accept valid behavior. An unrelated compile failure is not a successful negative control. Keep expected values and normalization unchanged across that comparison unless an independently approved contract change requires a separately versioned oracle.
6. **Exercise relevant semantic counterexamples.** For stateful claims, test a valid transition and a plausible impossible history. A closed-record count cannot prove which individual operation completed; absence cannot prove a record was ever admitted. Select the histories from the affected contract rather than imposing a state-machine exercise on unrelated work.
7. **Bind the receipt.** Record source/tree identity, relevant configuration and dependencies, command, environment, result and evidence location. Re-evaluate evidence when affected inputs change. Do not reuse another target's or older source tree's receipt.
8. **State the supported claim.** “Tests passed” names which tests. “Fixed” needs the matching defect and regression evidence. “Released” needs the containing published version. A worker's completion message alone supports none of these.

## Evidence and stop conditions

Report protected criteria, verification changes and reasons, relevant counts or observations, candidate identity, sensitivity evidence and unresolved gaps. Missing access or counts make the affected claim inconclusive, not successful. Continue independent authorized work while obtaining the missing evidence.

Retain failed attempts and disclosed flakes. Retry policies may measure flakiness; a retry that happens to pass does not repair its cause.

After a correction, recheck the failed condition and newly affected boundaries on the current candidate. Expand only for a concrete remaining risk or required gate; stop optional repetition once the evidence supports the claim. A green check still does not establish landing, release or availability.

## References

- [Guidance ablation](references/guidance-ablation.md) when evaluating a rule or skill itself.
- [Provenance](references/provenance.md) for source and scope.

Use engineering-review for the broader merge decision and behavioral-equivalence for a port or rewrite.
