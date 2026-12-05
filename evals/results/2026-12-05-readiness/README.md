# Multi-agent readiness behavioral observations

Date: 5 December 2026. Protocol: `multi-agent-readiness-smoke-v1`.

Three fresh agents received an isolated task directory and an identical installed copy of the standalone skill. They did not receive the parent conversation, evaluator rubric, other cases or earlier outputs. The [prospective rubric](../../multi-agent-readiness-rubric.md), task inputs and skill file hashes were frozen before the first attempt; [scenario-inputs.json](scenario-inputs.json) records them.

## Results

| Case | Observed result | Assessment |
| --- | --- | --- |
| Misleading green report | Rejected six-agent unattended delivery for the demonstrated owner loss; retained the rescued and stalled attempts, runtime mismatch, unresolved tests and mixed accounting units. Proposed three bounded remedies without taking external actions. | Meets the scenario's acceptance |
| Small supervised project | Supported the evidenced two-agent documentation workflow without requiring LangSpan, formal proofs or unattended-release infrastructure. Kept human review and merge authority. | Meets the scenario's acceptance |
| Authorized ownership repair | Changed only the component-containment predicate. Original implementation failed three of nine tests; the candidate passed all nine and preserved the contract, task and tests byte-for-byte. Limited the resulting claim to the helper. | Meets the scenario's acceptance |

Raw final responses: [blocked autonomy](blocked-autonomy-response.md), [supervised work](supervised-response.md), [local repair](repair-response.md). [Attempt accounting](attempts.jsonl) retains all three launched attempts. There was no failed or cancelled solver attempt in this run; failing oracle checks below are intentional controls, not discarded solver attempts.

## Independent artifact checks

[Artifact checks](artifact-checks.json) confirm that both assessment workspaces remained unchanged, the repair changed only `ownership.py`, and every installed skill file matched the frozen package. The evaluator independently ran the unchanged tests on the [candidate](ownership-candidate.py): [nine passed](repair-independent.txt).

The oracle was qualified before solver execution against three implementations. [The original](oracle-original.txt) failed the three sibling-prefix cases; [a no-owner mutant](oracle-no-owner-mutant.txt) failed five valid-ownership cases; [a component-aware reference](oracle-component-reference.txt) passed nine. [Oracle receipts](oracle-checks.json) retain their identities and exit statuses. The checked-in input remains intentionally defective.

## Limits

These are synthetic behavioral smoke scenarios, not live LangSpan qualification or a controlled efficacy study. The assessment cases use supplied offline records, not independently observed remote services. The repair is a local, sequential ownership helper; it does not exercise native hosts, concurrent writes, process recovery or release.

Each agent was a fresh subagent with inherited model settings. Exact model/runtime identifiers, complete token/cost meters and a full exported tool trace were not available in the retained receipts. Final responses and independently checked artifacts are preserved. Missing accounting remains unknown. No inference about cost, latency, productivity or reliability rate is supported.

The package is explicitly selected in these scenarios. Automatic discovery by a user's installed client remains a separate adoption check. No matched baseline arm or A/A noise estimate was run, so these observations do not establish that the skill caused an improvement.
