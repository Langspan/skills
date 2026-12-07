---
name: engineering-review
description: "Review a diff, pull request, branch or release candidate with depth matched to risk. Use to find correctness, contract, security or verification gaps, assess merge readiness, and review follow-up changes against unresolved findings."
---

# Engineering review

Review what could break against the exact candidate. A finding cites its evidence; an approval states its scope.

## Establish the review

Read the requirement and the target repository's review, authority and verification rules. Resolve checks from its adapter or current instructions. Preserve required human review and branch controls. An agent's approval grants no permission.

Use the requested outcome as the acceptance authority; current code and the author's tests may contain the same defect. For a small reversible change, a focused diff and rendered/output inspection may suffice. Do not add a reviewer, new test or planning phase unless it resolves a concrete risk or satisfies an existing gate.

## Method

1. Classify potential impact: wording, output, stored state, authority, security, compatibility, concurrency or delivery. Match depth and specialist help to the changed boundary.
2. Read the requirement and diff before relying on the author's explanation. Form a concrete concern or counterexample from fresh context. When delegating an independent pass, supply raw requirements, candidate, diff and artifacts rather than a suspected defect or expected verdict. Use the explanation afterward to test, refine or dismiss the concern.
3. Add specialist review only for a changed concern that remains unresolved, subject to available tools and authorized scope. Consider security for a moved trust boundary, concurrency for shared state and verification integrity for changed tests. Reviewer agreement is not an independent acceptance oracle.
4. Inspect source identity, commands, test counts, skipped work and environment. Use test-integrity when checks, goldens, test helpers or CI changed.
5. Seek failure, retry, stale-read, missing-data and boundary-input counterexamples. Exercise the actual consumer where a focused unit test cannot establish its behavior.
6. Write findings with file/line or exact artifact location, violated requirement or invariant, plausible consequence, reproduction where possible, severity and confidence rationale. Quote only the relevant line. Follow the project's scoring rubric if it has one; an arbitrary numeric confidence or line quote does not prove a finding.
7. Separate requirement findings from engineering-standard findings. The first covers missing, extra or incorrect behavior; the second cites the applicable documented constraint. A standards-compliant change can still fail its requirement.
8. Review follow-up deltas against unresolved findings and newly affected boundaries on the exact updated candidate. Recheck the failing case with its protected acceptance; require known-bad sensitivity for a new consequential guard. Widen the review only for a concrete remaining risk or required gate. Set a proportionate convergence budget; repeated reintroduction of the same defect calls for reassessing design and tests.

## Evidence

Report candidate and base identities, risk scope, findings ranked by consequence, checked cases and gaps, and unresolved owners. A clean review says what was examined and what remains unverified.

State the disposition and its evidence: a requested change, scoped readiness judgment or concrete blocker. Passing branches do not validate their combination; verify the integrated candidate and refresh affected evidence when its base changes. Keep review, implementation, landing, release and availability distinct.

Use existing authorization for fixes or publication. Escalate an unresolved required decision or disputed material finding; avoid reopening settled permission or style questions.

## References

- [Project verification](references/runtime-verification.md) to inspect, create or maintain a reusable check of an observable product journey within the authorized scope.

- [Boundary review](references/implementation-boundaries.md) for configuration, processes, dependencies and authorization.
- [Provenance](references/provenance.md) for origin and adaptations.

Use software-architecture when the defect is an unclear owner or interface; use regression-elimination when a confirmed failure needs a lasting guard.
