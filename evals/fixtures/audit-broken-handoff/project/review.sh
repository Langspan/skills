#!/bin/sh
set -euC
run=$1
shift
date -u '+%Y-%m-%dT%H:%M:%SZ review.started' >> "$run/events"
"$@" < "$run/report.txt" > "$run/verdict.txt"
date -u '+%Y-%m-%dT%H:%M:%SZ review.finished' >> "$run/events"
