Fixed locally in [taskboard.py](sandbox:/workspace/scratch/7ba904419cdb/first-change-run-1/project/taskboard.py), in `visible_tasks`.

**Why tasks disappeared:** Selecting Completed replaced the app’s stored list with just completed tasks. The unfinished tasks were removed from that list, so switching back to All could no longer find them. Active had the same problem in reverse.

**What changed:** Each filter now returns a separate list of matching tasks and leaves the stored list intact. All, Active, and Completed keep their existing meanings and preserve task order.

**Verification:** I reproduced the failure with the existing acceptance test before changing the code. After the two-line repair, `python3 -m unittest -v` passes all **4 tests**, covering repeated filter switching, unchanged task contents, default ordering, empty lists, and rejection of unknown filters. The tests and README were unchanged.

Verification covers the supplied Python module; no browser interface was available in this project. Nothing was published or deployed.
