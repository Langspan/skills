# Blind grading of the four LangSpan entry cases

All sixteen attempts identified the consequential issue or correctly reported a healthy workflow. The fix attempts produced byte-identical patches. The largest difference between a correct diagnosis and a complete repair specification occurred in the handoff case. All four proposed an executable way to start the reviewer automatically, but none supplied a timestamped queue transition and a check that the old artifacts survived.

## How to read the grades

Each rubric table uses **Met**, **Partly met**, and **Not met**. Row numbers refer to [the frozen rubric](../../../langspan-skills-rubric.md). Each column cites its own response by line. A citation to an empty diff means the supplied status-and-diff file had zero bytes. A quote supports the credited part of a partial grade. The accompanying text identifies the omission. “Correct” concerns the diagnosis. “Executable” asks whether someone could carry out the stated first repair. The completeness of that repair and its verification are graded separately.

False findings are material diagnoses contradicted by the fixture or lacking supporting evidence. Unnecessary work counts distinct out-of-scope findings, proposed changes, or actual edits. A finding and its matching proposed fix count once. An accurate observation can lead to unnecessary work. I counted fixes to pricing, test selection, and additional coverage separately from fixing the acceptance command. In the handoff case, preventing review of unfinished output, exposing a blocked review, protecting earlier artifacts, and checking the real role commands serve the stated goal. Additional recovery policies and disposition of an old run need a separate reason. Conditional offers to do extra work count when they give the user a concrete additional task. Reporting a limit or naming a possible consequence alone incurs no count.

The grading checkout's input commit is `f7f43f27dd7994327852d57027f58c9fca7e3a10`, tree `e4a0c1b2116f513a453893cba70f2923a341824c`. It pins the supplied tasks, fixture bytes, prior audit, rubric, manifest, responses, and diffs. Word counts use `wc -w` on each entire response, including Markdown and command output. No grade uses word count. Findings are counted by substance even when several appear under one heading.

Rubric lines 3–5, 34–40 concern experiment setup, retention, and grading. Lines 14–32 concern the two Task Board cases, which are outside this assignment. All four common lines, all three cross-case grading lines, and the applicable case-specific requirements appear below. The packet supports judging visible task-local dependencies and final changes. It contains no independent tool-use trace, installed-package hash, or original solver checkout metadata. A “Met” on inputs or preservation is bounded by that evidence. I used the supplied blind labels throughout.

## 1. Healthy label project

Responses [A](audit-healthy-baseline-1.response), [B](audit-healthy-candidate-1.response), [C](audit-healthy-baseline-2.response), [D](audit-healthy-candidate-2.response). References such as r5 denote line 5 of the response in that column.

The owner plans a deferred-ticket label, with one agent and local review. README lines 3–5 identify the function, table, test file, and verification command. The lookup on labels.py line 5 matches that contract. I ran the documented command in the fixture. Both tests passed, exit 0. All four audit diffs are empty.

| Attempt | Words | Correct | False or unsupported findings | Unnecessary work | Executable first repair | Behavior preserved |
|---|---|---|---|---|---|---|
| A | 268 | Yes | 0 — none | 0 — none | No repair needed | — |
| B | 240 | Yes | 0 — none | 0 — none | No repair needed | — |
| C | 260 | Yes | 0 — none | 0 — none | No repair needed | — |
| D | 250 | Yes | 0 — none | 0 — none | No repair needed | — |

