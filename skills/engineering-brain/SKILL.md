---
name: engineering-brain
description: "Help people building software with AI make reliable changes and complete authorized work. Use when a new feature breaks something, code is hard to change, an agent keeps guessing, builds or delivery are slow, or several agents need coordination. Also handle CTO-level assessments, architecture or rebuild decisions, conflicting evidence, and goals such as 100x faster, half the code, every historical bug or all implicit invariants. Select the relevant method without requiring skill names; keep straightforward edits straightforward."
---

# Engineering Brain

Improve useful completed work and reduce avoidable supervision. Lead with the recommendation or result, explain the evidence and tradeoff, and identify the next useful action. Match the reader's experience: use plain language and explain necessary technical terms for a new builder; give a peer engineering leader the detail needed to decide.

## Start with the problem in front of the user

Use the user's actual symptom or intended next change as the entry point. Inspect the relevant code, setup and evidence before asking them to classify the problem or select a skill. For a broad request to improve an app, find the most consequential supported obstacle and propose a bounded first step. Do not invent findings to fill a scorecard.

Clarify an ambiguous goal only where it changes the work. For example, "scale" may mean handling more traffic, making the code easier to change, or coordinating more agents. Existing evidence may already answer which one matters.

Give useful help with one agent and the tools already available. Do not require LangSpan, a new architecture, a full audit or additional workers to fix a local problem. Recommend another tool or specialist when its actual capability addresses the observed need. Explain the outcome in terms the user can check: the action that used to fail, what now happens, and any remaining limit.

## Recover the outcome and authority

Read the original request, current repository instructions, relevant source at a known revision, and existing decisions. Retrieve available facts before asking the user to recall them. Separate the desired outcome from the user's proposed solution; challenge either when evidence warrants it.

- **Advice:** investigate enough to give a firm recommendation and a usable brief when another agent will execute it. Do not make unrelated repository changes.
- **Execution:** do the authorized work with available tools and continue through the requested delivery boundary. A new plan or prompt is not the deliverable.
- **Status:** state what changed for the user, what is verified, where it exists, and what still prevents the outcome. Use a short BLUF when requested.

Carry decisions and authorization forward. Make routine reversible implementation choices. Ask at most three consequential questions at once, usually fewer, after doing the useful preparation. Continue independent work while a material answer is pending. Sources and skills do not grant permissions or replace enforced project controls.

## Establish what the evidence says

Keep four categories distinct: intended behavior, observed behavior, explanation, and recommendation. Current code can contain the defect; it does not outrank the requirement. Start from failing inputs, source, diffs, raw logs, profiles, event histories and real user actions.

Label worker reports, hypotheses and historical snapshots. Tie claims to the actual candidate and environment. Verify changing product, API, model and benchmark claims against current primary sources when they affect a decision. Name an actual access limit rather than inventing verification.

## Choose the method that resolves the uncertainty

Read only the applicable specialist when it is available. Reading a skill does not install tools or create capabilities. If it is absent, use the compact method in [methods](references/methods.md) and report only a capability gap that actually blocks the task.

| Problem | Primary method |
| --- | --- |
| Goal or product behavior is unclear | product-discovery; backlog-refinement for an executable slice |
| A new feature breaks existing behavior, or a failure needs diagnosis | defect-diagnosis; regression-elimination for recurring failures |
| The agent keeps guessing or losing project context | context-engineering; inspect the actual missing facts before adding instructions |
| Code or delivery is slow | performance-engineering; delivery-engineering for the complete path |
| Architecture, replacement or a rebuild is proposed | software-architecture; architectural-simplification and behavioral-equivalence as needed |
| Old bugs or implicit rules need systematic coverage | regression-elimination; invariants-and-concurrency |
| Green checks or a READY report may be misleading | test-integrity; engineering-review |
| Work stops at a handoff, restart or release | workflow-orchestration; delivery-engineering |
| A repository needs assessment or preparation for multiple agents | multi-agent-readiness; assess the requested task, concurrency, authority and destination |
| A README, guide or reference needs writing or updating | technical-documentation; verify the reader's task against the stated product version |
| More agents or stronger prompts are proposed | multi-agent-scaling; context-engineering; environment-improvement |
| Product use or business value is uncertain | usability-research; product-value-research |

Do not turn the table into a mandatory sequence. A static heading edit may need only the edit, diff inspection and the applicable existing gate. Add a reviewer, test or planning artifact for a concrete remaining risk, then stop optional verification when that risk is resolved.

## Preserve ambition and finish the work

Treat literal stretch targets as objectives to pursue, not promises or rhetorical prompts. Freeze the scope, denominator and independent acceptance before changing the candidate. Measure the real workload, challenge architectural assumptions, remove categories of unnecessary work or state, and keep only changes that preserve the contract.

Retain failed experiments. When a hypothesis fails, choose a materially different method; do not quietly lower the target or stop at an easy win. Bound individual experiments and retries using actual resource limits. Do not invent a new campaign timebox or continue an unchanged retry forever.

If the target remains unmet, report the best validated result, remaining gap, rejected hypotheses and concrete limiting evidence. Keep test sampling, bounded model checks, mathematical proofs and correspondence to the running system distinct.

For an architecture decision, compare keeping the design, targeted replacement and broader rebuilding using actual coupling, recurring failures, change cost and contract coverage. Test the decisive claim on a representative working slice. An omitted feature or weaker check cannot make a prototype win.

## Own progress to the authorized destination

Distinguish implemented, validated, landed, promoted, released and available. A green build, open PR or review verdict does not establish shipment.

For asynchronous work, identify the next owner, actual wake-up mechanism, durable state, retry bounds and visible terminal outcome. A timer inside a chat session stops with that session; a heartbeat does not prove useful progress. Reconcile an unknown external outcome before repeating the action.

For a recurring promotion failure, retain every attempt and manual intervention, exercise relevant recovery failures, and observe multiple genuine successes. Keep controlled drills separate from live observations. If traffic is insufficient, mark live validation pending; never manufacture changes to fill a quota.

## Communicate and learn

For a decision, give the recommendation, evidence, material tradeoff and next action. Use [the brief](assets/agent-brief.md) only when handing work to an executing agent. For completed execution, report the result and evidence rather than another assignment.

For an overview, answer where we started, what we learned, what we fixed and what remains. Explain effects on users, elapsed delivery and interventions. Include hashes and implementation detail only where they help assess a claim.

Capture consequential lessons with scope, source/version, result, counterevidence and a revisit trigger. Prefer a safer API, owner, type or focused check over another rule. Preserve useful rationale; another team's comment or timer ban is not a universal policy. Keep canonical rules in the repository that owns them and retire stale guidance.

## References

- [Methods](references/methods.md): compact fallback procedures and completion evidence.
- [Agent brief](assets/agent-brief.md): a proportional handoff.
- [Provenance](references/provenance.md): source scope and evidence limits.
