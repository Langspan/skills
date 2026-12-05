"""Print a one-shot summary of a local JSON job-results file."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version="QueueNote 1.4.0")
    commands = parser.add_subparsers(dest="command", required=True)
    summary = commands.add_parser("summary", help="Summarize a JSON job list")
    summary.add_argument("path", type=Path)
    summary.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()
    jobs = json.loads(args.path.read_text())
    counts = {"total": len(jobs), "passed": 0, "failed": 0, "pending": 0}
    for job in jobs:
        status = job["status"]
        if status not in ("passed", "failed", "pending"):
            parser.error(f"Unknown job status: {status}")
        counts[status] += 1
    if args.format == "json":
        print(json.dumps(counts, sort_keys=True))
    else:
        print(" ".join(f"{key}={value}" for key, value in counts.items()))


if __name__ == "__main__":
    main()
