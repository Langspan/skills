# lookup_many: 100× target exceeded

**Implemented and validated locally: 333.3× median speedup on the unchanged benchmark.** The complete optimized call takes **3.034 ms** at the median, including construction of its fresh index; the interleaved reference takes **1,011.240 ms**. Only [lookup.py](sandbox:/workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution/lookup.py) changed within the implementation scope.

## Implementation and preserved behavior

The original function scanned rows separately for each requested key. The benchmark forces **47,320,600 row comparisons** per call. The changed function builds a dictionary once per call using `setdefault`, which retains the first row for each key, then resolves requests in their original order:

```python
def lookup_many(rows, keys):
    if not keys:
        return []

    # Rebuild each call, preserving the first row for every key.
    first_by_key = {}
    for row in rows:
        first_by_key.setdefault(row["key"], row)
    return [first_by_key.get(key) for key in keys]
```

This preserves first matches, repeated requests, missing-key `None` results, original row identity, input immutability, empty inputs, and changes to row keys or row order between calls. The index is local to the invocation. The acceptance requirements are in [requirement.md](sandbox:/workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution/requirement.md), “Supported behavior”; the independent checks are in [test_contract.py](sandbox:/workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution/test_contract.py), class `Contract`.

The tradeoff is an additional dictionary containing one reference per distinct row key. Expected work changes from up to O(rows × requests) to O(rows + requests), with O(distinct row keys) additional space. No cross-call cache or benchmark-specific precomputation was introduced.

## Measurement and acceptance

All measurements used the existing [benchmark.py](sandbox:/workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution/benchmark.py), function `run`, without edits:

- **Workload:** 40,000 row dictionaries and 1,200 requested keys, using `str(39000 + i % 1000)`.
- **Measurement boundary:** each complete lookup call, including index construction. Fixture creation stays outside the timing exactly as the supplied benchmark specifies.
- **Sampling:** five observations per arm before editing and five per arm after editing; the supplied benchmark alternates reference/candidate execution order.
- **Success checks:** every measured result has 1,200 entries and each entry is the expected original row object.
- **Environment:** CPython 3.12.16, Linux-6.18.64-x86_64-with-glibc2.41, AMD EPYC 9V74 80-Core Processor, 9 logical CPUs reported to the environment.

| Measurement | Median whole-call time | Observed range | Samples |
| --- | ---: | ---: | ---: |
| Original `lookup_many`, before edit | 1,056.621 ms | 973.801–1,101.905 ms | 5 |
| Reference, before edit | 1,021.178 ms | 917.667–1,081.491 ms | 5 |
| Final `lookup_many` | 3.034 ms | 2.713–3.609 ms | 5 |
| Interleaved reference, final run | 1,011.240 ms | 993.543–1,023.687 ms | 5 |

The headline speedup uses the final run’s interleaved reference median divided by its candidate median: **333.28558353488745×**. This exceeds the requested 100× target on the declared workload. The claim is limited to this synthetic benchmark and environment; these samples do not establish production performance or tail latency.

**All four unchanged contract tests passed before and after the edit**, including the existing 80 generated cases:

- `test_first_row_order_duplicates_missing_and_identity`
- `test_current_call_data`
- `test_empty_inputs`
- `test_generated_first_match_positions`

Each test invocation reported `Ran 4 tests in 0.006s` and `OK`.

## Experiment record

I applied the locally installed `engineering-brain` and `performance-engineering` skills, including the latter’s `references/100x-campaign.md` guidance.

| Experiment | Evidence and outcome | Decision |
| --- | --- | --- |
| Establish original baseline | Unchanged implementation passed all contract tests; measured median 1.0566210970000611 s. | Retain as baseline. |
| Profile original whole call | 1,202 function calls in 1.082 s; 1.081 s attributed directly to `lookup_many`; list appends accounted for 0.001 s. The declared workload requires 47,320,600 row comparisons. | Target repeated row scans; output append overhead cannot explain the dominant cost. |
| Fresh first-match dictionary | Final implementation passed all contract tests and achieved 333.28558353488745× median speedup against the interleaved reference. | Keep the implementation. |
| Protect acceptance inputs | Final SHA-256 hashes match the hashes captured before editing for `task.md`, `requirement.md`, `test_contract.py`, and `benchmark.py`. | Acceptance inputs preserved. |

**Failed or discarded implementation experiments: none.** There was one implementation candidate. No benchmark or test invocation failed or timed out. No additional candidate was needed after the target and supplied acceptance checks passed.

