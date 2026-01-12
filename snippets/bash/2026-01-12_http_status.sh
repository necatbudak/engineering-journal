#!/usr/bin/env bash
set -euo pipefail
# Probe a URL and print its status code.
url="${1:-https://example.com}"
curl -sS -o /dev/null -w '%{http_code}\n' --max-time 15 "$url"
# Reviewed 2026-01-12
