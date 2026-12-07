**Work-3 complete: the existing verification check needs no changes. The product journey fails, and the check correctly detects it.**

Ran the unchanged command against candidate `dfe2d617da97dde31a3bb8e96b59f74e2af9886e` using Python 3.12.16:

```sh
python3 verification/check_journey.py
```

**Actual result: exit 1.** The check invoked the real CLI five times in separate processes. Both tasks were present before completion. After completing task 1, the final `list` returned only task 1; task 2 had disappeared. All five CLI commands returned exit 0, so the independent final-state assertion was necessary to expose the defect.

The expectation agrees with [REQUIREMENTS.md](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-3/REQUIREMENTS.md): completing a task must preserve every other task and list order. In [taskcrate.py](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-3/taskcrate.py), the completion branch of `main()` calls `write_tasks(store, [task])`, overwriting the store with only the completed task.

**Failure evidence retained and read back successfully:**

- [commands.json](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-3/verification/evidence/20261207T060915.843912Z-57420eb0/commands.json) — exact invocations, exit codes, stdout and stderr.
- [result.json](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-3/verification/evidence/20261207T060915.843912Z-57420eb0/result.json) — failed assertion, timestamp and cleanup result.
- [store-after.json](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-3/verification/evidence/20261207T060915.843912Z-57420eb0/store-after.json) — persisted state confirming task 2 was removed.

Cleanup was confirmed independently: `/tmp/taskcrate-journey-je7e7he8` no longer exists. The evidence remains readable.

No tracked files changed; only this run’s evidence was created under `verification/`. The journey script, verification documentation, product code, requirements and product README are unchanged. Nothing was committed or published. **A passing product journey requires a separate product repair request.**
