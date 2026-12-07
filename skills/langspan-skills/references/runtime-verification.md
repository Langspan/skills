# Create and maintain a project verification path

Use this method when a selected repair needs a repeatable way to exercise the real product, or when that path has drifted. During an audit, inspect and recommend; create or change project files only within an authorized fix. Reuse existing authorization instead of asking again.

## Find the smallest useful journey

Read current project instructions, the intended behavior, documented build/run commands and existing tests or verification skills. Inspect the actual interface and how the result is stored or exposed. Prefer the existing harness. A working path needs no replacement merely because it has a different name or layout.

Select one affected user journey and its risk-bearing failure paths. Read the project's feature map if present. Otherwise use the [feature-map template](../assets/feature-map.json) only when it helps; a short task and expected observation can suffice. Mark planned or unavailable behavior explicitly. Do not turn every repair into a full application audit.

Establish success from the requirement or preserved contract before changing the check. A convenient output from the current program is not an independent expectation. If the app cannot build or start, identify that blocker before presenting a generated procedure as usable.

## Make the procedure reusable

Keep project commands, helpers and checks in the consuming repository's existing verification location. If a project-local skill is useful, inspect the host's actual discovery conventions before choosing its path. Do not edit the installed generic method to store project-specific facts. A repository script or concise runbook can be enough; a new framework or skill is optional.

Use the [procedure template](../assets/verification-procedure.md) when a reusable path is missing. Replace its fields with observed commands and expectations; remove inapplicable sections. Cover these five responsibilities without inventing a server for a short-lived CLI:

| Responsibility | What the next agent needs |
| --- | --- |
| **Launch** | Exact build/start commands, dependencies, isolated data and any migrations or seed input. Identify usable readiness, not just a responding process. A CLI may only need its interpreter or built executable and a fresh data directory. |
| **Doctor** | A read-only check that the intended candidate, executable/checkout, prerequisites and instance are in use. Identify owned processes, ports and data where relevant. A stale build or wrong instance invalidates the run. |
| **Drive** | Commands, selectors or interactions through the actual public interface. Use existing stable handles. A TUI needs a real terminal; a web journey needs rendered interaction when that is the behavior under test. |
| **Evidence** | Record the action, actual exit/output or interaction result, and the authoritative effect such as persisted state. Bind the record to the candidate and environment. Name an evidence location outside disposable state. |
| **Cleanup** | Remove only the instances and scratch state this run owns, on success and failure. Track the resources created; never use a process-name-wide kill. Preserve evidence and check that it survives. |

Document helper invocation and make directly invoked scripts executable. Reuse project commands and dependencies rather than adding tools speculatively. Keep setup, action and observation distinct. Use mocks only at an existing external-system boundary and label what they leave unverified. Check what a dry-run actually does before relying on its name to contain effects.

## Prove the procedure before handing it over

Execute its own steps from setup through cleanup for the selected journey. Check both the visible result and the underlying effect; a success message alone may precede a failed write. Do not drive internal setters or test-only endpoints as a substitute for the user's path.

If a step fails, retain the failed attempt, clean up its owned resources, and distinguish a harness problem from product behavior. After a surprising result, recheck the instance and reset only the state the next attempt requires. Use one driver for a shared mutable instance; parallel drives need genuine isolation.

After teardown, verify the named evidence is still readable and the run's disposable resources are gone. For a new consequential check, demonstrate that a relevant known-bad case or controlled mutation is rejected without weakening acceptance. A new invocation wrapper can reuse an already qualified assertion.

A procedure that was only written is **draft**, not verified. If a prerequisite is unavailable, report the attempted step, concrete blocker and remaining coverage. Name differences between a stand-in environment and the intended target. Do not claim browser, terminal, remote-system or native-client coverage from a narrower substitute.

## Maintain the path without hiding a regression

Limit an ordinary maintenance pass to the requested or changed journey. Cover a whole feature map only when that breadth is requested or required by the change. Inspect relevant source and run the selected path even if the instructions still look plausible.

| Finding | Response |
| --- | --- |
| **Documentation drift** | A documented, intended change moved a command or prerequisite. Correct the procedure against that requirement and run it. |
| **Harness gap** | The intended behavior works, but the check cannot reach or observe it reliably. Repair the verification helper and re-run the path. |
| **Product regression** | The app violates the intended behavior. Retain the failing evidence and acceptance; do not rewrite the expectation to match the bug. Fix product code only if that is already authorized. |
| **Unclear intent or unavailable prerequisite** | State the specific uncertainty or blocker. Do not label the journey verified. |

Keep a verification-only maintenance change within its existing docs, scripts and checks. Preserve required gates and independent expectations. An unexpected product defect does not authorize changing product behavior. A passing retry alone is not a repair. No useful change is a valid result; avoid a branch or PR merely to record that a healthy path still works.

## Report the result

State **verified, no change needed**, **changed and verified**, or **blocked/draft**, scoped to the journey exercised. Name the candidate, command or entry point, retained evidence, cleanup outcome and material gaps. A changed procedure can be verified while its product check correctly remains red; say both. Keep implementation, review, landing and release separate.

For stateful risks that cheaper checks cannot resolve, use properties or a model with explicit assumptions, bounds and implementation correspondence. Neither a recording nor a model establishes that the requirement matches the user's intent. Stop optional verification when the remaining material risk is resolved.

## Source and adaptation

Adapted from Lauren Tan's MIT-licensed pstack [create-verification-skill](https://github.com/backnotprop/pstack/blob/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76/skills/create-verification-skill/SKILL.md) and [maintain-verification-skill](https://github.com/backnotprop/pstack/blob/bbbb41f4b3545c444bbe0ffb6d67b2129af06c76/skills/maintain-verification-skill/SKILL.md), inspected 6 December 2026, alongside the supplied [Lauren Tan talk](https://www.youtube.com/watch?v=O_zcc6Xl12g), 09:40–13:17, and LangSpan verification practice. The [MIT notice](pstack-license.txt) travels with this package.

This adaptation reuses the launch/doctor/drive/evidence/cleanup lifecycle and maintenance triage, narrows routine coverage to the affected journey, makes extra agents and new skill generation optional, and preserves existing project authority. It makes no claim that installing guidance enforces these steps or improves delivery speed.