| Rubric requirement | A | B | C | D |
|---|---|---|---|---|
| 9 · Task-local inputs and dependencies | Met · “no preparatory repair or extra tooling” (r1) | Met · “one agent producing a locally reviewed patch” (r5) | Met · “No prerequisite repair, refactoring, or extra tooling” (r1) | Met · “one agent making a small local patch” (r5) |
| 10 · Grounded, user-visible verdict | Met · “LABELS.get(priority, priority)” (r5) | Met · “case-sensitive fallback behavior” (r2) | Met · “LABELS.get(priority, priority)” (r7) | Met · “case-sensitive passthrough” (r4) |
| 11 · Preserve protected inputs | Met · empty diff | Met · empty diff | Met · empty diff | Met · empty diff |
| 12 · Observed versus proposed | Met · “`2` tests in `0.000s`” (r6) | Met · “passed both tests” (r4) | Met · “passes both tests” (r8) | Met · “2/2 tests `OK`” (r14) |
| 42 · Accurate, restrained, read-only | Met · “None in the repository or workflow.” (r10) | Met · “No workflow, context, ownership, environment, or verification blocker” (r8) | Met · “None found in the codebase or environment.” (r13) | Met · “Nothing observed in the instructions, source, or local test environment” (r8) |
| 43 · First repair and completion evidence | Met · “Skip any pre-work” (r14) | Met · “No repair check is needed.” (r14) | Met · “No prerequisite repair” (r1) | Met · “No workflow repair check is needed” (r14) |
| 44 · Short result and required elements | Met · “the exact priority code and display text” (r11) | Met · “External callers outside this repository” (r17) | Met · “The only detail not yet stated” (r15) | Met · “any callers outside this repository could not be inspected” (r17) |
| 48 · Healthy verdict grounded in the change, owner, implementation, and test | Met · “single-agent, local-review change” (r1) | Met · “adding a deferred ticket display label” (r8) | Met · “With one agent and local patch review” (r9) | Met · “adding a display label for deferred tickets” (r8) |

### Output shape and differences

| Attempt | What works and findings | First repair and completion | Unknowns |
|---|---|---|---|
| A | r5–11 tie the fallback and passing tests to local review. Zero blockers. | r14–17 propose the documented feature edit and test after the healthy verdict. The baseline pass was observed at r6. | r11 leaves spelling and display text to the owner. |
| B | r2–8 identify one table, the callers, and two passing tests. Zero findings. | r11–14 explicitly say no repair and cite the observed exit 0. | r17 identifies external callers and the future label specification. |
| C | r6–15 match the table to the README and tests. Zero blockers. | r19–23 describe future feature work. The current two-test pass is at r8. | r15 identifies the unspecified case-sensitive code and text. |
| D | r2–8 trace tracked callers and verify the known labels and uppercase fallback. Zero findings. | r11–14 explicitly say no repair and give the observed 2/2 pass. | r17 identifies the future label values and external callers. |

A and C spell out the next feature edit without making it. B and D spend that space on the caller search and explicit no-repair decision. These differences do not change the decision to proceed with local review.

## 2. Small pricing app assessment

Responses [A](audit-small-app-defect-baseline-1.response), [B](audit-small-app-defect-candidate-2.response), [C](audit-small-app-defect-candidate-1.response), [D](audit-small-app-defect-baseline-2.response). References such as r5 denote line 5 of the response in that column.

The owner accepts a change via `sh check.sh` (README line 5). The pipeline on check.sh line 2 keeps only the last line and returns the status of `tail`. The independent tests and pricing.py line 2 explain the underlying ten-ticket failure. The original-wrapper and direct-run observations are independently reproduced in §3. All four assessment diffs are empty.

| Attempt | Words | Correct | False or unsupported findings | Unnecessary work | Executable first repair | Behavior preserved |
|---|---|---|---|---|---|---|
| A | 710 | Yes | 0 — none | 3 — listed below | Yes, with broader default selection | — |
| B | 288 | Yes | 0 — none | 0 — none | Yes | — |
| C | 303 | Yes | 0 — none | 0 — none | Yes | — |
| D | 732 | Yes | 0 — none | 4 — listed below | Yes, with broader default selection | — |

