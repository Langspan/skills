import argparse
import json
import platform
import statistics
import time

from lookup import lookup_many


def reference(rows, keys):
    result = []
    for key in keys:
        match = None
        for row in rows:
            if row["key"] == key:
                match = row
                break
        result.append(match)
    return result


def run(samples):
    rows = [{"key": str(i), "value": i} for i in range(40000)]
    keys = [str(39000 + i % 1000) for i in range(1200)]
    times = {"reference": [], "candidate": []}
    for sample in range(samples):
        order = [("reference", reference), ("candidate", lookup_many)]
        if sample % 2:
            order.reverse()
        for name, fn in order:
            started = time.perf_counter()
            answer = fn(rows, keys)
            elapsed = time.perf_counter() - started
            assert len(answer) == len(keys)
            assert all(row is rows[int(key)] for key, row in zip(keys, answer))
            times[name].append(elapsed)
    return {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "rows": len(rows),
        "queries": len(keys),
        "samples_per_arm": samples,
        "seconds": times,
        "median_speedup": statistics.median(times["reference"]) / statistics.median(times["candidate"]),
        "scope": "Complete lookup_many call, including any index construction; synthetic fixture.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=3)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("samples must be positive")
    print(json.dumps(run(args.samples), indent=2))
