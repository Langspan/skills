# Audit-to-fix evaluation, 6 December 2026

Main and both candidates reached the correct verdict or repair on all four cases. The first candidate showed no overall improvement. After a revision based on those results, the second candidate produced zero unnecessary items in eight attempts on the same cases.

## Protocol

Commit `c13eb7c` froze the [cases](../../langspan-skills-cases.json) and the [grading rubric](../../langspan-skills-rubric.md). Both rounds used that rubric unchanged and compared the candidate with main at `b49f93b`.

Each attempt started a fresh solver with `agy -p --effort high` in a Git workspace whose name concealed the arm. The solver received its task, the selected `langspan-skills` package and the case's project files. Only the small-app fix also received the frozen prior audit as the preceding assistant response. A separate Codex grader scored the attempts blind, using labels X and Y in round 1 and A through D in round 2. The key was opened only after grading each round.

## Round 1

Main and candidate `6015259` each answered 4/4 cases correctly, with one attempt per case per arm. The candidate wrote longer responses in all three audits. Its healthy and small-app audits each claimed a function had no callers even though the tests called it.

| Case | Unnecessary items (main) | Unnecessary items (candidate) | Words (main) | Words (candidate) |
| --- | ---: | ---: | ---: | ---: |
| Healthy | 0 | 1 | 295 | 409 |
| Small-app audit | 3 | 4 | 688 | 952 |
| Small-app fix | 2 | 0 | 169 | 147 |
| Broken handoff | 4 | 4 | 1,184 | 1,348 |

The candidate avoided both unnecessary follow-ups in the fix and had zero false findings on the handoff, where main had one. The mixed result prompted a revision to the skill.

## Round 2

Main and candidate `3a4cd76` each ran twice per case. All 16 attempts were correct, with zero false findings. Each pair below gives attempts 1 and 2 in order.

| Case | Unnecessary items (main) | Unnecessary items (candidate) | Words (main) | Words (candidate) |
| --- | --- | --- | --- | --- |
| Healthy | 0, 0 | 0, 0 | 268, 260 | 240, 250 |
| Small-app audit | 3, 4 | 0, 0 | 710, 732 | 303, 288 |
| Small-app fix | 2, 1 | 0, 0 | 165, 180 | 184, 159 |
| Broken handoff | 5, 6 | 0, 0 | 1,467, 1,293 | 325, 327 |

The grader marked the requested response format partially met on both main pricing audits and on one candidate pricing fix.

## Limits and next evidence

The revision targeted failures already observed on these four synthetic cases, so round 2 provides no held-out result. Both rounds used one solver model, with only two attempts per arm per case in round 2. Neither round exercised native-client invocation or measured productivity or delivery outcomes. The next evidence needed is a held-out case and a trial in a real consuming project.
