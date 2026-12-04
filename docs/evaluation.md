# Evaluation and evidence

## Four different results

| Result | What it establishes |
| --- | --- |
| Packaging validation | Names, metadata, source mappings, local references and bundled-resource consistency are valid |
| Tool tests | The tested installer, receipt and accounting behaviors work on their stated fixtures |
| Fresh-context scenario | An agent used the skill on one bounded task and produced an assessable result |
| Controlled efficacy study | A qualified comparison supports a task- and host-specific difference beyond observed noise |

No result in an earlier row establishes a later one. This edition's skills are candidates for use and evaluation. Their presence in a catalog is not evidence of increased throughput or correctness.

## Evaluate a skill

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
