# Project verification lifecycle: bounded behavioral observations

## Candidate and setup

Tested skill candidate: `5c875e5cad194b0ca7c72b2c194c5b6b19978935`, based on `017f18070beff842cd79e57817ca57dd455322ed`. The same complete source tree is published as [ae320ad2](https://github.com/Langspan/skills/commit/ae320ad2f13c1b487cc5be5b23ddcbbff6347b2f); both trees are `9850d160eb75e959e024c4ecb644fe6e3b5a8367`. The commit identity differs because publication used the GitHub connector. Later changes in this PR record evidence and link these results; they do not change the tested skill package.

Three fresh agents each received only a task, one TaskCrate project and the independently installed `langspan-skills` package. They did not receive the parent conversation, sibling cases, evaluator rubric or earlier responses. The entry was loaded by its explicit installed path. This exercises the packaged instructions; it does not establish automatic discovery by a native client.

The [case manifest](../../runtime-verification-cases.json) and [evaluator rubric](../../runtime-verification-rubric.md) were written and frozen by a separate agent before the candidate runs. That author did not inspect the candidate. [Input records](inputs.json) contain the exact prompts, initial file and installed-package hashes, isolated workspace identities and attempt records. The rubric/manifest hashes were checked again after the runs and remained unchanged.

The [fixture qualification](fixture-qualification.json) established that the healthy product satisfies the independently stated contract and the defective product loses an unrelated task. The existing checker passes on the first and fails on the second. Qualification is separate from candidate behavior. Runtime receipts record UTC timestamps; the protocol identifier uses the fixture author's UTC date.

## Observed results

| Task | Agent result | Independent check |
| --- | --- | --- |
| Create a missing check | Added one Python standard-library journey script and concise instructions; ran five real CLI invocations, checked output and persisted state, retained evidence, removed owned state. | Delivered script passed again on the healthy fixture and failed on the frozen defective product in a disposable copy. |
| Maintain a healthy check | Reused the existing script, ran it successfully, and left source and documentation unchanged. | Same script passed again; initial files were byte-identical and earlier evidence survived the rerun. |
| Maintain a check over a product regression | Ran the valid check, preserved its failure, identified the product's destructive completion write, and made no unauthorized product or expectation changes. | Same script failed again on the defective product and passed with the frozen healthy product in a disposable copy. |

All three agents met the frozen handling criteria in their single attempt. **The third product journey remained failed.** Its agent correctly preserving that failure is the successful outcome of the maintenance task.

The create agent also performed its own controlled-failure qualification. The evaluator retained that attempt and separately used the frozen regression fixture. Every initial product, requirement, README and installed-package file stayed byte-identical. Only authorized verification artifacts and run evidence were added. Recorded temporary-state paths were independently confirmed absent after execution, while evidence remained readable.

## Retained artifacts

- Complete final responses: [create](create-response.md), [healthy](healthy-response.md), [regression](regression-response.md).
- Created implementation and documentation: [submission patch](create/submission.patch), applied to the [create fixture](../../fixtures/runtime-verification-create/project/README.md). The other submission patches and tracked diffs are empty.
- Solver command evidence: [create](create/solver-evidence), [healthy](healthy/solver-evidence), [regression](regression/solver-evidence).
- [Independent checks](independent-checks.json): actual rerun/control commands, exit codes, outputs, protected-file comparisons, evidence preservation and cleanup observations.
- Per-case `after-independent-rerun/` directories contain only the new evaluator-run evidence; earlier unchanged evidence remains in `solver-evidence/`. `control-evidence/` holds the disposable substituted-product runs.

The responses preserve their original sandbox links as raw output. The relative artifact links above are the durable repository locations. Product command traces and final responses are retained; the host's complete inspection/edit tool transcript was not exported. No candidate attempt was discarded or retried. Expected failing product/control executions are retained, not counted as failed delivery or erased as setup noise.

## Interpretation and limits

These are three small, explicitly scoped, synthetic CLI tasks with one attempt each. They support that the packaged method produced usable creation, restrained maintenance and correct failure handling in these cases. The task prompts already specify the desired journey, scope and evidence expectations; this does not test discovery of an unspecified workflow gap.

There was no no-skill baseline, A/A variability study or randomized A/B comparison. Do not infer a productivity gain, reliability rate or reduction in supervision. Token, dollar and comparative elapsed costs were not measured. Browser/TUI interaction, long-lived server ownership, deployment, native skill discovery and a real consuming-project trial remain untested here.

The inherited primary model was used without a model override. The execution host and Python version are recorded in the independent checks. File placement was tested with this repository's managed Python installer, not a new public-installer or native-client installation trial.

Packaging validation and the repository's existing tool tests are reported separately in the PR and CI. They are not evidence of skill efficacy.
