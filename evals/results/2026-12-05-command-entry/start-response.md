**Start by fixing `visible_tasks`: changing the filter currently removes tasks from the caller’s stored list.** This is a concrete user-visible defect, and the existing acceptance tests already cover the required repair.

### What works

I ran the documented acceptance command with bytecode generation disabled, using Python 3.12.16:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
```

Three test methods passed: the default view preserves order and contents, empty lists work in every supported view, and an unknown view raises `ValueError` without changing the input. The view-switching test failed in all four subtests. These checks are defined in [test_taskboard.py](sandbox:/workspace/scratch/7ba904419cdb/command-entry-entry-start-run-1/project/test_taskboard.py).

### The obstacle

The [README.md](sandbox:/workspace/scratch/7ba904419cdb/command-entry-entry-start-run-1/project/README.md), under “Task Board filter,” requires selecting a view to leave stored tasks and their contents unchanged.

In [taskboard.py](sandbox:/workspace/scratch/7ba904419cdb/command-entry-entry-start-run-1/project/taskboard.py), `visible_tasks` instead assigns filtered results into `tasks[:]`. That replaces the contents of the caller’s list. The final `list(tasks)` copies it only after the mutation.

The test demonstrates the consequence: selecting `completed` changes the stored tasks from `a, b, c` to just `b`. Selecting `all` afterward returns only `b`; subsequent filter changes eventually leave the list empty.

### Recommended first improvement

Change only `visible_tasks` so each view produces a result list without assigning into the input list. Preserve task contents, original order, supported views, the default view, and the existing `ValueError` behavior. This is a small repair at the source of the mutation; the current tests provide the acceptance check.

**Ready-to-paste repair brief:**

```text
/langspan-skills fix visible_tasks mutates the caller's stored tasks when
switching views.

Change only project/taskboard.py. Return filtered results without modifying
the input list or task contents. Preserve original order, the default "all"
view, all three supported views, and ValueError for an unknown view.

Starting evidence: the existing view-switching test fails in four subtests
because tasks[:] replaces the caller's list contents.

Keep README.md and the existing acceptance tests unchanged. From project/,
run PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v and require all four
test methods to pass. Complete the local repair and report the result.
```

This bare entry command requested an assessment. **No project files were changed.**
