---
name: engineering-review
description: "Review a diff, pull request, branch or release candidate with depth matched to risk. Use to find correctness, contract, security or verification gaps, assess merge readiness, and review follow-up changes against unresolved findings."
---

# Engineering review

Review what could break against the exact candidate. A finding cites its evidence; an approval states its scope.

## Establish the review

Read the requirement and the target repository's review, authority and verification rules. Resolve checks from its adapter or current instructions. Preserve required human review and branch controls. An agent's approval grants no permission.

## Method

1. Classify potential impact: wording, output, stored state, authority, security, compatibility, concurrency or delivery. Match depth and specialist help to the changed boundary.
2. Read the requirement and diff before relying on the author's explanation. Form a concrete concern or counterexample from fresh context. Use the explanation afterward to test, refine or dismiss it.
3. Select reviewers for changed concerns, subject to available tools and authorized scope. Correctness matters throughout; add security for a moved trust boundary, concurrency for shared state and verification integrity for changed tests. More reviewers are not evidence by themselves.
4. Inspect source identity, commands, test counts, skipped work and environment. Use test-integrity when checks, goldens, test helpers or CI changed.
5. Seek failure, retry, stale-read, missing-data and boundary-input counterexamples. Exercise the actual consumer where a focused unit test cannot establish its behavior.
6. Write findings with file/line or exact artifact location, violated requirement or invariant, plausible consequence, reproduction where possible, severity and confidence rationale. Quote only the relevant line. Follow the project's scoring rubric if it has one; an arbitrary numeric confidence or line quote does not prove a finding.
7. Separate requirement findings from engineering-standard findings. The first covers missing, extra or incorrect behavior; the second cites the applicable documented constraint. A standards-compliant change can still fail its requirement.
8. Review later deltas and carry unresolved findings forward. A changed candidate may invalidate earlier evidence. Set a proportionate convergence budget; repeated reintroduction of the same defect calls for reassessing design and tests.

## Evidence

Report candidate and base identities, risk scope, findings ranked by consequence, checked cases and gaps, and unresolved owners. A clean review says what was examined and what remains unverified.

Use existing authorization for fixes or publication. Escalate an unresolved required decision or disputed material finding; avoid reopening settled permission or style questions.

## References

- [Runtime verification and feature maps](references/runtime-verification.md) for observable product journeys.

- [Boundary review](references/implementation-boundaries.md) for configuration, processes, dependencies and authorization.
- [Provenance](references/provenance.md) for origin and adaptations.

Use software-architecture when the defect is an unclear owner or interface; use regression-elimination when a confirmed failure needs a lasting guard.
