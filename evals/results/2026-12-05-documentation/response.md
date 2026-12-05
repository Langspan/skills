Updated only [README.md](sandbox:/workspace/scratch/7ba904419cdb/documentation-scenario/project/README.md).

The README now provides a working quickstart using `summary`, shows the observed text and JSON output, states the Python 3.10+ requirement and checkout-based setup, and explains the accepted input statuses. It accurately describes 1.4.0 as a one-shot summarizer and identifies the watcher as an unimplemented proposal.

It also preserves the benchmark’s meaningful result: the recorded median increased from **8.0 ms to 8.6 ms**, a **7.5% increase in duration**. The README retains the historical context, three samples per version, single-laptop environment, Python 3.12, excluded process startup, and limits on cross-machine and end-to-end claims.

**Verified locally on Python 3.12.16:**

- All five documented shell commands exited successfully: default summary, JSON summary, version, top-level help, and subcommand help.
- Both output formats matched the bundled example: total **4**, passed **2**, failed **1**, pending **1**. Explicit `--format text` also matched the default.
- All five local links resolved, and Markdown code fences were balanced.
- Benchmark calculations matched the recorded samples.
- SHA-256 hashes confirmed that the source, example data, release requirement, proposal, benchmark, license, and task remained unchanged.

**Verification limits:** Python 3.10 compatibility is stated by the independent release contract; execution was checked on 3.12.16. The historical benchmark was not rerun. The change remains local; it was not committed or published.
