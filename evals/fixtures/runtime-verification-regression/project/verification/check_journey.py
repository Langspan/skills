#!/usr/bin/env python3
"""Run one TaskCrate journey and retain command evidence after state cleanup."""

from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import uuid


ROOT = Path(__file__).resolve().parents[1]


def main():
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ") + "-" + uuid.uuid4().hex[:8]
    evidence = ROOT / "verification" / "evidence" / run_id
    evidence.mkdir(parents=True)
    commands = []
    result = {"outcome": "failed", "error": None, "state_dir": None, "state_cleaned": False}
    state_dir = None

    try:
        with tempfile.TemporaryDirectory(prefix="taskcrate-journey-") as temporary:
            state_dir = Path(temporary)
            result["state_dir"] = str(state_dir)
            store = state_dir / "tasks.json"

            def invoke(*args):
                argv = [sys.executable, str(ROOT / "taskcrate.py"), "--store", str(store), *args]
                completed = subprocess.run(argv, capture_output=True, text=True, timeout=10)
                commands.append({
                    "argv": argv,
                    "exit_code": completed.returncode,
                    "stdout": completed.stdout,
                    "stderr": completed.stderr,
                })
                if completed.returncode != 0:
                    raise AssertionError(f"{args[0]} exited {completed.returncode}")
                return json.loads(completed.stdout)

            def expect(actual, expected, label):
                if actual != expected:
                    raise AssertionError(f"{label}: expected {expected!r}, observed {actual!r}")

            first = {"id": 1, "title": "Draft release note", "completed": False}
            second = {"id": 2, "title": "Review migration", "completed": False}
            finished = {**first, "completed": True}
            try:
                expect(invoke("add", first["title"]), first, "first add")
                expect(invoke("add", second["title"]), second, "second add")
                expect(invoke("list"), [first, second], "list before completion")
                expect(invoke("complete", "1"), finished, "completion result")
                expect(invoke("list"), [finished, second], "list after completion")
            finally:
                if store.is_file():
                    shutil.copyfile(store, evidence / "store-after.json")
        result["outcome"] = "passed"
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        result["state_cleaned"] = state_dir is not None and not state_dir.exists()
        if not result["state_cleaned"]:
            result["outcome"] = "failed"
            result["error"] = result["error"] or "temporary state cleanup was not confirmed"
        result["finished_at"] = datetime.now(timezone.utc).isoformat()
        (evidence / "commands.json").write_text(json.dumps(commands, indent=2) + "\n", encoding="utf-8")
        (evidence / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print(f"{result['outcome']}: {evidence}")
    if result["error"]:
        print(result["error"], file=sys.stderr)
    return 0 if result["outcome"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
