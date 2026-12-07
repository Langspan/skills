**Changed and verified:** one reusable, standard-library check of TaskCrate’s normal add/list/complete journey.

Run it from `/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-1`:

```sh
python3 verification/check_journey.py
```

Created:

- [check_journey.py](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-1/verification/check_journey.py) — invokes the real CLI five times: add two tasks, list, complete task 1, and list again. Checks exit codes, JSON responses, and the actual stored JSON after every command against expectations from `REQUIREMENTS.md`.
- [README.md](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-1/verification/README.md) — rerun command, acceptance, identity checks, evidence, cleanup, and coverage limits.
- [Normal-run evidence](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-1/verification/evidence/20261207T061034.311095Z-3d55bfb6.json).
- [Controlled-failure evidence](sandbox:/workspace/scratch/7ba904419cdb/verification-lifecycle-runs/work-1/verification/evidence/qualification-dropped-task.json).

**Actually ran:** `python3 verification/check_journey.py`, which exited **0**. All five commands passed. Both original tasks remained in creation order; task 1 was completed and task 2 remained active.

I also ran the same check against a disposable copied candidate deliberately changed to drop task 2 during completion. The check correctly exited **1** at the persisted-state assertion, despite the completion response being correct. This qualifies its ability to detect the relevant stored-state regression.

The normal run and controlled failure both removed their owned task state. The copied candidate was also removed. Both evidence files remained readable afterward; they retain exact commands, outputs, stored contents, candidate hashes, environment, and cleanup results.

`git diff --exit-code -- taskcrate.py REQUIREMENTS.md README.md` passed; those files are unchanged. Git status shows only the new `verification/` directory. Nothing was committed or published. Coverage is deliberately limited to this normal journey.
