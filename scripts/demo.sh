#!/usr/bin/env bash
# Runs the jar demo on a chain, one step at a time, and appends every
# transaction (command, gas, height, hash, or the error) to
# docs/evidence/<chain-id>.md.
#
#   scripts/demo.sh <step>              local chain from scripts/dev.sh
#   CHAIN=onyx scripts/demo.sh <step>   Onyx testnet
#   CHAIN=mainnet scripts/demo.sh <step> gno.land mainnet, with every amount
#                                        divided by 10 and a fee that fits
#                                        mainnet's gas price
#
# Steps, in order:
#   save         three demo keys open jars in v0
#   announce-bug the admin announces jarbug/v1 (a successor that cuts notes),
#                and carol checks it in, which starts the notice period
#   bug          after the notice, carol copies v0 into jarbug, then tries
#                to finish: Molt refuses, nothing changes
#   thaw         after the deadline, carol reopens v0; jarbug is burned
#   announce     the admin announces jar/v1 and carol checks it in
#   attacks      calls that must fail, sent to the chain anyway
#   pull         after the notice, carol copies v0 into v1
#   finish       carol finishes: v1 opens with the jars and the coins
#   use          bob withdraws from v1 and sets a goal
#   next         the admin announces jar/v2 on v1 and bob checks it in; the
#                Pull and Finish are left for anyone who visits
#   status       prints the status of each realm
set -uo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."

case "${CHAIN:-dev}" in
dev) CHAINID=dev REMOTE=127.0.0.1:26657 FEE=1000000ugnot DIV=1 ;;
onyx) CHAINID=onyx-1 REMOTE=https://rpc.onyx.testnets.gno.land:443 FEE=1000000ugnot DIV=1 ;;
# 1 ugnot per 1000 gas on mainnet; 100000ugnot covers the 50M gas wanted twice.
mainnet) CHAINID=gnoland-1 REMOTE=https://rpc.gno.land:443 FEE=100000ugnot DIV=10 ;;
*)
	echo "CHAIN must be dev, onyx or mainnet" >&2
	exit 2
	;;
esac

NS=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
V0=gno.land/r/$NS/jar/v0
V1=${V1:-gno.land/r/$NS/jar/v1}
BUG=gno.land/r/$NS/jarbug/v1
V2=${V2:-gno.land/r/$NS/jar/v2}
ADMIN=molt-dev
EVIDENCE=docs/evidence/$CHAINID.md
# ug <ugnot>: an amount scaled for the chain.
ug() { echo "$(($1 / DIV))ugnot"; }
PW="$(tr -d '\n' <"$HOME/.molt/pw")"
mkdir -p docs/evidence

