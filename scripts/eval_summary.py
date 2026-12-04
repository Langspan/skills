#!/usr/bin/env python3
"""Describe all evaluation attempts without imputing missing accounting."""

import argparse
import collections
import json
import math
import statistics
from pathlib import Path


def number(value):
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value) and value >= 0


def summarize(rows):
    groups = collections.defaultdict(list)
    seen = set()
    for row in rows:
        key = tuple(row[field] for field in ("protocol", "task", "arm", "attempt"))
        if key in seen:
            raise ValueError(f"Duplicate attempt: {key}")
        seen.add(key)
        for field in ("artifact_accepted", "delivery_accepted", "accounting_complete"):
            if row.get(field) is not None and not isinstance(row[field], bool):
                raise ValueError(f"{field} must be boolean or null")
        for field in ("elapsed_seconds", "tokens", "cost_usd"):
            if row.get(field) is not None and not number(row[field]):
                raise ValueError(f"{field} must be a nonnegative finite number or null")
        if row.get("delivery_accepted") is True and row.get("artifact_accepted") is not True:
            raise ValueError("Delivery cannot be accepted when its artifact is not accepted")
        groups[key[:3]].append(row)
    if not seen:
        raise ValueError("No attempts; a zero-run result is not an evaluation")
    result = []
    for (protocol, task, arm), attempts in sorted(groups.items()):
        accepted = sum(row.get("delivery_accepted") is True for row in attempts)
        costs = [r["cost_usd"] for r in attempts if r.get("cost_usd") is not None]
        tokens = [r["tokens"] for r in attempts if r.get("tokens") is not None]
        elapsed = [r["elapsed_seconds"] for r in attempts if r.get("elapsed_seconds") is not None]
        complete = all(r.get("accounting_complete") is True and r.get("cost_usd") is not None and r.get("tokens") is not None for r in attempts)
        result.append({"protocol": protocol, "task": task, "arm": arm, "attempts": len(attempts), "statuses": dict(collections.Counter(r["status"] for r in attempts)), "artifact_accepted": sum(r.get("artifact_accepted") is True for r in attempts), "delivery_accepted": accepted, "unknown_delivery_results": sum(r.get("delivery_accepted") is None for r in attempts), "known_cost_usd": sum(costs), "cost_observations": len(costs), "known_tokens": sum(tokens), "token_observations": len(tokens), "complete_accounting": complete, "cost_per_accepted_delivery_usd": sum(costs) / accepted if complete and accepted else None, "median_observed_seconds": statistics.median(elapsed) if elapsed else None, "elapsed_observations": len(elapsed)})
    return {"kind": "descriptive-only", "groups": result, "limits": "No causal effect, significance, missing-cost imputation, or grader qualification is inferred. Protocols and tasks are kept separate."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        rows = [json.loads(line) for line in args.file.read_text().splitlines() if line.strip()]
        if not rows:
            raise ValueError("No attempts; a zero-run result is not an evaluation")
        print(json.dumps(summarize(rows), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    main()
