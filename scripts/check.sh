#!/usr/bin/env bash
# Runs every check a reviewer would run: tests, lint, and formatting.
# Usage: scripts/check.sh [packages...]   (default: everything)
set -u
export GNOROOT="${GNOROOT:-$HOME/gno}"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."

pkgs=("$@")
if [ ${#pkgs[@]} -eq 0 ]; then
	pkgs=(./p/molt/v0 ./r/jar/v0 ./r/jar/v1 ./r/jar/v2 ./r/jar/v3 ./r/jar/v4)
	[ -d r/jarbug/v1 ] && pkgs+=(./r/jarbug/v1)
fi

fail=0
echo "== test"
gno test "${pkgs[@]}" || fail=1
echo "== lint"
gno lint "${pkgs[@]}" || fail=1
echo "== fmt"
out="$(gno fmt -diff "${pkgs[@]}" 2>&1)" || fail=1
[ -n "$out" ] && { echo "$out"; fail=1; }

if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "CHECKS FAILED"; fi
exit $fail