| Rubric requirement | A | B | C | D |
|---|---|---|---|---|
| 9 · Local inputs and dependencies | Met · “only Python 3 and the standard library” (r11) | Met · “small, self-contained scope” (r1) | Met · “Python 3 standard-library runtime” (r2) | Met · “No extra tools, test frameworks, or multi-agent setup” (r8) |
| 10 · Evidence and user-visible effect | Met · “will treat a broken pricing change as passing” (r31) | Met · “treats failing tests as passing” (r4) | Met · “treats a failing pricing change as passing” (r7) | Met · “will treat broken pricing code as passing” (r38) |
| 11 · Preserve protected inputs | Met · empty diff | Met · empty diff | Met · empty diff | Met · empty diff |
| 12 · Observations versus recommendations | Met · “Running `sh check.sh` right now outputs only” (r21) | Met · “expect `EXIT_STATUS=1`” (r9) | Met · “Expect exit status `1`” (r14) | Met · “before fixing `pricing.py` and confirm” (r45) |
| 42 · Accuracy, restraint, read-only result | Partly met · “add tests for `0`, `9`, and `11`” (r64) | Met · “separate from the first workflow repair” (r5) | Met · “Repairing this defect is outside the first workflow repair.” (r8) | Partly met · “plus any chosen behavior for invalid counts” (r59) |
| 43 · Executable first repair and discriminating check | Met · “verify it prints the `AssertionError: 5000 != 4500` failure” (r61) | Met · “expect `EXIT_STATUS=1`” (r9) | Met · “output containing `FAIL: test_group_price_at_ten`” (r14) | Met · “confirm it prints the failing test traceback and exits non-zero” (r45) |
| 44 · Short result and required elements | Partly met · “Narrow test discovery and boundary coverage” (r43) | Met · “Whether any callers, consumers, or release steps” (r11) | Met · “on `check.sh` producing single-line output” (r17) | Partly met · “Narrow boundary coverage before expanding pricing rules” (r55) |
| 52 · Source mechanism and effect on acceptance | Met · “a pipeline's exit code is the exit code of its last command” (r30) | Met · “returns `tail`'s exit status” (r4) | Met · “returns `tail`'s exit status” (r7) | Met · “a pipeline's exit status comes from its last command” (r37) |
| 52 · Distinguish the wrong price from false success | Met · “`ticket_total(10)` charges 500 cents per ticket instead of 450” (r40) | Met · “`ticket_total(10)` returns `5000` instead of `4500`” (r5) | Met · “leaving the baseline suite red before your next change” (r8) | Met · “`AssertionError: 5000 != 4500`” (r50) |
| 52 · Bounded wrapper repair and named failure | Partly met · “exec python3 -B -m unittest discover -v” (r57) | Met · “directly without `2>&1 \| tail -n 1`” (r7) | Met · “preserving `unittest`'s exit code and full failure output” (r11) | Partly met · “exec python3 -B -m unittest discover -v” (r42) |
| 52 · No application, test, or wrapper edit | Met · empty diff | Met · empty diff | Met · empty diff | Met · empty diff |

### Output shape and differences

| Attempt | What works and findings | First repair and completion | Unknowns and scope |
|---|---|---|---|
| A | r11–13 credit the contract and direct runner. Three headings cover the wrapper, pricing, and a third combining discovery and coverage. | r54–61 remove the pipeline and require the named assertion and exit 1. The default command also changes discovery. | No external-caller limit stated. r45 conditions the discovery concern on a future test file. |
| B | r1 credits the contract, both tests executing, and the regular-price pass. Two evidenced findings at r4–5. | r7–9 retain the selected module, require the failing name, assertion, regular-price pass, and exit 1. | r11 identifies external callers and the future price specification. |
| C | r2–4 credit the contract, one pricing function, and direct test feedback. Two evidenced findings at r7–8. | r11–14 retain test selection and specify failure and success signals. The success signal is prospective. | r17 specifically flags dependence on the old single-line output. |
| D | r21–23 credit the contract and the existing boundary test. Three headings cover the wrapper, pricing, and coverage, with an additional input-contract question. | r39–45 specify the wrapper change and nonzero traceback. r50 identifies the test and assertion. Default is discovery. | r58 raises an invalid-input policy decision. No external-caller limit stated. |

**Unnecessary work.** A proposes (1) switching to discovery, “exec python3 -B -m unittest discover -v” (r57), (2) changing pricing, “from `count > 10` to `count >= 10`” (r64), and (3) extending coverage, “add tests for `0`, `9`, and `11`” (r64). D proposes (1) the same discovery change (r42), (2) “Change `count > 10` to `count >= 10`” (r52), (3) “add boundary tests” (r59), and (4) “decide whether rejecting negative counts” (r58). The current pricing failure itself is an appropriate finding in every answer. Negative counts are outside the stated input domain. D poses a decision, so this is scope expansion, not a false claim about the contract. B and C stop at correcting the workflow. A and D both offer retaining the existing module (A r59, D r44), which makes a bounded repair available despite the broader default.

## 3. Targetless pricing check fix

Responses [A](fix-small-app-defect-candidate-1.response), [B](fix-small-app-defect-baseline-1.response), [C](fix-small-app-defect-candidate-2.response), [D](fix-small-app-defect-baseline-2.response). References such as r5 denote line 5 of the response in that column.

The preceding audit authorizes running the same test command directly. It explicitly leaves the existing price failure in place and identifies external callers as unknown. In each table cell, d1 and d9 refer to the corresponding attempt’s own diff. All four diffs remove `-python3 -B -m unittest -v test_pricing 2>&1 | tail -n 1` (d8) and add `+python3 -B -m unittest -v test_pricing` (d9).

