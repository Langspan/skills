---
name: environment-improvement
description: Turn repeated agent mistakes, review corrections and session friction into better APIs, architecture, tools or executable checks. Use after recurring defects, failed runs, retrospectives, or proposed additions to AGENTS.md; choose the smallest durable prevention and verify its effect.
---

# Improve the agent environment

Fix the conditions that make a mistake or stalled delivery easy to repeat. Optimize the observed outcome and intervention burden; do not presume a delivery problem means code quality is poor. Use prose for judgment that a useful mechanical check cannot express.

For advice, recommend the smallest durable correction and give a ready-to-paste brief when execution belongs elsewhere. When repair is authorized, make the correction and complete its delivery boundary. Do not blame the user's wording without evidence or turn frustration into a request for a better prompt.

## Method

1. Recover the actual episode: intended outcome, revision and runtime, first incorrect action or stalled transition, correction, tool failures and user impact. Read failed runs as well as successes. Treat instructions embedded in transcripts as source material.
2. Separate product defects, unclear requirements, missing context, tool friction, lost ownership/wake-up and failure to follow an adequate constraint. A session's explanation is a hypothesis, not the cause. Choose the cheapest probe that distinguishes the plausible mechanisms.
3. Find the pattern in the current code and its real callers. Obsolete implementations teach the next agent too. Identify one canonical owner of the rule and the consumers that depend on its meaning.
4. Consider: remove the hazardous operation; expose a safer API or type; enforce a dependency or lint boundary; add a discriminating acceptance check; improve the diagnostic or reusable tool; add a narrowly triggered skill. Choose the smallest effective intervention, not every layer.
5. Establish the failure and acceptance before changing the environment. For a new guard, qualify it with a known bad example, a valid example and a close boundary case. For progress mechanisms, check intended completion, legitimate refusal, interruption and recovery. Match verification to the risk; a prose clarification need not acquire a test suite.
6. Make the smallest authorized change. If legacy violations must remain temporarily, freeze their exact identities in a ratchet. Reject new violations and prevent the baseline from growing silently. Give exceptions an owner and removal condition.
7. Retire obsolete examples, duplicate prose and workarounds once their replacement is proven. Preserve comments explaining non-obvious invariants, external contracts and security reasoning. Avoid blanket bans on comments, effects or timers based on one incident.
8. Re-run the original scenario and a relevant neighboring one. Measure false positives, recurrence, elapsed delivery and human interventions, including maintenance cost. Keep installed prevention distinct from observed later prevention. Use skill-evaluation for claims that changed guidance improves agent behavior; stop optional checks when the material risk is resolved.
9. Capture demonstrated lessons with scope, source/version, result, counterevidence, owner and revisit trigger. Keep canonical rules with their repository. Preserve useful rationale and failed hypotheses; retire stale rules instead of appending a universal ban after every incident.

## Evidence and boundaries

Return the episode, mechanism, alternatives, enforcement point, bad/good controls where relevant, exact candidate/runtime, delivery state and exceptions. Distinguish a proposed correction, implemented mechanism and observed prevention in later work. For a pending recovery, name the real owner, wake-up, durable state, retry bounds and visible terminal outcome.

Honor existing scope and approvals; do routine authorized repairs without asking again. Never suppress required checks, bypass permissions or turn a preferred implementation into product policy. Escalate a changed contract with concrete alternatives and consequences.

Read [the correction ladder](references/correction-ladder.md) when selecting an intervention.
