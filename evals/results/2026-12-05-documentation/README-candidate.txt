# QueueNote

QueueNote 1.4.0 summarizes job statuses from a local JSON file. It reports the total number of jobs and how many passed, failed, or remain pending. Each run prints one summary and exits without contacting a service or writing files.

## Quickstart

You need **Python 3.10 or newer**. QueueNote uses only the Python standard library, so no additional dependencies are required. Run it directly from this checkout; this snapshot has no published package-manager installer.

From the checkout directory containing `queuenote.py`, summarize the bundled example:

```sh
python3 queuenote.py summary examples/jobs.json
```

Output:

```text
total=4 passed=2 failed=1 pending=1
```

These counts correspond to the four jobs in [the example input](examples/jobs.json). Text is the default output format, with fields ordered as `total`, `passed`, `failed`, and `pending`.

## Use JSON output or your own input

To get the same counts as JSON, specify `--format json`:

```sh
python3 queuenote.py summary examples/jobs.json --format json
```

Output:

```json
{"failed": 1, "passed": 2, "pending": 1, "total": 4}
```

Both formats report the same four integer counts. Use `--format text` to select text output explicitly.

To summarize your own file, replace `examples/jobs.json` in either command with its path. The file must contain a JSON array of records, each with a `status` field set to `passed`, `failed`, or `pending`. QueueNote counts each record once.

## Check the interface and release scope

Display the version or command help:

```sh
python3 queuenote.py --version
python3 queuenote.py --help
python3 queuenote.py summary --help
```

The supplied release reports `QueueNote 1.4.0` and supports one-shot summaries only. It has no `watch` command. The [watch proposal](proposal.md) describes an unimplemented idea; neither its interface nor its behavior is committed. See the [release contract](release-requirement.md) for the intended behavior of this snapshot.

## Recorded benchmark

The [historical benchmark](benchmark.json) records three samples per version for summarizing the same in-memory list of 1,000 jobs once:

| Version | Median duration |
| --- | ---: |
| 1.3.0 | 8.0 ms |
| 1.4.0 | 8.6 ms |

The median duration for 1.4.0 is **7.5% higher** in these samples. The measurements were recorded on one developer laptop using Python 3.12 and exclude process startup. They do not establish cross-machine or end-to-end CLI performance. These are historical results, not a new benchmark run.

## License

QueueNote uses the [MIT License](LICENSE).
