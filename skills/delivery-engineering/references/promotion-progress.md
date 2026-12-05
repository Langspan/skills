# Promotion progress and recovery

Repair the transition from eligible verified work to its authorized destination. Preserve the repository's actual safety conditions while making progress, waiting and refusal observable.

## Establish the cause and destination

Recover the current owner issue, settled decisions, local and remote refs, dirty work, installed follower/control-plane version, active processes and locks, durable state, process logs and authoritative PR/check state. A source fix does not establish that the running binary contains it. Do not create a new investigation when an existing item owns the problem.

Define candidate eligibility, required checks, the exact verified tree, intended destination and the requested stopping point. Trace candidate ready → last required prerequisite satisfied → merge/promotion → containing release → availability where in scope. Measure the delay after prerequisites separately from gate time. Check the current rules; the last observed workflow need not be a required check.

Distinguish an action never invoked, a lost acknowledgement, a dead owner, a legitimate refusal and a follower that remains alive without advancing. Pick the cheapest observation or controlled replay that separates them. Preserve the original trace and failed hypotheses.

## Make each pending transition executable

For every pending operation, record:

| Field | Evidence needed |
| --- | --- |
| Identity | Task, operation key, exact candidate, destination and intended effect |
| Owner | Actual process, service or accountable person; claim/lease where used |
| Durable state | Record location, last meaningful transition and reason |
| Wake-up | Existing event, queue, supervisor or schedule, plus evidence it can resume work |
| Retry | Condition that can change, next attempt time, attempt/time bounds and exhaustion action |
| Terminal outcome | Completed, failed, canceled or expired with a visible reason and receipt; recovery owner if unfinished |

Do not call a chat-local timer or session cron durable continuation. Verify the chosen host's lifetime and recovery behavior. A reminder can notify an owner but does not itself execute the pending mutation. If no suitable continuation mechanism is available within scope, finish independent work and report the concrete pending step; do not promise unattended execution.

Choose the smallest reliable mechanism. A safer state type, single owner, operation identity or explicit transition may remove a category of retries. Compare a bounded control-loop replacement when another patch would multiply exceptional states. Keep useful rationale at the ownership boundary.

## Exercise the relevant recovery paths

Use an isolated harness, real local Git where practical and controlled remote responses for risky conditions. Select paths implicated by the repair; do not apply the entire matrix to unrelated small changes.

| Condition | Required observation |
| --- | --- |
| Eligible candidate and satisfied prerequisites | Advances to the authorized destination and retains content identity |
| Previous outcome unknown or acknowledgement lost | Reads authoritative state; recognizes an existing effect or a safely retryable absence; never blindly repeats the mutation |
| Checks genuinely fail or authority is absent | Does not promote; exposes the blocking condition and next owner/action |
| Poll/attempt/time limit reached | Records a visible exhaustion reason and recovery path instead of silent success |
| Worker dies or process restarts | Recovers persisted eligible work; respects live ownership and completed effects |
| Duplicate followers or duplicate wake-up | At most one effect under the stated claim/idempotency mechanism |
| Candidate/base moves | Rejects stale candidate evidence and checks the actual integrated candidate |
| Dependency unavailable, later landing or blocker removed | Resumes through the declared wake-up without a new human prompt when authorized |
| Cancellation | Stops new effects, reconciles in-flight work and records the partial result |

State progress assumptions: available dependencies, eventual scheduling, valid authority and a candidate that remains eligible. Show both desired progress and desired refusal. Do not rerun a full gate when its result cannot change the refusal. Retry only after reconciliation and when a changed condition makes the action useful; preserve bounded failures and escalate a concrete repair instead of looping.

## Validate repeated genuine outcomes

Before observing results, declare the implementation/runtime version, eligibility rule, start of the observation window, required multiple-success criterion, timing objective, allowed existing approvals and what counts as babysitting. Choose the count/window from the current task and risk. The earlier case proposed five consecutive episodes as an initial operational check; that is a historical proposal, not a universal quota or a reliability estimate.

Retain every eligible episode and every attempt: successes, failures, retries, stalls, cancellations, abandonments and manual interventions. Record candidate, destination, stage timestamps, actual checks, owner/wake-ups, terminal reason and evidence that the intended content arrived. Include still-waiting episodes in the denominator. Do not select a clean subset after observing failures.

If another repair changes the implementation, preserve the failed window and start a clearly identified one for the changed version. Keep controlled failures separate from genuine promotions: they establish different claims. Multiple real successes are required for the first promotion repair; one success is insufficient.

When traffic supplies too few episodes, report **live validation pending**, observed outcomes/count, remaining criterion, durable continuation owner and actual wake-up. Do not create unrelated changes to fill a sample. Report elapsed values and sample size; a small operational sample cannot establish a tail percentile or a universal reliability rate.

## Report the actual boundary reached

Separate implemented, validated in a controlled environment, landed, promoted, released, available and live validation complete. Bind evidence to the exact candidate and deployed runtime. Include every intervention, failed approach, remaining target gap and concrete blocker. A release receipt must contain the accepted content under the repository's commit/tree mapping rules.

## Historical basis and limits

This method incorporates Jonathan's Engineering Brain methods and promotion brief prepared on 4 December 2026. That read-only case observed a 5 h 55 m 10 s wait between the last observed workflow completion and merge of [promotion #1149](https://github.com/Langspan/LangSpan.dev/pull/1149). At source revision `f8894b55b1602de5be3aa79d17ea64b91923499f`, [the follower](https://github.com/Langspan/LangSpan.dev/blob/f8894b55b1602de5be3aa79d17ea64b91923499f/src/landing/follow.rs) mapped `PreviousPromotionUnknown` to a stop and bounded following. The case did not recover the historical process event or installed binary, so it did not prove that source version caused the observed wait. Refresh current facts and owner decisions before execution; this reference claims no completed repair or measured productivity gain.
