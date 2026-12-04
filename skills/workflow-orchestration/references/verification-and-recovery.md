# Verification, interruption and recovery

Paths beginning `templates/`, `workflows/` or `adapters/` in this document refer to the full cloned repository. Installed skills contain the required copies under `assets/` and `references/`, linked from their own `SKILL.md`; they do not need the original clone.

Use these handoff rules with the project's real checks and delivery controls. This document describes a procedure; enforcing it requires the adopting project's tools and policies.

## Bind evidence to the candidate

Record the source revision, candidate revision or tree, environment, exact invocation, timestamps, exit status, executed/failed/skipped counts and retained output. State the acceptance requirement each check exercises and the important requirement it does not exercise. Missing access, sandbox limitations, incomplete logs and interrupted runs remain visible.

Preserve the independent expected behavior before changing implementation. A test may legitimately need correction, but changing the expected result and implementation together cannot establish correctness by itself. Use the project's review and protection policy for changed acceptance, and seek an independent expected result.

Inspect affected consumers across interface and repository boundaries. A producer's unit tests do not establish compatibility for CLI, hook, MCP, UI, persistence and migration consumers. If search is truncated, stale or unresolved, use an explicit fallback and retain the coverage limit.

## Respond to state changes

| Event | Response |
| --- | --- |
| Candidate changes after a check | Reassess affected evidence; rerun required checks for the candidate being delivered. |
| Requirement or protected expectation changes | Record the decision and independently reassess acceptance. |
| Worker completes its slice | Integrate through the project policy and verify the combined candidate. |
| External write returns ambiguously | Inspect the destination and recorded operation identity before retrying. |
| Required check cannot run | Record the blocker, available evidence and the exact remaining check; do not mark it passed. |
| Repeated repairs fail | Reassess the diagnosis, boundary or design within the budget; retain failures. |
| User cancels or changes scope | Stop new work outside the new scope, record partial state and reconcile any in-flight action. |
| Published result proves incorrect | Follow the existing incident, withdrawal or correction path; update claims and retained evidence. |

## Scope the conclusion

Use “implemented,” “checked in this environment,” “landed,” “published,” “available on this host” and “measured” as separate statements. State proof assumptions and bounds. A model consensus, high test pass fraction or successfully loaded skill is evidence of that observation, not a substitute for the requested user outcome.

## Source basis

Derived from the Engineering Knowledge System's protected acceptance, independent verification and evidence-bound review principles, and [LangSpan's engineering review skill](https://github.com/Langspan/LangSpan.dev/blob/9927ef9d7926189b4247cee6b4305367f3e82cea/.agents/skills/engineering-review/SKILL.md). The rules preserve the native Rust trial lessons: consumer behavior and trustworthy, candidate-bound verification matter separately from skill discovery and prompt compliance.
