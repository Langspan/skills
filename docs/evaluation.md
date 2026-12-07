# Evaluation and evidence

## Four different results

| Result | What it establishes |
| --- | --- |
| Packaging validation | Names, metadata, source mappings, local references and bundled-resource consistency are valid |
| Tool tests | The tested installer, receipt and accounting behaviors work on their stated fixtures |
| Fresh-context scenario | An agent used the skill on one bounded task and produced an assessable result |
| Controlled efficacy study | A qualified comparison supports a task- and host-specific difference beyond observed noise |

No result in an earlier row establishes a later one. This edition's skills are candidates for use and evaluation. Their presence in a catalog is not evidence of increased throughput or correctness.

## Engineering Brain behavioral checks

[The case manifest](../evals/engineering-brain-cases.json) names the selected skills and input directories. [The rubric](../evals/engineering-brain-rubric.md) is held separately from solver inputs. Prepare an isolated copy of one case and install only its selected skills there. Give a fresh agent the task and those skills, not the expected findings, another agent's answer or the parent conversation.

The cases cover actual 100x execution on a synthetic algorithmic fixture, a delivery assessment with raw state and a changed test, a small static edit, and a first useful repair for a new builder. Preserve the prospective rubric, input and skill hashes, every response and actual implementation artifacts. Independently check protected inputs and the resulting behavior. A benchmark speedup in the fixture is a result of that implementation task, not a speedup caused by the skill or a claim about LangSpan.

The [recorded first-use repair](../evals/results/2026-12-05-first-use/README.md) fixed a disappearing-task filter with a two-line change. The existing acceptance failed before and passed afterward, and the task, requirements and tests stayed unchanged. This is one bounded behavior observation.

These are behavioral smoke checks. They do not cover every skill, demonstrate automatic discovery by Claude Code or Codex, or replace a representative consuming-project trial. A cancelled pilot is recorded separately and does not count as a completed scenario.

## Evaluate a skill

### Audit-to-fix scenarios

The first candidate showed no overall improvement. After a revision targeting the observed failures, the second candidate reached the correct result with zero unnecessary items in all eight attempts on the same four cases. The [audit-to-fix receipt](../evals/results/2026-12-06-audit-to-fix/README.md) records both blind comparisons and their limits.

### Project verification lifecycle scenarios

The [verification cases](../evals/runtime-verification-cases.json) cover creating a missing CLI journey check, reusing a healthy check, and maintaining a correct check when the product regresses. Their [frozen rubric](../evals/runtime-verification-rubric.md) remains outside solver inputs. The [recorded results](../evals/results/2026-12-06-runtime-verification/README.md) include actual CLI evidence, cleanup observations, protected-file comparisons and independent good/bad controls. All three agents met their handling criteria; the deliberately broken product correctly remained failing. These are single-attempt behavioral observations, not a comparative efficacy or native-client discovery study.

### Multi-agent readiness scenarios

[The readiness cases](../evals/multi-agent-readiness-cases.json) exercise a misleading green report, a small project that supports bounded supervised work without LangSpan, and an authorized repair to a coordination defect. Keep the [evaluator rubric](../evals/multi-agent-readiness-rubric.md) outside the solver's workspace. Freeze inputs and expectations before testing, retain unsuccessful attempts, and inspect actual changes and preserved acceptance in the repair case.

These scenarios test scope, evidence interpretation, prioritization and execution. They do not certify a repository, establish a reliability rate, show automatic discovery in an external client, or demonstrate that installing this skill increases throughput. A representative consuming-project trial must measure delivered outcomes, interventions, elapsed time and full costs separately.

### Technical documentation scenario

[The documentation case](../evals/technical-documentation-cases.json) asks an isolated agent to repair a stale README against an independent release contract and a small executable CLI. The [rubric](../evals/technical-documentation-rubric.md) requires working commands, accurate availability, preserved benchmark counterevidence and unchanged protected inputs. The [recorded result](../evals/results/2026-12-05-documentation/README.md) contains the actual changed document and independent command checks. This is one behavioral observation, not a general writing-quality or efficacy claim.

### Comparative evaluation

Use `skills/skill-evaluation/SKILL.md`. Freeze a task, protected acceptance contract and current repo. Qualify the oracle on known good, bad and boundary examples. Confirm required native environments and complete accounting. Measure A/A variation, then randomize matched with/without runs using fresh contexts and identical budgets.

Keep all attempts, including timeouts and infrastructure failures. Keep artifact acceptance, clean delivery and product outcomes separate. Version protocol changes prospectively. Do not pool tasks or protocols merely because their records share a schema.

The JSONL example is synthetic and deliberately includes missing accounting and failed attempts. `scripts/eval_summary.py` describes groups by protocol, task and arm. It refuses malformed results and leaves cost per accepted delivery unknown when complete accounting is absent or no delivery was accepted. It does not infer significance or causal impact.

## Record a check

`scripts/record_check.py` launches an explicitly supplied argument array without a shell, retains stdout and stderr, and records the command's actual exit status. Store output outside the measured repository. Choose an appropriate timeout; a timeout is not a pass. On POSIX, cleanup applies to the launched process group; hosts and deliberately detached processes can limit containment.

Candidate identity combines HEAD, the HEAD tree, staged and working-tree binary diffs, and non-ignored untracked files. Ignored files, external services, installed dependencies and environment variables are outside that fingerprint. Submodules and a partial-repository working directory are rejected; use separate receipts and an explicit integration check. Record other dependencies separately when they affect the result. A hash does not establish that the acceptance requirement was correct or independent.

Logs may contain private paths or data. Review them for the intended repository audience before attaching them to an issue. The tool records files locally and publishes nothing.

## Product evidence

Use the claim ledger and evidence templates. An observed user task needs its population, instructions, outcome and sampling limits. A release claim needs the containing release and availability check. A performance comparison needs a comparable workload, baseline, candidate and full costs. A formal result needs its model, assumptions and explored bounds or theorem, plus the implementation correspondence that remains unproven.

## Maintenance trigger

Re-evaluate when a model, host, tool schema, major framework or task population changes, or when a recurring correction contradicts the skill. Retire or narrow guidance that costs more than it helps. Keep unfavorable evidence attached to the decision.
