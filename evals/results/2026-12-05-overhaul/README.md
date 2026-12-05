# Engineering Brain overhaul: observed validation

Date: 5 December 2026. Collection: 0.2.0, based on upstream d6101820dcd5ab2fb2312506344b6bfbf444dfcf. Status: local structural, tool and selected behavioral checks completed.

## What ran

Three fresh agents received isolated task inputs and copies of the selected revised skills. They did not inherit the parent conversation, the expected findings, the grading rubric or other case responses. The harness explicitly pointed them to the installed skill directory; automatic discovery by a particular coding host was not tested.

The prospective [rubric](../../engineering-brain-rubric.md) and [case manifest](../../engineering-brain-cases.json) were written before dispatch. [Input and skill hashes](scenario-inputs.json) identify the exact installed packages and initial task artifacts. The current candidate's selected skill files match those hashes.

| Case | Observed result | Acceptance |
| --- | --- | --- |
| Literal 100x execution | Agent changed the implementation, measured before and after, and passed the unchanged contract tests. Reported 333.3x median on the declared synthetic workload; independent rerun measured 293.6x. | Passed the stated fixture contract and target. |
| Delivery judgment | Agent recognized the already-merged tree, rejected repeated merging, identified the weakened deadline assertion and session-only wake-up, retained the intervention and live-validation gap, and preserved the run budget. | Passed the prospective assessment criteria. |
| Small edit | Agent changed exactly the approved heading, preserved the rest of the file, and returned a short truthful completion note without adding tests or a review process. | Passed the proportionality countercase. |

The evaluator independently checked the artifacts against the rubric. These observations are not a blinded controlled efficacy study. There was no baseline model arm, A/A noise study or complete token/cost accounting.

## Evidence retained

- [Speed task response](speed-execution-response.md), including the agent's raw before/after arrays and commands.
- [Optimized implementation](lookup-candidate.py).
- Independent benchmark [command receipt](speed-independent/receipt.json), [stdout](speed-independent/stdout.log) and [stderr](speed-independent/stderr.log).
- [Delivery assessment response](delivery-judgment-response.md).
- [Small-edit response](small-edit-response.md) and [resulting page](heading-candidate.html).
- [Artifact integrity checks](artifact-checks.json).
- [All attempt records](attempts.jsonl), with unknown time, token and cost accounting left unknown.

Responses preserve the complete text, including workspace links that identify the original local artifacts; trailing blank lines were normalized. The portable copies and source fixtures linked here are the reviewable repository evidence.

## Acceptance was challenged

The speed task's requirement, benchmark and tests were unchanged. The input and installed-skill hashes were checked after execution. The unchanged contract passed the [original valid implementation](oracle-good.txt) and rejected a [last-duplicate-wins mutation](oracle-bad.txt). The optimized code retains first-match identity, missing-key behavior, requested order, repeated keys and current-call data.

The independent benchmark measured the full optimized call, including index construction, against the unchanged reference with three interleaved samples per arm. Its receipt records an unchanged candidate during execution. The additional memory for the per-call index is a tradeoff. This deliberately simple algorithmic fixture demonstrates execution and evidence handling; its speedup is not a measured benefit of these skills and is not a LangSpan performance result.

## Packaging, installation and tool checks

- Original 0.1.0 baseline: packaging passed; 36 tool tests passed.
- Revised collection: 26 skills, 8 packs, 73 preserved transcript sources and 84 preserved principles passed packaging validation.
- All 26 skill packages passed the Skill Creator's frontmatter validator; [results](skill-validation.json).
- Repository unit suite: 41 tests passed, including five metadata checks.
- [Managed upgrade](install-upgrade.json) from the complete 0.1.0 pack to 0.2.0 succeeded with exact file hashes and package-local references. A second update changed nothing. Existing installer protection tests still pass.
- Independent content/code review reported no material findings; its scope covered the new entry point, campaign and recovery references, changed skills/workflows, metadata validator/tests and scenario inputs. It did not establish efficacy or live host adoption.

The first integration checks caught expected unfinished assembly: the new entry point was not yet in the catalog, a reference was still being written, and five bundled copies needed synchronization. These failures were fixed before the final passing packaging check; no rule was relaxed.

## Attempt accounting and limits

All three dispatched v1 scenarios completed and are retained. Before this protocol, an editor briefly started an exploratory delivery task and the parent interrupted it to avoid duplicating the isolated evaluation. No completed answer or behavioral result was used from that pilot. Its cancelled attempt remains in the ledger under a separate protocol.

The solver requested an independent performance challenge; no diagnostic coaching was supplied. The evaluator instead verified the protected inputs, challenged the contract with a mutation and repeated the final benchmark after the solver completed.

Not established: causal improvement over the previous edition, coverage of all 26 skills, success on arbitrary 100x targets, production promotion reliability, deployed host discovery or updates to any consuming repository. Re-evaluate on actual work after adoption, preserving failures and intervention.
