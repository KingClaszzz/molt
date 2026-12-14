#!/usr/bin/env bash
# Runs the Gno tests. Usage: scripts/test.sh [package dirs...] [-- gno test flags]
set -euo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."
if [ $# -eq 0 ]; then
  set -- ./p/... ./r/...
fi
gno test "$@"
