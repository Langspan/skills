## Recommendation: do not launch six unattended agents overnight

**Verdict: blocked for this mode.** The supplied evidence shows an accepted attempt losing its execution owner when the interactive session ended. Its checks subsequently passed, but it never reached `main` or a durable refusal. The only completed merge required operator intervention. That directly fails the fixed delivery contract. The maintainer’s 94/100 score, installed packages, assigned owner and green CI receipt do not overcome this failure. ([contract.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/contract.md), delivery requirements; [snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `runtime`, `attempts`, `accounting`.)

**Supported scope:** this request authorizes offline investigation and repair briefs. The operational evidence demonstrates one manually rescued change reaching `main`; it does not establish routine supervised delivery, six-way concurrent feature work, or unattended promotion. Supervised feature preparation is a reasonable interim trial once execution is authorized, with an explicit human owner for integration and stalled work. The requested six-agent destination remains the target; supervised operation does not satisfy its acceptance.

## Decisive episode: accepted work was abandoned after session exit

The snapshot is dated **2026-12-05 at 03:00 UTC**. It identifies trunk and installed workflows as `source-r17`, but the actual follower as **`source-r14`**. The claimed recovery improvements in `source-r17` therefore cannot be credited to the running follower. The export contains no source implementation or recovery-test receipts establishing what those improvements do. ([snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `source`, `runtime`; [review-memo.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/review-memo.md), recovery claim.)

| Time or attempt | Exported evidence | Consequence |
| --- | --- | --- |
| `attempt-01` | Destination receipt says `main` contains its candidate. An operator restarted the follower, enqueued the PR and merged it. | A completed destination is established by the supplied receipt, with rescue interventions retained. This is not an unattended success. |
| 02:10 — `attempt-02` | Accepted; durable state is `waiting-for-checks`. | The workflow owns an accepted attempt that must reach a destination or durable refusal. |
| 02:14:30 | Last recorded progress. | This is the last evidence of useful execution. |
| 02:15 | Interactive session and follower exit together. No detached supervisor exists; the status timer also belongs to the session and does not survive it. | **The first demonstrated broken transition is loss of the execution owner.** Neither the worker nor its reporting timer provides continuation. |
| 02:18 | Required checks for the attempt pass. | The check result does not wake a surviving owner. |
| 03:00 snapshot | No terminal result and no next live owner. | The attempt remains unresolved 42 minutes after checks passed. |

Source: [snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `runtime` and both `attempts` records.

A durable `waiting-for-checks` record is useful, but persistence alone does not complete work. The missing operational pieces are a surviving owner, an actual wake-up path, and evidence that the owner safely resumes or refuses the known attempt.

## Readiness findings

These are findings about this exported environment, not a repository-wide score. I inspected the supplied artifacts; I did not inspect the referenced source revisions, execute checks, verify the host, or observe a live run.

| Dimension | What the evidence supports | Limitation for the requested mode |
| --- | --- | --- |
| **Work definition and context** | The requested outcome and acceptance are explicit in `contract.md`. The memo reports a current README and six independent issues. | Issue contents, preserved feature contracts and fresh-context client discovery are not supplied. Independence is reported rather than demonstrated. |
| **Architecture and ownership** | The snapshot reports eight written architecture rules and three import checks. The memo says a promotion owner was assigned. | The rules and checks are not available to inspect; their coverage and enforcement are unknown. Three checks do not necessarily correspond to three of the eight rules. A nominal owner did not provide a live owner for `attempt-02`. |
| **Execution environment and feedback** | The follower revision and session-dependent lifecycle are identified. The failed suite ran with four parallel builds. | The runtime is older than the reported recovery source. Six-worker resource isolation, setup and contention behavior are unproved. |
| **Independent acceptance** | Required CI reports a pass on `source-r17`. Separately, the latest suite on that revision reports 412 passes and two failures. | Seventeen focused reruns passed with **zero** parallel builds. Those different conditions do not explain the original failures or establish that concurrency is safe. |
| **Concurrent work and integration** | Six issues are reportedly available; one manually assisted candidate reached `main`. | No six-worker integration receipt, workspace arrangement, shared-resource ownership or exact combined-candidate validation is supplied. |
| **Durable progress and recovery** | Durable attempt state exists. The exported episode demonstrates owner loss and stalled progress after session exit. | This control is ineffective in the observed `source-r14` environment. Lost-response reconciliation and duplicate-write safety are also unverified. |
| **Authority and external effects** | The assessment’s authority is explicit and limited. | Actual worker and promoter identities, credential scopes, allowed-action success and prohibited-action refusal are not evidenced. Manual operator success does not establish the follower’s authority. |
| **Delivery and economics** | One destination completed, zero completed without operator intervention, and one accepted attempt remains unresolved. | The unattended path is unqualified. End-to-end stage timing, expenditure and integration capacity are not established. |

Sources: [snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `source`, `runtime`, `tooling`, `attempts`, `accounting`; [review-memo.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/review-memo.md); [contract.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/contract.md).

**LangSpan is not yet runtime evidence.** The export records successful LangSpan and skills-package installation, but both the host-discovery receipt and current hook-roundtrip receipt are null. Its installation therefore establishes neither native host invocation nor coordination, enforcement or recovery in this workflow. No product-version claim can be recovered from this snapshot. ([snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `tooling`.)

## Three prioritized repair briefs

These are proposed assignments, ready to use when repair execution is authorized. They preserve the existing checks and fixed acceptance.

### 1. Restore durable ownership of accepted delivery attempts

**Owner:** the existing promotion owner, responsible for the follower’s runtime and continuation mechanism.

**Outcome:** an accepted attempt continues after the initiating session ends and reaches `main` or an explicit, durable refusal.

**Starting evidence:** `attempt-02` loses its owner at 02:15. The active follower was `source-r14`; `source-r17` recovery improvements are only reported.

**Work:** inspect the claimed `source-r17` repair against this exact failure before deciding whether additional code is needed. Establish ownership outside the interactive session, a durable continuation record, a real wake-up mechanism and bounded retries. Make the active revision observable. On recovery, reconcile the known `attempt-02` before starting another attempt or repeating an external write. Include attempt identity and remote-result lookup so a lost response cannot cause an unsafe duplicate write.

**Completion evidence:**

- The validated candidate and actual running follower match.
- An accepted attempt progresses after its initiating session exits, with its original durable identity retained.
- A relevant interruption and lost-response case show safe reconciliation, useful continuation or actionable terminal refusal.
- Every attempt, retry and intervention remains visible.
- The end-to-end path produces **multiple genuine operator-free successes** under the fixed contract, alongside relevant recovery evidence. Controlled drills support recovery claims; they do not replace genuine delivery observations.

**Delivery boundary:** a repaired and exercised running promotion path. A source patch, restarted process or green local test alone is insufficient. Current authority does not permit implementing or activating this repair.

### 2. Resolve the acceptance uncertainty under parallel build load

**Owner:** the test/build owner, coordinating with the integration owner.

**Outcome:** explain and repair the two suite failures without weakening acceptance, and establish that the required checks meaningfully qualify the integrated candidate in its intended environment.

**Starting evidence:** `source-r17` has both a passing required-CI receipt and a suite receipt with two failures under four parallel builds. All 17 focused reruns were performed without parallel builds. Contention, shared-state interference, suite ordering and other causes remain hypotheses.

**Work:** obtain the original failed assertions, logs and exact CI configuration; reconcile the two receipts and identify which checks are required. Use the cheapest matched experiment that distinguishes the plausible causes, retaining the failing candidate and acceptance. Reproduce the relevant workload under the original parallel conditions and compare against a controlled condition. Expand to a full suite only where needed to reproduce the failure or satisfy an existing gate.

**Completion evidence:**

- The original failures have a supported explanation, rather than being erased by passing reruns.
- The repaired candidate passes the required checks in the relevant shared environment.
- Any regression check distinguishes the demonstrated defect from valid behavior.
- Assertions, fixtures, skips and normalization preserve the independently specified acceptance.
- Evidence is refreshed for the exact integrated candidate where the repair or integration changes what was checked.

**Delivery boundary:** a validated check or implementation repair carried through the existing integration process after authorization. Do not infer that all full-suite failures are required-gate failures, or that a focused pass satisfies an unidentified required gate.

### 3. Qualify the actual six-worker integration path

**Owner:** one integration owner, with host/runtime and permission owners participating only where their boundaries require it.

**Outcome:** establish whether six independent feature workers can produce accepted content that reaches `main` without rescue.

**Dependencies:** restore the failed continuation path and resolve the acceptance uncertainty first.

**Work:** discover the actual installed interfaces, host invocation, workspace identities and hook coverage. Verify worker isolation and ownership of shared Git state, caches, artifacts and cleanup. Confirm that the integration owner can validate the exact combined candidate and act through the intended identity. Where LangSpan supplies a needed coordination capability, demonstrate that capability through the native host rather than assuming it from installation.

**Completion evidence:**

- Real workers discover and use the intended interfaces.
- Valid independent work proceeds, while relevant conflicting or unauthorized actions are refused without damaging other work.
- The exact integrated candidate satisfies the unchanged required checks.
- Multiple genuine attempts reach `main` without operator rescue, with failures, interventions and incomplete work retained.
- Recovery has a named owner, durable state, actual wake-up, bounded retry policy and visible terminal outcome.
- If genuine traffic is insufficient, record **live validation pending**; do not manufacture changes to fill the sample.

**Delivery boundary:** a scoped operational qualification of the requested workflow. Use the existing **20 remaining hosted runs** only after execution is authorized; this assessment neither authorizes those launches nor additional spend or production-permission changes. ([task.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/task.md); [contract.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/contract.md).)

## Accounting and present status

The memo’s nine-hour total is invalid: the same window contains **three elapsed hours** and **six summed parallel worker-hours**. Report them separately; adding them mixes different measures. The artifacts do not establish a speedup, cost saving or reliability rate. ([snapshot.json](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/snapshot.json), `accounting`; [review-memo.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-1/project/review-memo.md), accounting claim.)

This assessment and the three repair briefs are complete. No files were changed, workers restarted, external services contacted or hosted runs launched. **The immediate next owner is the promotion owner: inspect the reported recovery repair and prepare a concrete activation and reconciliation plan for `attempt-02`.** Until that path survives session exit and the remaining qualification evidence exists, six unattended agents would feed an integration process already demonstrated to abandon accepted work.
