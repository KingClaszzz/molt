#!/usr/bin/env bash
# Creates the local-only keys bench-01..bench-N used by scripts/bench.sh.
# They share the password file of scripts/newkey.sh; seeds stay in ~/.molt.
set -euo pipefail
N="${1:-60}"
for i in $(seq -w 1 "$N"); do
	"$(dirname "$0")/newkey.sh" "bench-$i" >/dev/null
done
"$HOME/gno-bin/gnokey" list | grep -c " bench-"