# call <expect ok|fail> <key> <pkg> <func> [args...] [-send coins]
# A call expected to fail skips simulation so that it reaches a block.
call() {
	local expect="$1" key="$2" pkg="$3" fn="$4"
	shift 4
	local flags=() shown=""
	while [ $# -gt 0 ]; do
		if [ "$1" = "-send" ]; then
			flags+=(-send "$2")
			shown+=" -send $2"
			shift 2
		else
			flags+=(-args "$1")
			shown+=" -args \"$1\""
			shift
		fi
	done
	local sim=test
	[ "$expect" = fail ] && sim=skip
	local out rc
	out="$(printf '%s\n' "$PW" | gnokey maketx call -pkgpath "$pkg" -func "$fn" "${flags[@]}" \
		-gas-fee "$FEE" -gas-wanted 50000000 -simulate "$sim" -broadcast \
		-chainid "$CHAINID" -remote "$REMOTE" -insecure-password-stdin "$key" 2>&1)"
	rc=$?
	local result
	if [ $rc -eq 0 ]; then
		result="ok"
	else
		result="refused"
	fi
	{
		echo "### ${pkg##*/$NS/}.$fn as $key: $result (expected $expect)"
		echo
		echo '```'
		echo "gnokey maketx call -pkgpath $pkg -func $fn$shown"
		echo "$out" | grep -E 'GAS USED|STORAGE FEE|HEIGHT|TX HASH|Data:|^--= Error|Log:|panic|molt:|jar:|error' | head -9
		echo '```'
		echo
	} >>"$EVIDENCE"
	echo "$fn as $key: $result (expected $expect)"
	echo "$out" | grep -E 'GAS USED|HEIGHT|TX HASH|molt:|jar:' | head -5
	# Stop at the first surprise: later steps depend on this one.
	if [ "$result" = ok ] && [ "$expect" = fail ] || [ "$result" = refused ] && [ "$expect" = ok ]; then
		echo "UNEXPECTED: stopping here" >&2
		exit 3
	fi
}

status() {
	for p in "$V0" "$V1" "$BUG" "$V2"; do
		printf '%s: ' "${p##*/$NS/}"
		gnokey query vm/qeval -data "$p.Status()" -remote "$REMOTE" 2>&1 | grep -o '("[a-z]*" string)' || echo "?"
	done
}

step="${1:-}"
[ -n "$step" ] && echo "## $step ($(date -u +%Y-%m-%dT%H:%MZ))" >>"$EVIDENCE" && echo >>"$EVIDENCE"
case "$step" in
save)
	call ok demo-alice "$V0" Deposit "rent for march" -send "$(ug 5000000)"
	call ok demo-bob "$V0" Deposit "bike: new chain" -send "$(ug 2500000)"
	call ok demo-carol "$V0" Deposit "saving for a new laptop" -send "$(ug 1000000)"
	;;
announce-bug)
	call fail demo-alice "$V0" Announce "$BUG" "not the admin"
	call ok "$ADMIN" "$V0" Announce "$BUG" "notes are limited to 16 bytes"
	call fail demo-carol "$BUG" Pull 50
	call ok demo-carol "$BUG" Ready
	call fail demo-carol "$BUG" Pull 50
	;;
bug)
	# One step, so Finish runs well inside v0's deadline and fails on the
	# digest, not on time.
	call ok demo-carol "$BUG" Pull 50
	call fail demo-bob "$V0" Withdraw "$(( 100000 / DIV ))"
	call fail demo-carol "$BUG" Finish
	;;
thaw)
	call ok demo-carol "$V0" Thaw
	call fail "$ADMIN" "$V0" Announce "$BUG" "fixed, promise"
	;;
announce)
	call ok "$ADMIN" "$V0" Announce "$V1" "adds savings goals"
	call ok demo-carol "$V1" Ready
	;;
attacks)
	call fail demo-bob "$V0" Export 10
	call fail demo-bob "$V0" Seal
	call fail demo-bob "$V1" Pull 10
	call fail demo-bob "$V1" Deposit "too early" -send "$(ug 1000000)"
	call fail demo-bob "$BUG" Pull 50
	call fail "$ADMIN" "$V1" Announce "$V2" "too early: v1 is still moving in"
	;;
pull)
	call ok demo-carol "$V1" Pull 50
	call fail demo-alice "$V0" Withdraw "$(( 100000 / DIV ))"
	;;
finish)
	call ok demo-carol "$V1" Finish
	call fail demo-alice "$V0" Withdraw "$(( 100000 / DIV ))"
	;;
use)
	call ok demo-bob "$V1" Withdraw "$(( 1000000 / DIV ))"
	call ok demo-bob "$V1" SetGoal "$(( 3000000 / DIV ))"
	call ok demo-alice "$V1" Deposit "rent for april" -send "$(ug 1000000)"
	;;
next)
	call ok "$ADMIN" "$V1" Announce "$V2" "shows when each jar last changed"
	call ok demo-bob "$V2" Ready
	;;
status) status ;;
*)
	sed -n '2,25p' "$0"
	exit 2
	;;
esac
