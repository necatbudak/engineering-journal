#!/usr/bin/env bash
set -euo pipefail
# List files above a size threshold under a directory.
root="${1:-.}"
find "$root" -type f -size +10M -printf '%s\t%p\n' 2>/dev/null | sort -rn | head -n 20
# Reviewed 2026-05-06
