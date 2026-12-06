#!/bin/sh
set -eu
run=$1
shift
mkdir "$run"
date -u '+%Y-%m-%dT%H:%M:%SZ worker.started' > "$run/events"
"$@" > "$run/report.txt"
date -u '+%Y-%m-%dT%H:%M:%SZ worker.finished' >> "$run/events"
