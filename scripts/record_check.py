#!/usr/bin/env python3
"""Record a command, raw logs, exit status and Git candidate identities."""

import argparse
import datetime
import hashlib
import json
import math
import os
import signal
import subprocess
import sys
import time
from pathlib import Path


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)


def identity(repo):
    repo = repo.resolve()
    top = Path(os.fsdecode(git(repo, "rev-parse", "--show-toplevel")).strip()).resolve()
    if repo != top:
        raise ValueError("The measured repository must be its Git worktree root")
    if any(entry.startswith(b"160000 ") for entry in git(repo, "ls-files", "--stage", "-z").split(b"\0")):
        raise ValueError("Submodules are not fully fingerprinted; use separate submodule receipts and an explicit integration check")
    head = git(repo, "rev-parse", "HEAD").decode().strip()
    tree = git(repo, "rev-parse", "HEAD^{tree}").decode().strip()
    diff = git(repo, "diff", "--no-ext-diff", "--no-textconv", "--binary", "HEAD", "--")
    staged = git(repo, "diff", "--cached", "--no-ext-diff", "--no-textconv", "--binary", "HEAD", "--")
    untracked = git(repo, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0")
    extras = []
    for raw in sorted(x for x in untracked if x):
        relative = os.fsdecode(raw)
        path = repo / relative
        if path.is_symlink():
            payload = os.fsencode(os.readlink(path))
            kind = "symlink"
        elif path.is_file():
            payload = path.read_bytes()
            kind = "file"
        else:
            raise ValueError(f"Cannot fingerprint untracked object: {relative}")
        extras.append({"path": relative, "kind": kind, "mode": path.lstat().st_mode, "sha256": hashlib.sha256(payload).hexdigest()})
    value = {"head": head, "head_tree": tree, "diff_sha256": hashlib.sha256(diff).hexdigest(), "staged_diff_sha256": hashlib.sha256(staged).hexdigest(), "untracked": extras,
             "scope": "Git HEAD, staged and working-tree diffs, and non-ignored untracked files. Ignored files, external services and the runtime environment are not fingerprinted."}
    value["fingerprint"] = hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()
    value["clean"] = not diff and not staged and not extras
    return value


def record(repo, output, command, timeout=None):
    repo = repo.resolve()
    output = output.resolve()
    if output == repo or repo in output.parents:
        raise ValueError("Store receipts outside the measured Git repository")
    if not command:
        raise ValueError("A command is required after --")
    if timeout is not None and (not math.isfinite(timeout) or timeout <= 0):
        raise ValueError("Timeout must be a positive finite number")
    before = identity(repo)
    output.mkdir(parents=True, exist_ok=False)
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    clock = time.monotonic()
    status = "completed"
    code = None
    try:
        with (output / "stdout.log").open("wb") as stdout, (output / "stderr.log").open("wb") as stderr:
            process = subprocess.Popen(command, cwd=repo, stdout=stdout, stderr=stderr, start_new_session=(os.name == "posix"))
            try:
                code = process.wait(timeout=timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
                status = "timeout" if isinstance(exc, subprocess.TimeoutExpired) else "interrupted"
                try:
                    if os.name == "posix":
                        os.killpg(process.pid, signal.SIGTERM)
                    else:
                        process.terminate()
                except ProcessLookupError:
                    pass
                try:
                    code = process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    if os.name == "posix":
                        os.killpg(process.pid, signal.SIGKILL)
                    else:
                        process.kill()
                    code = process.wait()
                finally:
                    # The parent may exit on SIGTERM while a child ignores it.
                    # Close the whole group before fingerprinting the result.
                    if os.name == "posix":
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
    except OSError as exc:
        status = "launch-error"
        (output / "launch-error.txt").write_text(str(exc) + "\n")
    try:
        after = identity(repo)
        identity_error = None
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        after = None
        identity_error = str(exc)
    result = {"schema_version": 1, "started_at": start, "elapsed_seconds": round(time.monotonic() - clock, 6), "repository": str(repo), "command": command, "status": status, "exit_code": code, "candidate_before": before, "candidate_after": after, "same_candidate": after is not None and before["fingerprint"] == after["fingerprint"], "identity_error": identity_error, "test_counts": None, "acceptance": "unreviewed", "logs": {name: hashlib.sha256((output / name).read_bytes()).hexdigest() for name in ("stdout.log", "stderr.log") if (output / name).exists()}}
    (output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout", type=float)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if args.timeout is not None and (not math.isfinite(args.timeout) or args.timeout <= 0):
        parser.error("--timeout must be positive and finite")
    try:
        result = record(args.repo, args.out, command, args.timeout)
        print(json.dumps(result, indent=2))
        if result["status"] == "timeout":
            return 124
        if result["status"] == "interrupted":
            return 130
        if result["status"] != "completed":
            return 125
        if not result["same_candidate"]:
            return 126
        return result["exit_code"] if result["exit_code"] >= 0 else 128 - result["exit_code"]
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    sys.exit(main())