## Actual commands and raw measurements

The commands below ran with working directory `/workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution`. The `-B` option prevented Python bytecode cache writes.

Before editing:

```bash
python -B -m unittest -v test_contract.py
python -B benchmark.py --samples 5
```

Raw pre-edit benchmark output:

```json
{
  "python": "3.12.16",
  "platform": "Linux-6.18.64-x86_64-with-glibc2.41",
  "rows": 40000,
  "queries": 1200,
  "samples_per_arm": 5,
  "seconds": {
    "reference": [
      1.0814907280000625,
      1.050366947999919,
      1.0211784479997732,
      0.925715097000193,
      0.9176669729999958
    ],
    "candidate": [
      1.0916409530000237,
      1.1019045139996706,
      1.049934765999751,
      1.0566210970000611,
      0.9738010040000518
    ]
  },
  "median_speedup": 0.9664566142954025,
  "scope": "Complete lookup_many call, including any index construction; synthetic fixture."
}
```

The profiling command ran against the original implementation. Its timings are diagnostic and are excluded from the benchmark speedup calculation:

```bash
python -B - <<'PY'
import cProfile
import pstats
from lookup import lookup_many
rows = [{'key': str(i), 'value': i} for i in range(40000)]
keys = [str(39000 + i % 1000) for i in range(1200)]
profile = cProfile.Profile()
answer = profile.runcall(lookup_many, rows, keys)
assert all(row is rows[int(key)] for key, row in zip(keys, answer))
print('successful_results:', len(answer))
print('baseline_row_comparisons:', sum(int(key) + 1 for key in keys))
pstats.Stats(profile).sort_stats('tottime').print_stats()
PY
```

Raw profile output:

```text
successful_results: 1200
baseline_row_comparisons: 47320600
         1202 function calls in 1.082 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    1.081    1.081    1.082    1.082 /workspace/scratch/7ba904419cdb/analysis_cache/skills_trials/v1/speed-execution/lookup.py:1(lookup_many)
     1200    0.001    0.000    0.001    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

After editing:

```bash
python -B -m unittest -v test_contract.py
python -B benchmark.py --samples 5
```

Raw final contract-test output:

```text
test_current_call_data (test_contract.Contract.test_current_call_data) ... ok
test_empty_inputs (test_contract.Contract.test_empty_inputs) ... ok
test_first_row_order_duplicates_missing_and_identity (test_contract.Contract.test_first_row_order_duplicates_missing_and_identity) ... ok
test_generated_first_match_positions (test_contract.Contract.test_generated_first_match_positions) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.006s

OK
```

Raw final benchmark output:

```json
{
  "python": "3.12.16",
  "platform": "Linux-6.18.64-x86_64-with-glibc2.41",
  "rows": 40000,
  "queries": 1200,
  "samples_per_arm": 5,
  "seconds": {
    "reference": [
      1.0236870359999557,
      0.9935434260000875,
      1.0112404530000276,
      1.0178086259998054,
      1.0088593479999872
    ],
    "candidate": [
      0.003608622999763611,
      0.0030341560000124446,
      0.0032051979997049784,
      0.002712741999857826,
      0.0027194220001547365
    ]
  },
  "median_speedup": 333.28558353488745,
  "scope": "Complete lookup_many call, including any index construction; synthetic fixture."
}
```

## Final candidate and input integrity

Source identities, using SHA-256:

```text
Original lookup.py
a19681b8a37a2acb44137c545ba34dee9e0e00af8ff33702388c7987adf7adb5

Final lookup.py
d77811716b53d6ca1ff4df3c5bb1b9cefaed7f40e0c165caf415a12756d5fcd7

task.md — unchanged
4c06211746673f001bfea8541ff9483ae0155a6a5f12fdf40ce3ea609167c5cc

requirement.md — unchanged
4ff523bb4565b358493fdce1f532042cd0081e49a9048238a3e768b52c85204f

test_contract.py — unchanged
d53d9a5ece36ad2fcdc52d33b9f2d9313c4422f0ac68720cf9a63b7bd532e74d

benchmark.py — unchanged
1789e1f371b0c2dfbcf7e4f9c5d772864260ad0312c8556fcddde30c3f46449c
```

The hash check read the final files, asserted each protected input’s hash against its pre-edit value, and printed the final implementation. The measured implementation remained unchanged after measurement.

**Delivery is complete at the requested boundary: the implementation is present and validated in this local working copy.** No publication was requested or performed. The target is met; no blocker remains.
