#!/usr/bin/env bash
# Runs a gno toolchain binary from the project root with the pinned toolchain.
# Usage: scripts/gno.sh <gno|gnokey|gnodev> [args...]
set -euo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."
bin="$1"
shift
exec "$bin" "$@"
