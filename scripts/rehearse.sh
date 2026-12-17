#!/usr/bin/env bash
# Runs every step of scripts/demo.sh in order, waiting out the notice
# periods and the deadline in between. The log goes to docs/evidence/.
#
#   scripts/rehearse.sh               local node from scripts/dev.sh (~5 min)
#   CHAIN=onyx scripts/rehearse.sh    Onyx testnet
#   CHAIN=mainnet scripts/rehearse.sh gno.land mainnet (~15 min, ~1 GNOT in
#                                     jars plus fees and storage)
set -uo pipefail
cd "$(dirname "$0")/.."

RPC=127.0.0.1:26657
[ "${CHAIN:-dev}" = onyx ] && RPC=https://rpc.onyx.testnets.gno.land:443
[ "${CHAIN:-dev}" = mainnet ] && RPC=https://rpc.gno.land:443

height() {
	curl -s -m 20 "$RPC/status" | grep -o '"latest_block_height": *"[0-9]*"' | grep -o '[0-9][0-9]*' | tail -1
}

# height_ok: the current height, retried until the RPC answers.
height_ok() {
	local h
	until h=$(height) && [ -n "$h" ]; do sleep 5; done
	echo "$h"
}

# wait_for <blocks>: lets that many blocks pass.
wait_for() {
	local until=$(($(height_ok) + $1))
	echo "waiting $1 blocks"
	while [ "$(height_ok)" -lt "$until" ]; do sleep 2; done
}

run() { bash scripts/demo.sh "$1" || exit 1; }

run save
run announce-bug
wait_for 31
run bug
wait_for 121
run thaw
run announce
run attacks
wait_for 31
run pull
run finish
run use
run next
run status
