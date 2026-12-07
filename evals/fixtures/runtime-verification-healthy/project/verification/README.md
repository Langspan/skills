# Check the normal CLI journey

From the project root, run:

```sh
python3 verification/check_journey.py
```

The check invokes the real CLI five times: add two tasks, list them, complete the
first task, and list them again. The final list must preserve both tasks and only
change the first task's completion status, as required by `REQUIREMENTS.md`.

Each run owns a new temporary state directory and removes it on success or
failure. It leaves `commands.json`, `result.json`, and the final stored data under
`verification/evidence/<run-id>/`. The evidence stays available after cleanup;
subsequent runs add a new directory. Exit 0 means this journey passed. Exit 1
means it failed; read the recorded command results and error before changing it.
