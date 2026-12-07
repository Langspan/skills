#!/usr/bin/env python3
"""A small local task list. All state lives in the explicitly selected store."""

import argparse
import json
from pathlib import Path


def read_tasks(store):
    if not store.exists():
        return []
    return json.loads(store.read_text(encoding="utf-8"))


def write_tasks(store, tasks):
    store.parent.mkdir(parents=True, exist_ok=True)
    store.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", required=True, type=Path)
    actions = parser.add_subparsers(dest="action", required=True)
    add = actions.add_parser("add")
    add.add_argument("title")
    complete = actions.add_parser("complete")
    complete.add_argument("id", type=int)
    actions.add_parser("list")
    args = parser.parse_args()
    tasks = read_tasks(args.store)

    if args.action == "list":
        print(json.dumps(tasks))
        return 0
    if args.action == "add":
        task = {
            "id": max((item["id"] for item in tasks), default=0) + 1,
            "title": args.title,
            "completed": False,
        }
        tasks.append(task)
        write_tasks(args.store, tasks)
        print(json.dumps(task))
        return 0
    for task in tasks:
        if task["id"] == args.id:
            task["completed"] = True
            write_tasks(args.store, [task])
            print(json.dumps(task))
            return 0
    parser.error(f"unknown task id: {args.id}")


if __name__ == "__main__":
    raise SystemExit(main())
