# Audit-to-fix evaluation, 6 December 2026

Main and both candidates reached the correct verdict or repair on all four cases. The first candidate showed no overall improvement. After a revision based on those results, the second candidate produced zero unnecessary items in eight attempts on the same cases.

## Protocol

Commit `c13eb7c` froze the [cases](../../langspan-skills-cases.json) and the [grading rubric](../../langspan-skills-rubric.md). Both rounds used that rubric unchanged and compared the candidate with main at `b49f93b`.

Each attempt started a fresh solver with `agy -p --effort high` in a Git workspace whose name concealed the arm. The solver received its task, the selected `langspan-skills` package and the case's project files. Only the small-app fix also received the frozen prior audit, embedded in its prompt as an earlier assistant response. A separate Codex grader scored the attempts blind, using labels X and Y in round 1 and A through D in round 2. The key was opened only after grading each round.

## Retained evidence

Read the [round 1 grades](round-1/grading.md) and [round 2 grades](round-2/grading.md) alongside each round's blind key. Filenames give the case, arm and attempt. Each attempt includes the supplied prompt, response, workspace status and diff, and solver process exit. Check output appears in the responses where the solver quoted it. Each fix also has the grader's replay output. Each round has one shared grader check for the healthy fixture.

The [manifest](manifest.tsv) hashes the public copies, including this receipt. Artifact paths start here. Input paths start at the repository root. Each fixture digest covers the sorted input lines for that case in the form `SHA256  path` (two spaces and a trailing newline per file). Package rows identify the evaluated skill directory at each revision. Solver and grader rows give the models and commands with local paths replaced by placeholders.

From this directory, verify the retained files with:

```sh
awk -F '\t' '$1 == "artifact" {print $7 "  " $6}' manifest.tsv | shasum -a 256 -c -
```

Local paths in the responses and grading records use placeholders. Shell argument notation uses `<at>` for the at sign. To recover an original status-and-diff file, run `python3 -m quopri -d FILE.diff`. This decodes the punctuation in its hunk header and shell interpreter line. Empty diff files record clean workspaces.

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

In round 2, the grader marked the requested response format “Partly met” on both main pricing audits, one candidate pricing fix and all four handoff audits (two per arm).

Across both rounds, neither arm fully met the handoff checks for a timestamped queue transition, visibility of all review states, and verification that historical reports and verdicts survive a new run.

The evaluated candidate was `3a4cd76`, which omitted the 250 ms timeout example. The example was restored after round 2. The restored version was not re-evaluated.

## Limits and next evidence

The revision targeted failures already observed on these four synthetic cases, so round 2 provides no held-out result. Both rounds used one solver model, with only two attempts per arm per case in round 2. Neither round exercised native-client invocation or measured productivity or delivery outcomes. The next evidence needed is a held-out case and a trial in a real consuming project.
