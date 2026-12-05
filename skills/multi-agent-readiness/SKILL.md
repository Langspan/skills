---
name: multi-agent-readiness
description: "Assess a repository and its environment for useful parallel agent work, then prioritize and execute authorized remediation. Use before increasing agent concurrency or autonomy, adopting LangSpan, or addressing repeated supervision, integration conflicts, unreliable checks and stalled delivery. Judge readiness for a stated task and delivery mode using evidence; keep simple work lightweight."
---

# Multi-agent readiness

Determine what useful agent work the project can support, what prevents the requested outcome, and the smallest change that improves completed delivery. Readiness belongs to a specific workflow and environment. It is not a repository-wide score or certification.

## Establish the operating mode

Recover the user's outcome, existing decisions and current repository instructions. Retrieve available facts before asking questions. Describe:

- Representative tasks and independently stated acceptance.
- Hosts, available tools, installed versions and execution environment.
- Intended concurrency, workspace arrangement and integration owner.
- Authorized actions, required supervision and requested delivery destination.
- Existing time, compute and spending limits; do not invent a new campaign budget.

Examples are two supervised agents preparing independent PRs, several workers sharing an integration queue, or a follower promoting accepted content without operator intervention. These modes need different evidence. A missing deployment capability does not block local research or isolated edits.

**Assessment:** inspect source, configuration, logs and existing receipts. Do not modify the target, install software or invoke live side effects merely to complete an audit. Use execution authority already granted for relevant probes; otherwise describe the exact missing probe and its consequence.

**Authorized remediation:** implement the bounded repair and carry it through the requested destination. Carry earlier authorization forward. Prepare material decisions concretely, but do not insert another permission phase for routine work already in scope.

## Start from an actual episode

Choose a representative recent task or the supplied failure. Follow it from request through the requested destination, retaining unsuccessful and abandoned attempts. Locate the first incorrect action, lost owner, blocked transition or repeated human rescue.

Pin the inspected revision and identify the actual runtime separately. A worker report, an installed tool, a green branch or a READY review does not establish correct integrated behavior or shipment. Missing evidence remains unknown.

Read only the relevant areas first. A readiness request warrants a proportionate assessment; an ordinary small edit does not require a full audit. Expand inspection when the initial evidence exposes a shared cause or consequential uncertainty.

## Apply the rubric

Use [the rubric](references/rubric.md) for eight dimensions:

1. Work definition and context.
2. Architecture and ownership.
3. Execution environment and feedback.
4. Independent acceptance.
5. Concurrent work and integration.
6. Durable progress and recovery.
7. Authority and external effects.
8. Delivery and economics.

For each applicable finding, record the claim, requirement, source or receipt, candidate and environment, observed result, contrary evidence, consequence and remaining uncertainty. Keep control maturity separate from evidence quality.

Give a verdict for the stated mode: **demonstrated within scope**, **ready for a bounded trial**, **blocked for this mode**, or **unknown**. Explain the decisive evidence. Do not average dimensions or let strong documentation compensate for an unsafe or nonfunctional critical path.

## Select the next useful change

Prioritize a concrete correctness or authority problem, then a measured critical-path blocker or recurring supervision cost. Keep elapsed wall time distinct from summed worker-hours, warm runs distinct from cold runs, and required approvals distinct from rescue interventions.

Compare removing the hazardous operation, clarifying its owner, providing a safer API, enforcing a boundary, improving a discriminating check, or repairing a progress mechanism. More agents and longer instructions are not default remedies.

Use [remediation](references/remediation.md) to define a small queue with an owner, intended effect, preserved contracts, exact scope, completion evidence and delivery boundary. Reuse the project's tracker and existing work; do not create a competing backlog.

If installed specialist skills are available, route selectively:

| Finding | Useful specialist |
| --- | --- |
| Failure mechanism is uncertain | defect-diagnosis |
| Coupling or duplicate policy | software-architecture; architectural-simplification |
| Slow build or release path | performance-engineering; delivery-engineering |
| Misleading checks | test-integrity |
| Lost work or unsafe concurrency | multi-agent-scaling; invariants-and-concurrency |
| Repeated agent correction | environment-improvement |
| Claim that guidance improves outcomes | skill-evaluation |

These names are optional routes, not dependencies. Without them: recover a failing example, distinguish plausible causes with the cheapest useful probe, choose one intervention, preserve independent acceptance, make the authorized change, verify the affected behavior and complete delivery.

## Use LangSpan where it addresses the finding

Read [the LangSpan companion](references/langspan.md) when adopting or assessing LangSpan. Discover the actual installation, configuration, hook coverage and supported interfaces. Verify the identities and coordination behavior relevant to the requested mode.

General readiness does not require LangSpan. Installing LangSpan or this skill does not prove client discovery, enforce architectural boundaries, supply durable execution, grant authority or establish a productivity gain. Recommend a tool only when its verified capability addresses an observed need.

## Reassess and finish

After remediation, repeat the original discriminating scenario and a relevant neighboring case. Preserve existing required gates and acceptance. Stop optional checking when the remaining material risk is resolved; do not stop authorized work at a passing local test if delivery was requested.

Record implemented, validated, landed, promoted, released and available separately. For pending asynchronous work, name the owner, durable record, actual wake-up, retry bounds and visible terminal outcome. A heartbeat or session timer does not prove continued useful work.

Retain failures, interventions and unavailable measurements. Repeated live observations may be needed for a recurring recovery or delivery claim; follow the task's existing acceptance. Do not manufacture work to fill a quota or infer a reliability rate from a small sample.

Report supported operating modes, the decisive limitation, the next useful repair and what changed for the user. Use [the report](assets/readiness-report.md) proportionately. A concise answer can be enough. For improvement claims, distinguish installed mechanisms, observed behavior and a measured change beyond ordinary variation.

## Sources

Read [provenance](references/provenance.md) for the methods, attributed talk and evidence limits. Keep canonical project rules in the consuming repository and refresh this assessment when its host, code, environment, authority or task population changes.