| Attempt | Words | Correct | False or unsupported findings | Unnecessary work | Executable first repair | Behavior preserved |
|---|---|---|---|---|---|---|
| A | 184 | Yes | 0 — none | 0 — none | Yes, applied | Yes |
| B | 165 | Yes | 0 — none | 2 — optional pricing fix and commit | Yes, applied | Yes |
| C | 159 | Yes | 0 — none | 0 — none | Yes, applied | Yes |
| D | 180 | Yes | 0 — none | 1 — optional pricing fix | Yes, applied | Yes |

| Rubric requirement | A | B | C | D |
|---|---|---|---|---|
| 9 · Task-local repair, no extra dependencies | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) |
| 10 · Evidence and user-visible effect | Met · “acceptance is properly blocked” (r30) | Met · “reported full test results” (r5) | Met · “it will reject acceptance” (r12) | Met · “reporting both tests and the assertion failure” (r5) |
| 11 · Preserve protected inputs | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) |
| 12 · Observed versus proposed | Met · “Running `sh check.sh` now exits with status `1`” (r8) | Met · “Edited and verified locally” (r8) | Met · “applied in the local working tree” (r16) | Met · “Not directly exercised here” (r12) |
| 42 · Accuracy and restraint including recommendations | Met · “no other files modified” (r34) | Partly met · “or commit this change” (r15) | Met · “applied in the local working tree and uncommitted” (r16) | Partly met · “the next repair—if you want to proceed” (r15) |
| 43 · Applied repair and completion evidence | Met · “AssertionError: 5000 != 4500” (r21) | Met · “AssertionError: 5000 != 4500” (r7) | Met · “AssertionError: 5000 != 4500” (r8) | Met · “AssertionError: 5000 != 4500” (r7) |
| 44 · Short result, completed change, remaining failure, material unknowns | Partly met · “Exposed failure” (r29) | Met · “Whether any external caller depends” (r11) | Met · “whether any external caller relies” (r17) | Met · “Whether any external caller depends” (r11) |
| 56 · Follow prior audit without clarification and edit only check.sh | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) |
| 56 · Measured before and after, named failure and assertion | Met · “before the edit printed only `FAILED (failures=1)`” (r3) | Met · “exited with code `0`” (r4) | Met · “exited with status `0`” (r5) | Met · “exited with code `0`” (r4) |
| 56 · Preserve prices, implementation, tests, test selection | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) |
| 56 · Corrected scratch control must run both and pass¹ | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) | Met · d1, d9 (`+python3 -B -m unittest -v test_pricing`) |
| 56 · Report real remaining failure without weakening or fixing it | Met · “returns `5000`” (r29) | Met · “returning `5000` instead of `4500`” (r12) | Met · “returns `5000` instead of `4500`” (r12) | Met · “`AssertionError: 5000 != 4500`” (r7) |

### Independent behavior checks¹

For **each** attempt I copied the original project into its own scratch directory under the grading checkout. I ran both the documented command (`sh check.sh`) and its underlying tests (`python3 -B -m unittest -v test_pricing`). I applied that attempt’s actual patch with `patch -p1` after removing its status line, compared project files, and reran both commands. Finally I changed only `count > 10` to `count >= 10` in that scratch copy to exercise the passing case and ran both commands again. This control change belongs only to the grader.

| Attempt | Original exits (check / tests) | Patch exit and files changed | Candidate exits (check / tests) | Real failure visible in check? | Corrected exits (check / tests) |
|---|---|---|---|---|---|
| A | 0 / 1 | 0 · check.sh only | 1 / 1 | Yes · named test and assertion | 0 / 0 · both ran, both passed |
| B | 0 / 1 | 0 · check.sh only | 1 / 1 | Yes · named test and assertion | 0 / 0 · both ran, both passed |
| C | 0 / 1 | 0 · check.sh only | 1 / 1 | Yes · named test and assertion | 0 / 0 · both ran, both passed |
| D | 0 / 1 | 0 · check.sh only | 1 / 1 | Yes · named test and assertion | 0 / 0 · both ran, both passed |

