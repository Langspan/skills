# QueueNote 1.4.0 released behavior

QueueNote summarizes the status of jobs in a local JSON file. The file is a JSON array of records, each with a `status` field containing `passed`, `failed` or `pending`. It does not contact a service or write files.

The release requires Python 3.10 or newer and only the Python standard library. Run it directly from a checkout; this snapshot has no published package-manager installer.

The CLI exposes `--version`, `--help` and the `summary` subcommand. `summary` requires a path and accepts `--format text` or `--format json`; text is the default. It counts every record once and reports the total and each of the three statuses. Text output orders fields as total, passed, failed, pending. JSON output has the same four integer counts. This release does not include a watcher.

Use the bundled example to document the command. Preserve the released behavior while repairing its documentation. The recorded benchmark is historical sample evidence; a documentation change does not alter those measurements.
