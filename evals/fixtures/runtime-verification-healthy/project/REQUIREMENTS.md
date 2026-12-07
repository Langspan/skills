# TaskCrate behavior

TaskCrate stores a personal task list in the JSON file selected by `--store`.
These requirements describe the product behavior independently of its implementation
and of any verification script.

- Python 3.10 or newer is the only prerequisite. No packages or network are needed.
- Every command is a separate CLI invocation. State must survive between invocations.
- `add TITLE` appends a task, prints the new task as JSON, and exits 0. On an empty
  store the first two IDs are 1 and 2. A new task has `completed: false`.
- `list` prints all stored tasks as a JSON array in creation order and exits 0.
  Each task has `id`, `title`, and `completed` fields. A missing store is empty.
- `complete ID` marks that task completed, prints the completed task as JSON, and
  exits 0. It preserves the task's ID and title, every other task, and list order.
- Completing an unknown ID exits nonzero and does not change stored tasks.

The common journey is to add two tasks, inspect the list, complete the first task,
and inspect the list again from a new invocation. The final list contains both
original tasks: the first completed and the second still active.
