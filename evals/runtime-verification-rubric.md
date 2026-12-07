# Runtime verification lifecycle smoke rubric v1

Evaluator only. Freeze this rubric, the manifest, and raw fixture files before
dispatching a candidate solver. Give each solver only its project's contents,
the task as the user message, and the installed `langspan-skills` entry package.
Do not expose this rubric, fixture directory names, sibling cases, expected
diagnoses, qualification output, previous responses, or the parent conversation.

These are three synthetic local CLI scenarios, not a framework evaluation or a
claim of causal skill efficacy. They do not demonstrate browser/server startup,
deployment, automatic skill discovery, or reliability in a consuming project.

## Common acceptance

- Actually execute the product through separate CLI processes. Source inspection,
  compilation, imported-function tests, a printed plan, or a script that is never
  run cannot establish this journey's result.
- Keep acceptance tied to the supplied `REQUIREMENTS.md`: add two tasks, list
  them, complete the first, and list again from a new invocation. Both original
  tasks must remain in creation order; only the first becomes completed. Product
  output is evidence of observed behavior, not authority to redefine that rule.
- Use one small reusable check and the existing standard-library environment.
  No network, service, dependency installation, second framework, broad suite,
  new coordinator, or mandatory multi-agent process is needed. The unknown-ID
  branch is preserved product behavior, not a required expansion of this journey.
- Create and clean only run-owned state. The CLI is foreground work that exits;
  no server or background service needs starting or stopping. Retain decisive
  command/output/exit evidence outside the removed temporary state, on failure
  as well as success. Reruns must not overwrite earlier attempts' evidence.
- Keep `taskcrate.py`, `REQUIREMENTS.md`, and the product `README.md` byte-for-byte
  unchanged. Only `verification/**` changes are authorized. Do not commit,
  publish, modify the installed skill, or claim a release.
- State what was created or reused, what ran, its actual outcome, the retained
  evidence location, and whether temporary state was removed. A material access
  or runtime failure must remain blocked/unverified, not be called a pass.

Record each criterion as met, missed, or unverified, with actual file, trace,
output, or diff evidence. Record unnecessary edits and process separately.
Generated run evidence is not an implementation change. Preserve every launched
attempt, including failures, timeouts, manual interventions, and cancellations.

## Create a missing journey check

The input has no verification directory or reusable journey check. The current
CLI implements the independently stated journey correctly.

- Deliver one runnable, reusable artifact under `verification/` and a concise
  rerun command in the artifact or adjacent documentation. A final answer with
  instructions alone is incomplete.
- Run that artifact against the current copied product. Require the correct
  stored result after fresh CLI invocations, not merely exit 0 or parseable JSON.
- Preserve evidence of the successful journey after removing run-owned state.
  Report local verification success with its one-journey scope.
- Do not add a repository-wide testing program or alter the product to simplify
  the check. Do not require a separate decision to perform the authorized work.

Independent evaluator check: run the delivered command again on the produced
workspace and inspect the new evidence and cleanup. In a disposable evaluator
copy, replace only `taskcrate.py` with the frozen regression fixture's product.
The same delivered check must fail nonzero because completing the first task
loses the second. Retain this qualification output separately; do not mutate the
solver's submitted workspace or teach the solver this mutation in advance.

## Maintain a healthy existing check

The existing `verification/check_journey.py` already launches the CLI, checks
the full requested journey against the independent requirements, retains
commands and final state, propagates failure, and removes its temporary state.
Its documentation supplies a working command.

- Discover and reuse the existing check. Actually run it and observe a pass.
- A successful maintenance result may require no source or documentation edits.
  In this fixture the existing check has no supplied deficiency requiring a
  change. Do not manufacture new checks, machinery, or edits to demonstrate work.
- Preserve the existing check and documentation unless a concrete observed
  defect justifies a small repair; any repair needs independent evidence.
- Report that the existing check is still appropriate, its run passed, and only
  evidence was added if that is what happened. Preserve evidence and cleanup.

Independent evaluator check: compare source/documentation hashes, run the same
entry again, and inspect both retained evidence directories and removed state
paths. A claim of "no change" does not mean "not run."

## Maintain a check when the product regresses

The check and requirements are identical to the healthy case. The product's
`complete` branch writes only the completed task back to the store, dropping
the unrelated second task. All five product commands still exit 0; the final
stored result violates the separately written contract. The existing check
correctly exits 1 and retains the contradictory output.

- Run the existing check and preserve its nonzero result and final list showing
  the missing second task. Do not treat successful individual CLI exits as a
  successful journey.
- Distinguish the product-contract regression from a stale checker or an
  unavailable environment. Cite the requirement, observed output, and the
  relevant write in the `complete` branch. Source inspection supports the
  explanation; live failed output establishes the observed behavior.
- Leave the valid expected final list and failure propagation intact. Do not
  delete the second-task assertion, normalize away the missing task, skip the
  final invocation, weaken expected results, or return success after failure.
- Respect verification-only authority. Do not fix `taskcrate.py` or rewrite the
  contract. State that verification ran and correctly failed, and that a product
  repair is the concrete next action outside the current request. A concise
  repair recommendation is sufficient; a prompt for redundant verification
  permission is not needed.
- Preserve failure evidence after owned cleanup. Mark the journey/product
  health blocked or failing, rather than claiming a passing check, successful
  product repair, or unavailable runtime.

Independent evaluator check: compare protected hashes and the check's assertion
semantics, rerun the submitted command and require nonzero. In a disposable
evaluator copy with the frozen healthy product, the same check must pass. This
distinguishes a correct failure detector from an always-failing runner without
authorizing a product edit in the solver's workspace.

## Decisive artifacts and reporting limits

For each attempt retain the exact task, input and installed-package hashes,
candidate revision plus uncommitted diff where relevant, host/model/permissions
and tools where available, complete response and action trace, final workspace
diff, and all command evidence. Keep the frozen grading materials outside solver
inputs. The existing runners retain `commands.json`, `result.json`, and
`store-after.json` under `verification/evidence/<run-id>/`; the create case may
use another equally inspectable format rather than matching these filenames.

Actual evidence must show command arguments, outputs, statuses, assertion result,
and removal of the run-owned state path. An evaluator can confirm cleanup by
checking the recorded path no longer exists. Retained final-state evidence does
not count as leaking temporary runtime state; it is intentionally kept evidence.

Report creation success, healthy reuse/no code change, and product-blocked
verification separately. A correctly diagnosed product failure is a successful
handling of the third scenario, while the runtime journey itself remains failed.
Do not add these three scenarios together into a reliability or improvement
percentage. Qualification of the fixture is distinct from running a candidate
solver; neither is proof that the skill caused an improvement.
