# Behavioral scenarios

The example attempts are synthetic tool fixtures, not observed model performance. Product workflow cases define future scenarios. The transcript lessons contain additional proposed cases. Keep prompts, raw artifacts and expectations separate when running a fresh agent.

The [Engineering Brain case manifest](engineering-brain-cases.json) pairs isolated task inputs with selected skills. Its [grading rubric](engineering-brain-rubric.md) is for the evaluator only. The solver receives a copy of its input directory and installed skill packages; it must not receive the rubric or other case outputs. The speed fixture authorizes changing only its implementation, and the small-edit fixture intentionally needs no new testing framework.

Ask an agent to use the selected skill on a normal task. Provide only the task-local raw artifacts and avoid leaking the intended finding. Preserve its answer, actions and evidence. An independent reviewer checks the acceptance conditions and records the candidate skill revision, task, host, limits and result.

One successful scenario is local behavioral evidence. It does not show the skill caused an improvement. Use a qualified A/A and matched A/B protocol for that claim, retaining every attempted run and complete accounting.

The collection's executed scenarios, if present, are recorded in `results/`. Cases without a matching execution receipt remain unexecuted. A markdown evaluation report is not a CI check or protection rule.

The Engineering Brain `first-change` case adds a small authorized repair for someone new to programming. It checks plain explanation and working behavior without requiring a new tool or a broad audit. Its fixed acceptance remains outside the solver's instructions.

The [Multi-Agent Readiness cases](multi-agent-readiness-cases.json) cover evidence-based assessment, proportionality for supervised work, and an authorized code repair. Its [grading rubric](multi-agent-readiness-rubric.md) is evaluator-only. Install the standalone skill into an isolated workspace for each case; do not give the solver the collection, other case outputs or this rubric. Preserve original inputs and independently verify the repair against the unchanged contract.

The [Technical Documentation case](technical-documentation-cases.json) covers a stale README, actual CLI verification, released versus proposed behavior and unfavorable benchmark evidence. Its [rubric](technical-documentation-rubric.md) remains outside the solver's workspace. Independently execute the final quickstart and compare every protected input hash; polished prose alone is insufficient. See the [recorded result](results/2026-12-05-documentation/README.md).

The [single-entry cases](langspan-skills-cases.json) cover a healthy project, a small app's audit and follow-up repair, and a worker-to-review handoff. Copy only the selected case's project or named input files. For the targetless fix, present the authored prior audit as the immediately preceding assistant response. Keep it outside the audit solver's inputs. The [rubric](langspan-skills-rubric.md) is evaluator-only. The [5 December results](results/2026-12-05-command-entry/README.md) cover the original two Task Board cases.

The [6 December audit-to-fix results](results/2026-12-06-audit-to-fix/README.md) compare main with two successive skill revisions on the four frozen cases.

The [project verification cases](runtime-verification-cases.json) cover creation, healthy reuse and maintenance over a product regression. Keep their [rubric](runtime-verification-rubric.md) separate from solver inputs. The [recorded results](results/2026-12-06-runtime-verification/README.md) preserve all three candidate attempts, actual CLI evidence and independent failure-sensitive checks, with explicit scope and efficacy limits.
