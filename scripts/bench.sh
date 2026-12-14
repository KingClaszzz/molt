#!/usr/bin/env bash
# Measures the gas of a move on the local chain started by scripts/dev.sh
# (restart it first, so jar/v0 is fresh). The bench keys open N jars in
# jar/v0, the admin announces jar/v1, and the move runs with batches of
# different sizes, so the gas per record can be read off the results.
#
#   scripts/benchkeys.sh 60   # once: creates bench-01..bench-60
#   scripts/dev.sh            # in another terminal
#   scripts/bench.sh 60 "1 5 10 20 24"
set -uo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."

N="${1:-60}"
BATCHES="${2:-1 5 10 20 24}"
NS=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
V0=gno.land/r/$NS/jar/v0
V1=gno.land/r/$NS/jar/v1
REMOTE=127.0.0.1:26657
PW="$(tr -d '\n' <"$HOME/.molt/pw")"
OUT=docs/evidence/bench-$N.md

tx() { # key pkg func [gnokey flags...]
	local key="$1" pkg="$2" fn="$3"
	shift 3
	printf '%s\n' "$PW" | gnokey maketx call -pkgpath "$pkg" -func "$fn" "$@" \
		-gas-fee 10000000ugnot -gas-wanted 900000000 -broadcast \
		-chainid dev -remote "$REMOTE" -insecure-password-stdin "$key" 2>&1
}
gas() { grep -o 'GAS USED: *[0-9]*' | grep -o '[0-9]*$'; }
height() { curl -s "http://$REMOTE/status" | grep -o '"latest_block_height": *"[0-9]*"' | grep -o '[0-9]*' | tail -1; }

echo "# Gas of a move with $N jars (local node, $(date -u +%Y-%m-%d))" >"$OUT"
echo >>"$OUT"

dep_first="" dep_last=""
for i in $(seq -w 1 "$N"); do
	g=$(tx "bench-$i" "$V0" Deposit -args "bench jar $i" -send 1000000ugnot | gas)
	[ -z "$dep_first" ] && dep_first=$g
	dep_last=$g
done
echo "Deposit: first $dep_first, last $dep_last" | tee -a "$OUT"

a=$(tx molt-dev "$V0" Announce -args "$V1" -args "bench" | gas)
start=$(height)
echo "Announce: $a (height $start)" | tee -a "$OUT"
until [ "$(height)" -ge $((start + 31)) ]; do sleep 1; done

echo >>"$OUT"
echo "| Pull batch | Records returned | Gas used |" >>"$OUT"
echo "|---|---|---|" >>"$OUT"
for b in $BATCHES 100; do
	out=$(tx bench-01 "$V1" Pull -args "$b")
	g=$(echo "$out" | gas)
	n=$(echo "$out" | grep -o '([0-9]* int)' | grep -o '[0-9]*' | head -1)
	echo "| $b | ${n:-?} | ${g:-failed} |" | tee -a "$OUT"
	[ -z "$g" ] && echo "$out" | tail -5
done

f=$(tx bench-01 "$V1" Finish | gas)
echo >>"$OUT"
echo "Finish: $f" | tee -a "$OUT"
