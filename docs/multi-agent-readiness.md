# Multi-Agent Readiness: a companion to LangSpan

Help a team find what limits useful parallel agent work, repair the constraint, and demonstrate the resulting capability. The deliverable is a supported operating mode and a small repair queue, followed by completed repairs when authorized.

The skill complements LangSpan by assessing the repository and working environment in which coordination happens. LangSpan-specific checks use the actual installed version and consuming project's supported interfaces. The skill remains useful before LangSpan is installed and with other coordination mechanisms.

## User journey

1. **Install and discover.** Install the standalone skill or the `readiness` pack into the directory the actual coding host discovers. Check discovery; copied files alone are not sufficient.
2. **State the intended work.** For example: three agents making independent changes and delivering reviewed PRs, or a supervised lead carrying an integrated candidate through an existing release process.
3. **Assess the real environment.** Read a representative task and recent failure, source at a named revision, the actual host configuration, relevant checks and delivery evidence.
4. **Return a decision.** Explain what is demonstrated, suitable for a bounded trial, blocked or unknown for that specific mode. Name the first material constraints and the smallest repairs.
5. **Remediate within authority.** Reuse existing issue tracking and relevant specialist methods. Preserve behavior and acceptance; carry authorized work to its destination. A request for an assessment alone does not authorize unrelated changes.
6. **Reassess and expand.** Recheck affected claims and the actual integrated path. Expand concurrency or autonomy only where the new evidence supports it.

## What the rubric examines

| Dimension | Practical question |
| --- | --- |
| Work definition and context | Can a fresh agent find the contract, commands and owner for the task? |
| Architecture and ownership | Can it use a clear supported interface without duplicating rules or crossing a prohibited boundary? |
| Execution environment and feedback | Can it run the relevant checks reliably, with observed setup and feedback costs? |
| Independent acceptance | Would the checks reject the original defect, and did the meaning of success stay intact? |
| Concurrent work and integration | Can workers preserve each other's work and verify the combined candidate? |
| Durable progress and recovery | For work that must continue unattended, does it survive interruption and reconcile uncertain outcomes? |
| Authority and external effects | Does the real identity have the intended capability and refuse actions outside it? |
| Delivery and economics | Does accepted work reach its destination with fewer interventions and a measured total cost? |

See the [complete rubric](../skills/multi-agent-readiness/references/rubric.md) for evidence requirements and scope. Maturity describes whether a mechanism is documented, implemented, exercised or observed in operation. Unknown is distinct from absent. Readiness depends on the requested mode; maturity levels are never averaged into a universal percentage.

## What the customer receives

The [report template](../skills/multi-agent-readiness/assets/readiness-report.md) captures:

- A clear recommendation and supported task, concurrency, authority and destination.
- Evidence-backed findings tied to the candidate and environment, including gaps and contradictory results.
- A small prioritized set of repairs, each with an owner, preserved contract, expected effect and completion evidence.
- Actual remediation and delivery status, plus the conditions that would require reassessment.

For example, an assessment may support two agents in isolated workspaces delivering human-reviewed PRs while identifying an unattended release workflow as blocked by a session-bound continuation mechanism. That is an illustrative distinction, not a measured assessment of any particular repository.

## How the collection works together

Engineering Brain supplies judgment and method selection. Multi-Agent Readiness supplies the assessment contract and rubric. Specialist skills supply deeper diagnosis, architecture, test integrity, performance, coordination and delivery methods. The `readiness` pack installs twelve complementary skills; their bodies are loaded selectively.

The standalone skill includes its own assessment and remediation method, so a missing specialist does not create a broken dependency. The [LangSpan guide](../skills/multi-agent-readiness/references/langspan.md) explains how to assess discovery, workspace identity, coordination and relevant recovery without assuming that a command or feature exists in every version.

## Outcome and limits

Measure comparable completed work, elapsed time to the agreed destination, manual interventions, rework and total resource cost. Keep parallel worker-hours separate from wall time and retain failed attempts. A shorter check or stronger boundary is useful evidence about that mechanism; it does not alone prove faster delivery.

This is an assessment-and-remediation method, not a certification, a scheduler or a guarantee of agent behavior. Packaging and isolated behavioral scenarios do not establish a causal productivity gain. The next product evidence should come from representative consuming projects, with the starting state, repairs, operating mode and all outcomes retained.

## Refine the method with evaluations

The aim is more useful delivered work with less avoidable supervision and preserved quality. A PR count is an activity measure; pair it with accepted scope, destination, escaped defects, rework, latency, interventions and cost. Record the observation window and denominators. Do not describe a low reversal rate as zero regressions.

Use three distinct checks:

1. **Product checks:** does the implementation preserve the required behavior, including the relevant failure path?
2. **Agent scenarios:** can a fresh agent use the skill to assess or repair a realistic task without seeing the evaluator's expected answer?
3. **Controlled comparisons:** does the changed guidance improve accepted outcomes compared with a baseline under comparable conditions?

For the third question, use [skill evaluation](../skills/skill-evaluation/SKILL.md). Fix tasks and independent acceptance first. Estimate ordinary variation with A/A runs, then compare baseline and candidate in randomized matched A/B blocks. Keep every attempt, including failures, timeouts and unavailable accounting. Check promising changes on held-out tasks; retain, narrow or retire guidance according to the evidence. A routine wording correction does not require a comparative study.

The [readiness scenarios](../evals/multi-agent-readiness-cases.json) and [recorded results](../evals/results/2026-12-05-readiness/README.md) establish selected task behavior. They do not establish an A/B advantage. The existing comparison method is available for a separately scoped study with the actual hosts and representative work.

Lauren Tan's supplied talk motivates improving architecture, constraints and verification before expanding automation. Its described methods include running the product, formal checks and generated UI inputs; the supplied transcript does not establish a controlled A/B protocol. Keep that attributed influence separate from this collection's evaluation method and its own observed results. See [source scope](../skills/multi-agent-readiness/references/provenance.md).
