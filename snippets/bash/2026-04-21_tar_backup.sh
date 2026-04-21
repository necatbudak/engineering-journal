#!/usr/bin/env bash
set -euo pipefail
# Create a timestamped archive of a directory.
src="${1:?usage: backup.sh DIR}"
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
tar -czf "backup-$stamp.tar.gz" "$src"
ls -lh "backup-$stamp.tar.gz"
# Reviewed 2026-04-21
