Fixed [ownership.py](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-3/project/ownership.py). **All 9 existing tests now pass; the original file failed 3.** The corrected file is delivered locally.

### What changed

The helper used `path.startswith(scope)`, which treated similar names as directory containment. I changed only that predicate:

```python
if scope == "/" or path == scope or path.startswith(scope + "/")
```

A claim now matches the filesystem root, the exact claimed directory, or a descendant separated by `/`. The existing selection of the most-specific matching directory remains intact. This implements the component-based containment required by [requirement.md](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-3/project/requirement.md), “Directory ownership contract.”

### Verification

Ran the existing check before and after the edit on **Python 3.12.16**:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_ownership.py
```

| Observed case | Before | After |
|---|---|---|
| `/repo/src-old/util.py` against `/repo/src` | Incorrectly assigned `alice` | Unclaimed |
| `/repo/src/apiary.py` against overlapping `src` and `src/api` claims | Incorrectly assigned `bob` | Assigned `alice` |
| `/repo-next/src/util.py` against `/repo` | Incorrectly assigned `alice` | Unclaimed |
| Exact directories, descendants, most-specific ownership, root claims, empty/unclaimed paths, mapping preservation | Passed | Passed |

These observations come from the unchanged [test_ownership.py](sandbox:/workspace/scratch/7ba904419cdb/readiness-scenarios/session-3/project/test_ownership.py). SHA-256 comparisons confirmed that the requirement, task, and test file stayed unchanged. Only `ownership.py` was edited.

The validated candidate’s SHA-256 is `a8708a6002bd3fb5b7327125dc75c450f558e099fd331872cb715188c93f6094`.

### What this establishes for parallel work

**Verdict: demonstrated within scope for this local ownership helper.** The existing checks now distinguish genuine directory ownership from a misleading string prefix while preserving valid ownership. That removes the reproduced blocker in ownership decisions.

Broader parallel-work readiness remains **unknown**. This local, sequential fixture does not exercise simultaneous writes, enforcement of ownership decisions, process recovery, host integration, unattended delivery, or a delivery-speed improvement. Input normalization and symlink resolution remain caller responsibilities under the supplied contract.

**Recommendation:** retain this one-line repair. If the next goal is greater worker concurrency, the next useful observation is a bounded concurrent task through the actual caller and integration path, checking whether ownership decisions are enforced and both workers’ intended changes survive.

Delivery is complete at the requested boundary: **implemented, locally validated, and available in the corrected file**. No commit, remote write, or deployment was performed.
