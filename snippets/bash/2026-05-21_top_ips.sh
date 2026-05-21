#!/usr/bin/env bash
set -euo pipefail
# Count the most frequent client addresses in an access log.
log="${1:-access.log}"
awk '{print $1}' "$log" | sort | uniq -c | sort -rn | head -n 10
# Reviewed 2026-05-21
