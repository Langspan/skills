# Single entry: recorded behavior and installation

On 5 December 2026, two fresh delegated agents used only the new `langspan-skills` package and isolated task inputs. The evaluator froze the [case manifest](../../langspan-skills-cases.json), [rubric](../../langspan-skills-rubric.md), package and raw inputs before dispatch. Neither solver received the grading rubric, parent conversation or the other answer.

## Observed behavior

| Task | Result |
| --- | --- |
| Bare `/langspan-skills` | Inspected the project, ran its existing checks, identified the stored-task mutation and recommended a bounded repair. Every project file stayed unchanged. |
| Explicit `/langspan-skills fix` with a symptom | Reproduced the failure, changed only the implementation and explained the repair. The unchanged four-test acceptance suite passed. No commit or external action was requested or made. |

Both tasks meet the prewritten case acceptance. The baseline's view-switching test failed in four subcases; the other three tests passed. The evaluator independently reproduced that baseline and reran the final implementation, which passed all four tests. The tests, README, task, selected skill and rubric retained their frozen hashes.

The start response supplied a longer repair brief than this entry flow needs. The command can reuse the preceding recommendation through `fix`; copying that brief is not required. That observed presentation limitation is retained with the raw response.

## Artifacts

- [Receipt](receipt.json): task verdicts, attempt accounting and limits.
- [Frozen inputs](frozen-inputs.json): source, task, package and rubric binding.
- [Assessment response](start-response.md) and [repair response](fix-response.md): retained unchanged, including local links.
- [Independent checks](independent-checks.json): protected-file hashes and the exact mutation set.
- [Baseline output](baseline.log), [candidate output](candidate.log) and [final implementation](taskboard.py).
- [Installation qualification](install.md): actual single-package CLI installation for Claude Code and Codex.

These cases reuse the existing small Task Board contract to test entry-action routing. They are not additional independent product workloads. They do not establish native slash-command discovery, every mode, a deployed result, general reliability or causal improvement from the skill. There was one solver attempt per task; neither was discarded. Complete timing and token costs were not recorded.
