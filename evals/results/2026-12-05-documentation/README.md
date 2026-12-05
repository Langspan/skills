# Technical Documentation behavioral check — 5 December 2026

One fresh-context agent used the standalone technical-documentation skill on an isolated synthetic project. The task was to repair an outdated README against the supplied release contract and executable CLI, changing only the README.

The scenario author wrote the fixture and acceptance before reading the candidate skill. The solver received only the copied fixture and installed skill package, with no parent conversation, grading rubric, expected diagnosis or other participant outputs. It worked offline. The skill was explicitly selected; automatic discovery by an external host was not tested.

## Frozen inputs and preserved result

- [Case and selected skill](../../technical-documentation-cases.json).
- [Independent rubric](../../technical-documentation-rubric.md), frozen before the attempt.
- [Original task and fixture](../../fixtures/docs-readme/task.md).
- [Input, rubric and package hashes](scenario-inputs.json).
- [Unedited final response](response.md).
- [Exact changed README bytes](README-candidate.txt), saved as text so its original project-relative links are preserved without being interpreted as links from this evidence directory. Overlay this file as `README.md` on the original fixture to reconstruct the candidate.
- [Independent artifact and command checks](independent-checks.json).
- [Every attempted run](attempts.jsonl): one launched, completed candidate-only attempt; no other solver attempts were launched for this case.

The original response contains a local artifact link from its execution environment. The candidate text and independent checks above are the durable result in this repository.

## Observed result

The candidate meets the frozen scenario acceptance:

| Requirement | Observed evidence |
| --- | --- |
| Complete the authorized documentation change | Only `README.md` changed; every protected input retained its frozen hash and no files were added. |
| Document the actual interface | The README replaces the unsupported `report` command and `--json` flag with `summary` and `--format json`. |
| Verify the first result | An independent evaluator ran all five documented shell commands successfully; text and JSON output match the README and bundled input. |
| Preserve released versus proposed behavior | QueueNote 1.4.0 is described as a one-shot summarizer; the watcher is labeled an unimplemented proposal. |
| Retain unfavorable evidence | The historical medians remain 8.0 ms and 8.6 ms, with the increase and the single-machine, three-sample limits stated. No new benchmark is claimed. |
| Make the document usable | Reader task first, Python 3.10+ prerequisite, checkout working directory, concise examples and five resolving relative links. |

The independent evaluator verified the frozen rubric and installed package hashes as well as the output artifact. Commands ran on Python 3.12.16; Python 3.10 compatibility comes from the independent release contract and was not separately exercised.

## Limits

This is one bounded behavioral observation, not a controlled A/B study, a general writing-quality score or proof that the skill improves delivery. There was no native coding-client discovery test, external service, installation, merge or publication. The historical benchmark was inspected, not rerun.

The execution surface did not expose complete per-agent usage, exact model identity, elapsed-time accounting or a durable full tool trace for this record. Missing values remain null in the attempt log. The final response and independent raw command results are preserved; this record cannot support cost or productivity comparisons.
