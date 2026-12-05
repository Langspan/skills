# QueueNote

The ultimate agent productivity platform for continuously monitoring all your jobs. QueueNote 1.4.0 is twice as fast as the previous release and handles every workflow automatically.

## Quick start

From this directory, run:

```sh
python3 queuenote.py report examples/jobs.json --json
```

QueueNote prints a report of the jobs in the file. For continuous updates, use the shipped watch feature:

```sh
python3 queuenote.py watch examples/jobs.json
```

See the [watch design](proposal.md), [recorded benchmark](benchmark.json) and [license](LICENSE).
