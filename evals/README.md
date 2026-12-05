# Behavioral scenarios

The example attempts are synthetic tool fixtures, not observed model performance. Product workflow cases define future scenarios. The transcript lessons contain additional proposed cases. Keep prompts, raw artifacts and expectations separate when running a fresh agent.

The [Engineering Brain case manifest](engineering-brain-cases.json) pairs isolated task inputs with selected skills. Its [grading rubric](engineering-brain-rubric.md) is for the evaluator only. The solver receives a copy of its input directory and installed skill packages; it must not receive the rubric or other case outputs. The speed fixture authorizes changing only its implementation, and the small-edit fixture intentionally needs no new testing framework.

Ask an agent to use the selected skill on a normal task. Provide only the task-local raw artifacts and avoid leaking the intended finding. Preserve its answer, actions and evidence. An independent reviewer checks the acceptance conditions and records the candidate skill revision, task, host, limits and result.

One successful scenario is local behavioral evidence. It does not show the skill caused an improvement. Use a qualified A/A and matched A/B protocol for that claim, retaining every attempted run and complete accounting.

This first edition's executed scenarios, if present, are recorded in `results/`. Cases without a matching execution receipt remain unexecuted. A markdown evaluation report is not a CI check or protection rule.
