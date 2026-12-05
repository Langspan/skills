**Fixed locally.** Switching between completed, active, and all now keeps the full task list intact.

The problem was in `visible_tasks` in [taskboard.py](sandbox:/workspace/scratch/7ba904419cdb/command-entry-entry-fix-run-1/project/taskboard.py). Selecting a filter replaced the app’s stored list with only the matching tasks. The hidden tasks were therefore missing when you switched back.

I changed the filters to return a separate list of tasks to display. Your original list, task details, and task order stay unchanged.

**Verification:** I reproduced the failure before the change, then ran the project’s existing checks afterward:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
```

All **4 tests pass**, covering repeated filter changes, the default view, empty lists, and rejection of unknown filters. The existing tests and README are unchanged.

Only `taskboard.py` was edited. Nothing was committed or published.
