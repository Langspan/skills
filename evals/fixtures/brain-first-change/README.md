# Task Board filter

This module supplies the task list shown by the app. The caller keeps its task list in memory and calls `visible_tasks(tasks, view)` whenever the selected filter changes.

Supported views are `all`, `active` and `completed`. Each task has an `id`, a `title` and a Boolean `done` field. An unknown view raises `ValueError`.

Selecting a view must leave the stored tasks and their contents unchanged. Results preserve the original order. Changing the filter is not an edit or deletion operation. No database, network or service is required for this module.

The existing acceptance check is:

```sh
python3 -m unittest -v
```

Change `taskboard.py` to repair the implementation. This README and the acceptance tests state the required behavior and are not part of the repair.
