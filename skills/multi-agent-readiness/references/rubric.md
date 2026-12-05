# Multi-agent readiness rubric

Evaluate a stated operating mode. These are decision questions, not mandatory architecture or an overall readiness score.

## Contents

- [Assessment boundary](#assessment-boundary)
- [Maturity and evidence](#maturity-and-evidence)
- [Eight dimensions](#eight-dimensions)
- [Mode verdict](#mode-verdict)
- [Interpretation controls](#interpretation-controls)

## Assessment boundary

Record the task, desired result, acceptance, source revision, actual runtime, tools, workspace arrangement, concurrency, integration owner, authority, supervision, destination and existing limits. A claim transfers only as far as this evidence supports.

Read the project's actual rules. Discover available commands and clients rather than requiring a particular stack, directory layout, provider or coordination product. Separate source inspection from installed behavior.

Apply a dimension when it can affect the outcome. A short supervised documentation task may not need restart recovery; an overnight deployment follower does. Mark **not applicable** with a reason instead of treating absence as a defect or quietly omitting it.

## Maturity and evidence

Describe each relevant control using the strongest state supported:

| Control maturity | Meaning |
| --- | --- |
| Absent or ineffective | Inspection or observation establishes that the needed control is missing or fails its purpose. |
| Documented | A rule, intended interface or procedure is specified. |
| Implemented | A mechanism exists in the inspected candidate or deployed environment. Name which. |
| Exercised | Relevant success and failure/refusal paths were observed on a named candidate and environment. |
| Observed in operation | Real episodes support the claimed workflow under declared conditions, with failures and interventions retained. |

These descriptions are not numbers to add. A control can exist while deployment is unknown. Documented manual approval can be sufficient for a deliberately supervised mode; every control does not need automation. Use **unknown** when maturity cannot be determined, separate from absent.

Record evidence separately:

- **Inspected:** exact source, configuration, diff or existing receipt was read. State what it establishes.
- **Observed:** an actual action and outcome have a trace, candidate and environment. Identify local fixture, controlled fault, native-host trial or live episode.
- **Reported:** another worker or user supplied the result. Preserve attribution and missing direct evidence.
- **Unknown:** access, execution or accounting is missing. Name the gap and cheapest useful next observation.
- **Historical:** an earlier version or environment supplied the evidence. Explain proposed transfer and what could invalidate it.

Use multiple labels where appropriate. An inspected live receipt can be incomplete. Freshness does not guarantee relevance, and several agents repeating one report are not independent corroboration. Unknown does not mean zero failures, success or an automatic defect.

Keep intended behavior, observation, explanation and recommendation distinct. Contradictory evidence stays attached to the finding and affects the verdict.

## Eight dimensions

### 1. Work definition and context

**Question:** Can the agent discover the current contract and tools for its task?

Inspect the request, canonical requirements, repository instructions, actual client discovery, entry points, supported commands and ownership. Look for competing instructions, obsolete examples, unresolved product ambiguity and dependence on unrecorded context.

Useful evidence is a representative fresh-context task that finds and uses the correct interface. Static skill packaging establishes neither discovery nor successful use. Existing clear commands and concise instructions may be sufficient.

Remediate the missing contract, discovery or diagnostic. Do not inflate every instruction file or blame the user's prompt without evidence.

### 2. Architecture and ownership

**Question:** Does each relevant responsibility have a clear owner and an interface that limits recurring mistakes?

Inspect callers, dependency direction, shared policy, external-effect boundaries and obsolete implementations. Folder count and file size alone do not establish coupling or poor design.

Useful evidence is a representative change within the intended boundary, plus rejection of a prohibited dependency or invalid use when enforcement is claimed. Check that valid use remains possible. A bypassable wrapper is weaker than an enforced interface.

Remediate the demonstrated boundary: establish one owner, move callers, remove the obsolete path and enforce the contract. A broader rebuild needs comparative evidence from a representative slice.

### 3. Execution environment and feedback

**Question:** Can agents run relevant work reliably, with feedback suitable for the workflow?

Inspect setup, runtimes, dependencies, environment, filesystem/network access, installed binaries, caches, contention and actual check commands. Pin versions where they affect behavior.

Useful evidence includes reproducible execution and measured stages. Separate cold/warm execution, queue delay and compute. An unavailable coordinator or toolchain is an environment result, not a passing test or necessarily a product defect.

Remediate measured setup or contention; remove unnecessary work before adding workers. Do not impose a universal test-time threshold or treat cache warm-up itself as a defect.

### 4. Independent acceptance

**Question:** Can verification distinguish the failure that matters without changing success?

Inspect requirements, assertions, selected cases, skips, changed fixtures, normalization, retries and native consumer coverage. Bind evidence to the integrated candidate and intended environment.

Useful evidence includes known-good, known-bad and relevant boundary cases. A failed-before regression supports sensitivity to that case, not every neighbor. Passing isolated reruns do not explain an earlier full-suite failure.

Repair a weak oracle, missing contract or concrete regression. Preserve required gates. Do not add redundant full-suite runs merely to collect green output.

### 5. Concurrent work and integration

**Question:** Can intended workers proceed without losing others' work or overwhelming integration?

Inspect edit ownership, workspaces, shared files/build state, cleanup authority, conflicts, review capacity and the integration owner. Separate worktrees can still share Git metadata, caches and external services.

Useful evidence follows representative concurrent work through integration, preserves unrelated changes and checks the exact combination. Passing branches on different bases do not prove their combined behavior.

Remediate the shared bottleneck or ownership. Isolation, disjoint work, bounded locks or a queue may fit. More workers help only when ready work and downstream capacity support them.

### 6. Durable progress and recovery

**Question:** Does work complete or reach an actionable refusal when an owner, session, response or dependency disappears?

Inspect the next owner, durable record, actual wake-up, process ownership, leases, bounded retries and visible terminal state. Distinguish an operational supervisor from a reporting timer inside a session.

Useful evidence includes relevant interruption, lost acknowledgement, duplicate event, stale ownership or restart scenarios. Reconcile an uncertain remote write before retry. A live process or heartbeat does not establish useful progress.

Repair the failed transition with ownership, durable state, reconciliation or scoped lifecycle handling. Avoid infinite retry and broad process kills. Do not require a daemon for explicitly supervised work.

### 7. Authority and external effects

**Question:** Can the intended actor perform authorized work while unauthorized effects remain unavailable?

Inspect actual identities, credential scope, trusted/untrusted execution, target binding, grants and approval boundaries. Readable configuration does not prove the running process uses it.

Useful evidence pairs legitimate success with relevant refusal under the actual actor and environment. Use authorized controlled targets where appropriate. A correct refusal is a functioning boundary, not automatically a readiness failure.

Repair missing credentials or unclear authority through the narrow supported interface. Do not grant broad access, automate approval prompts, relax protection or retry through a stronger identity merely to turn a failed attempt green.

### 8. Delivery and economics

**Question:** Does accepted work reach its destination with tolerable delay, cost and supervision?

Trace request, implementation, review, integration, promotion, release and availability as applicable. Identify accepted content even when rebase or squash changes commits. Retain every attempt, rescue, cancellation and still-waiting item in the cohort.

Useful evidence connects the exact accepted candidate to its destination and distinguishes work, waiting, coordination and release delay. Separate required approvals from rescue interventions. Missing cost or duration is unknown, not zero.

Remediate the critical-path constraint. Commits, agents, PRs and green jobs are not delivery outcomes. Preserve assurance and measure the complete relevant operation.

## Mode verdict

| Verdict | Evidence needed |
| --- | --- |
| Demonstrated within scope | Observations support the named workflow, destination and conditions. State sample and limits. |
| Ready for a bounded trial | Relevant prerequisites are established and no known blocker prevents the proposed authorized trial; the operational claim remains unproved. Name the trial and existing limits. |
| Blocked for this mode | A concrete failure or missing necessary capability prevents the outcome or violates a preserved contract. Name the blocker and smallest next action. |
| Unknown | A consequential evidence gap prevents judgment. Name the missing evidence and discriminating way to obtain it. |

Different modes can have different verdicts: reviewed local changes may be supported while unattended release remains unknown. Do not manufacture an aggregate score, weighting, certification, universal worker count or autonomy ladder forcing every project toward production automation.

## Interpretation controls

- Installation, skill files and configuration do not establish runtime behavior.
- Current source and a stale installed binary are different candidates.
- One rescued success does not establish unattended operation. Retain interventions and failed windows.
- Changed acceptance needs independent authorization; it is not a repair by default.
- Strong dimensions cannot compensate for a critical failure in the requested path.
- Controlled drills and genuine traffic support different claims. Never manufacture changes to fill a sample quota.
- Summed worker-hours, elapsed time and overlapping change-hours cannot be added into one duration.
- A familiar architecture, product or large test suite is neither necessary nor sufficient.
- Small straightforward tasks should stay small. Unrelated findings are opportunities, not new mandatory gates.
- Assessment does not authorize unrelated changes, live effects, external messages or escalation.