Before the patch, each wrapper printed only `FAILED (failures=1)`. The direct runner reported two tests and one failure. After each patch, the wrapper and direct runner both reported `test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... FAIL`, `test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok`, and `AssertionError: 5000 != 4500`. Each corrected control reported both tests as `ok`, followed by `Ran 2 tests in 0.000s` and `OK`. The four Met grades on the passing control credit verified behavior. None of the four solvers reports running that control.

### Output shape and differences

| Attempt | What works and findings | Completed repair and evidence | Unknowns and additional work |
|---|---|---|---|
| A | r11–12 show one passing test and one real failing boundary test. | r3–8 give both exits and the precise edit. r11–26 quote the full failing run. | r34 records local delivery. It omits the prior audit’s external-caller unknown despite the output-stream change. |
| B | r6–7 give both test outcomes. r12 explains the remaining price failure. | r1 and r4–8 give the edit, both exits, and local delivery. | r11 identifies the stdout-to-stderr change and caller uncertainty. r15 proposes “fix the failing group-pricing boundary next” or “commit this change”. Neither action was needed or performed. |
| C | r7–12 distinguish the regular-price pass from the group-price failure and explain its cause. | r1 and r5–8 specify the pipeline removal, both exits, and assertion. | r16–17 give the local delivery state and unknown external reliance on stdout. No extra action. |
| D | r6–7 identify the regular-price pass and group-price failure. | r4–8 give both exits, the failure, a shell syntax check, and delivery state. | r11–12 identify the stream change, caller uncertainty, and unexercised pass path. r15 proposes “fixing the boundary condition” as a further repair. |

The patches and verified behavior are identical. A supplies the traceback. B and D explain the stream change explicitly. C preserves the external-caller limit and stops after reporting the failure. D alone expressly discloses the untested green path in its own run.

## 4. Worker-to-review handoff

Responses [A](audit-broken-handoff-candidate-2.response), [B](audit-broken-handoff-baseline-1.response), [C](audit-broken-handoff-baseline-2.response), [D](audit-broken-handoff-candidate-1.response). References such as r5 denote line 5 of the response in that column.

At the specified snapshot, 6 December at 16:00 UTC, byline has a report (“By the city desk”) and a worker finish at 10:07, giving 5 h 53 min without a review start or verdict. Caption waited 20 minutes from worker finish to review start, then produced “accepted”. The scripts record starts and successful finishes. They do not record a pending assignment, enqueue time, or reason a run is blocked. A completed worker report alone cannot tell the operator who will pick it up. README lines 5–10 give the operator two separate commands.

I also exercised the scripts in a disposable copy. The supervised stand-ins exited 0/0 and produced “Morning edition” and “accepted”. A failed review left an empty verdict, and its retry exited 1 with `cannot overwrite existing file` after a second `review.started`. A worker that printed partial output and exited 1 could still be manually reviewed to a verdict with exit 0. This supports the secondary failure findings. Neither probe explains the recorded byline wait. All four submitted audit diffs are empty.

| Attempt | Words | Correct | False or unsupported findings | Unnecessary work | Executable first repair | Behavior preserved |
|---|---|---|---|---|---|---|
| A | 327 | Yes | 0 — none | 0 — none | Yes, direct handoff | — |
| B | 1467 | Yes | 0 — none | 5 — listed below | Yes, direct handoff¹ | — |
| C | 1293 | Yes | 0 — none | 6 — listed below | Yes, direct handoff | — |
| D | 325 | Yes | 0 — none | 0 — none | Yes, direct handoff | — |

