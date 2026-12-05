# Verification, interruption and recovery

Paths beginning `templates/`, `workflows/` or `adapters/` in this document refer to the full cloned repository. Installed skills contain the required copies under `assets/` and `references/`, linked from their own `SKILL.md`; they do not need the original clone.

Use these handoff rules with the project's real checks and delivery controls. This document describes a procedure; enforcing it requires the adopting project's tools and policies.

Match verification to consequence and uncertainty. A small reversible edit may need inspection and an existing focused check; a stateful or consequential repair needs relevant failure-path evidence. Preserve required gates. Stop optional testing when the remaining material risk is resolved and continue to the requested destination.

## Bind evidence to the candidate

Record the source revision, candidate revision or tree, runtime/environment, exact invocation, timestamps, exit status, executed/failed/skipped counts and retained output as applicable to the check. State the independent acceptance requirement it exercises and important limits. Missing access, sandbox limitations, incomplete logs and interrupted runs remain visible. Confirm that the running service or installed binary corresponds to the inspected source when that relationship affects the claim.

Preserve the independent expected behavior before changing implementation. Current code may contain the defect. A test may legitimately need correction, but changing expected output and implementation together cannot establish correctness by itself. Inspect changed assertions, fixtures, normalization, selection and retries for altered success meaning. Use the project's review and protection policy for changed acceptance, and seek an independent expected result.

Inspect affected consumers across interface and repository boundaries. A producer's unit tests do not establish compatibility for CLI, hook, MCP, UI, persistence and migration consumers. If search is truncated, stale or unresolved, use an explicit fallback and retain the coverage limit.

## Respond to state changes

| Event | Response |
| --- | --- |
| Candidate changes after a check | Reassess affected evidence; rerun required checks for the candidate being delivered. |
| Requirement or protected expectation changes | Record the decision and independently reassess acceptance. |
| Worker completes its slice | Integrate through the project policy and verify the combined candidate. |
| External write returns ambiguously | Inspect the destination and recorded operation identity before retrying. |
| Worker/owner disappears or lease expires | Reconcile current ownership and partial effects before reassignment; recover from durable task state. |
| Candidate is pending after a limit | Record waiting, failed or expired with a visible reason, owner and useful recovery action; never silently report success. |
| Required check cannot run | Record the blocker, available evidence and the exact remaining check; do not mark it passed. |
| Repeated repairs fail | Reassess the diagnosis, boundary or design within the budget; retain failures. |
| User cancels or changes scope | Stop new work outside the new scope, record partial state and reconcile any in-flight action. |
| Published result proves incorrect | Follow the existing incident, withdrawal or correction path; update claims and retained evidence. |

## Reconcile before retrying

1. Retain the operation identity, intended effect, exact candidate/destination, request time and any returned receipt. Preserve the ambiguous response and partial evidence.
2. Read the authoritative destination and current ownership. Search by stable operation/task identity where an identifier was not returned. Check content/tree mappings when rewritten commits change identity.
3. Classify the outcome: already completed; still pending with an owner; absent and safely retryable; blocked on a named prerequisite; repair required; or still unknown. An unavailable API does not prove the effect is absent.
4. If completed, record the receipt and advance without duplicating the effect. If pending, attach to the existing operation. Retry only a safely retryable action whose blocking condition can change; preserve idempotency and current eligibility/authority. Keep unresolved unknowns visible and continue independent work.
5. Bound attempts and elapsed waiting. Record the reason a retry can help, next attempt time, actual wake-up and exhaustion action. After repeated failures, retain the traces and change the hypothesis or mechanism; do not repeat an expensive check that cannot affect the refusal.

## Preserve an executable continuation

For asynchronous work record a real owner, durable state reference, last meaningful transition, next action, verified wake-up mechanism, retry bounds and visible terminal outcome. Use the existing tracker or `templates/work-record.json`; the record itself is not a scheduler. A session cron, chat-local timer or promise to keep watching is not durable continuation. Verify the selected host/runtime capability before relying on it, including restart and ownership recovery where relevant.

Terminal results must distinguish completion, failure, cancellation and expiry, with reason and evidence. Legitimate waiting names the unmet prerequisite and the event or action that can resume it. A heartbeat establishes presence, not progress. If the actual wake-up or owner is missing, report that concrete blocker and preserve the next action rather than claiming unattended work continues.

For promotion-progress repairs, keep controlled interruption/recovery cases and genuine live episodes in separate evidence sets. Predeclare eligibility, the multiple-success criterion, timing goal and allowed interventions. Preserve every attempt and failed window with its implementation version. Report **live validation pending** when traffic is insufficient; one success, manufactured work and a tiny-sample reliability rate do not satisfy the requirement.

## Scope the conclusion

Use “implemented,” “validated in this environment,” “landed,” “promoted,” “released,” “available on this host” and “measured” as separate statements. State proof assumptions and bounds. A model consensus, high test pass fraction or successfully loaded skill is evidence of that observation, not a substitute for the requested user outcome. Advice can end with a recommendation and usable brief; authorized execution ends at its requested destination or an actionable blocker with owned continuation.

## Source basis

Derived from the Engineering Knowledge System's protected acceptance, independent verification and evidence-bound review principles, and [LangSpan's engineering review skill](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/engineering-review/SKILL.md). The rules preserve the native Rust trial lessons: consumer behavior and trustworthy, candidate-bound verification matter separately from skill discovery and prompt compliance.