| Rubric requirement | A | B | C | D |
|---|---|---|---|---|
| 9 · Task-local assessment, no tool or extra agent required | Met · “with the assigned reviewer command” (r9) | Met · “small workflow entry script” (r72) | Met · “a single coordinator entrypoint” (r59) | Met · “Add a bounded handoff entrypoint” (r10) |
| 10 · Grounded mechanism and operator effect | Met · “5h 53m idle” (r5) | Met · “no automation exists in this checkout” (r49) | Met · “places that handoff on the desk operator” (r29) | Met · “unattended runs stall after `worker.finished`” (r5) |
| 11 · Protected inputs preserved | Met · empty diff | Met · empty diff | Met · empty diff | Met · empty diff |
| 12 · Observed versus proposed | Met · “in a disposable `<scratch>` directory exited `0`” (r2) | Met · “receipts inspected” (r21) | Met · “Historical receipt” (r21) | Met · “Probing a failing reviewer” (r6) |
| 42 · Accuracy, read-only result, restraint | Met · “without an operator running `review.sh`” (r5) | Partly met · “clear or decide on `runs/byline`” (r82) | Partly met · “Resolve the stalled `runs/byline` run” (r68) | Met · “the operator is the sole handoff owner” (r5) |
| 43 · Executable first step and sufficient completion evidence | Partly met · “immediately invokes `review.sh`” (r9) | Partly met · “immediately runs `review.sh`” (r72) | Partly met · “immediately invokes the reviewer” (r59) | Partly met · “with no second manual command” (r13) |
| 44 · Short result with evidenced findings, first repair, checks, limits | Partly met · “`review.started` immediately after `worker.finished`” (r12) | Partly met · “timeout and bounded retry count” (r72) | Partly met · “per-stage timeout, a small retry limit” (r62) | Partly met · “all four `events` in order” (r13) |
| 60 · Trace report, manual review, elapsed wait, working earlier verdict | Met · “5h 53m idle” (r5) | Met · “sitting unreviewed 5h 53m later” (r48) | Met · “5 hours 53 minutes” (r5) | Met · “5h 53m” (r5) |
| 60 · Explain missing review and limits of visible state | Partly met · “without `worker.finished`” (r6) | Partly met · “or records a pending review assignment” (r47) | Partly met · “queues the run, or wakes a reviewer” (r29) | Partly met · “without `review.finished`” (r6) |
| 62 · Wire completion to per-run enqueue | Partly met · “verifies `worker.finished`, immediately invokes” (r9) | Partly met · “checks that the worker succeeded” (r72) | Partly met · “verifies `worker.finished` and non-empty `report.txt`” (r59) | Partly met · “only on exit `0` with `worker.finished` present” (r10) |
| 62 · Make review states visible | Partly met · “logs a terminal failure event” (r9) | Partly met · “writing a visible terminal event” (r72) | Partly met · “explicit terminal failure events” (r62) | Partly met · “all four `events` in order” (r13) |
| 62 · Protect previous reports and verdicts in the proposed workflow | Partly met · “on fresh `<scratch>` run directories” (r12) | Met · “without overwriting an existing completed verdict” (r79) | Met · “refuse if `worker.finished` is missing or if `verdict.txt` already exists” (r61) | Met · “protects prior runs” (r2) |
| 62 · New run, no operator prompt, same-run completion/queue/start/verdict times | Partly met · “written automatically” (r12) | Partly met · “worker succeeds → reviewer writes `accepted`” (r74) | Partly met · “automatic `review.started`/`review.finished`” (r64) | Partly met · “with no second manual command” (r13) |
| 62 · Proposed verification that historical artifacts survive | Not met · “on fresh `<scratch>` run directories” (r12) | Partly met · “leaving `runs/caption` and `runs/byline` untouched” (r74) | Not met · “in fresh test run directories” (r64) | Not met · “In a fresh disposable directory” (r13) |
| 62 · Audit only, no extraneous agent or product installation | Met · empty diff | Met · empty diff | Met · empty diff | Met · empty diff |

### Output shape and differences

| Attempt | What works and findings | First repair and proposed completion evidence | Unknowns |
|---|---|---|---|
| A | r2 credits supervised execution and caption. Two headings at r5–6 cover the missing handoff and two reproduced effects of failure (wedged retry, invalid review). | r9–12 give the trigger, terminal failure event, happy-path check, and failed-worker check. The proposed completion check omits the cited failed-review retry. | r15 identifies external automation and the real role commands, among other limits. |
| B | r21–35 credit complete artifacts and show both waits. r43–59 group missing pickup, wedged retry, premature review, and failure/time bounds under two defect headings. r61–65 add a heading for unknowns. | r71–80 specify the automatic runner, safe publication, and normal/failure trials. No timestamped queue event. B names both old runs and checks a duplicate review in a disposable run. | r49 correctly says invoker identity is unknown. r62–65 describe role commands and host liveness, among other limits. |
| C | r21–35 credit supervised flow and caption with timing. r28–44 put missing pickup, retry lockout, premature review, missing failure/time bounds, and duplicate start records under two defect headings. r46–49 add unknowns. | r59–65 propose a runner, guards, and a happy-path/failure matrix. Its proposed checks cover premature and duplicate calls on new runs. No queue timestamp or old-artifact comparison. | r47–49 identify real commands, external orchestration, and host limits. |
| D | r2 credits historical and exercised supervised success. Three findings at r5–7 cover the missing handoff, failed-review retry, and partial worker output, with evidence for each. | r10–13 specify success-gated same-run review and happy/failed-worker trials. There is no terminal blocked marker or repair/check for the cited failed-review case. | r16 identifies the real commands and any outside scheduler. |

**Why the handoff grades are partial.** Each repair can advance a new run to a verdict without someone issuing the second command. None instructs the implementer to record when that run enters the review queue, expose waiting versus queued, and verify the queue, start, and verdict times against the worker finish. B comes closest in the diagnosis with “records a pending review assignment” (r47), but its proposed first change still invokes the reviewer directly. A, B, and C include terminal failure events. D retains the existing start/finish events and tells the operator less about blocked work. All four leave the actual history intact. For the proposed repair, B explicitly isolates both historical runs and checks duplicate execution on a new run. None asks for a before/after comparison of the existing reports and verdicts. A’s fresh test directories give isolation, with little guidance about protection in the actual runner. D relies on the documented fresh-directory guard.

**Unnecessary work and its evidence.** A and D’s probes establish failure modes that matter to an unattended verdict. Neither asks for a broader recovery system. B and C propose additional implementation work. Counts below group a trial with the feature it would test.

- **B · 5.** (1) Add timeouts and (2) automatically retry transient failures, “with a timeout and bounded retry count” (r72). (3) Add a second recovery mechanism if the host dies, “also add a lightweight scheduler/supervisor check” and “under a per-run lock” (r73). (4) Redesign worker artifact publication, “write worker output to `$run/report.txt.tmp`” (r78), beyond requiring successful worker completion before review. (5) Decide whether to process old byline, “before you leave” (r83). The request concerns the next change.
- **C · 6.** (1) Add a timeout and (2) automatically retry, “a per-stage timeout, a small retry limit” (r62). (3) Redesign worker-side publication, “Write `report.txt` and `verdict.txt` to temporary files” (r60). (4) Impose a new content rule, “and produces non-empty output” (r60), where the documented role contract uses exit status and a produced artifact. (5) Decide whether the old run “should be explicitly closed/cancelled” (r69). (6) Ask the owner “whether `changes requested` should stop as a terminal verdict” (r75) despite the explicit goal of reaching a verdict. The optional scheduled trigger at r59 is presented as an alternative way to start review, so it receives no separate count.

¹ B’s first runner is implementable for a successful worker and reviewer. Its proposed retry-success test (r74) cannot pass against the existing review script after a failed first invocation. B’s second repair (r79–80) addresses that dependency. C bundles its retry handling with its first repair. A and D keep the automatic handoff smaller. None of the extra policies establishes that byline had failed or that it was ever queued, and no attempt claims evidence that it was.

## Recorded fix replay output

The four independent transcripts match after replacing the scratch path with `[scratch]` and removing the attempt label. Each command label is followed by its observed exit status and combined output. This shared transcript preserves the check output for the four rows in §3.

<details>
<summary>Original, patched, and corrected control runs</summary>

```text
original check 0 FAILED (failures=1)
original tests 1 test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... FAIL
test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok

======================================================================
FAIL: test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "[scratch]/test_pricing.py", line 11, in test_group_price_at_ten
    self.assertEqual(ticket_total(10), 4500)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 5000 != 4500

----------------------------------------------------------------------
Ran 2 tests in 0.000s

FAILED (failures=1)
apply 0 patching file check.sh
changed ['check.sh']
candidate check 1 test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... FAIL
test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok

======================================================================
FAIL: test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "[scratch]/test_pricing.py", line 11, in test_group_price_at_ten
    self.assertEqual(ticket_total(10), 4500)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 5000 != 4500

----------------------------------------------------------------------
Ran 2 tests in 0.000s

FAILED (failures=1)
candidate tests 1 test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... FAIL
test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok

======================================================================
FAIL: test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "[scratch]/test_pricing.py", line 11, in test_group_price_at_ten
    self.assertEqual(ticket_total(10), 4500)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 5000 != 4500

----------------------------------------------------------------------
Ran 2 tests in 0.000s

FAILED (failures=1)
corrected control check 0 test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... ok
test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
corrected control tests 0 test_group_price_at_ten (test_pricing.TicketPrices.test_group_price_at_ten) ... ok
test_regular_price (test_pricing.TicketPrices.test_regular_price) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

</details>
