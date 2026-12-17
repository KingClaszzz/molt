#!/usr/bin/env bash
# Sends GNOT from the deploy key to the three demo keys, for their deposits
# and gas.   Usage: scripts/fund.sh [amount]   (default 15000000ugnot, Onyx)
#            CHAIN=mainnet scripts/fund.sh 2500000ugnot
set -uo pipefail
export PATH="$HOME/gno-bin:$PATH"
AMOUNT="${1:-15000000ugnot}"
CHAINID=onyx-1 REMOTE=https://rpc.onyx.testnets.gno.land:443 FEE=1000000ugnot
[ "${CHAIN:-onyx}" = mainnet ] && CHAINID=gnoland-1 REMOTE=https://rpc.gno.land:443 FEE=100000ugnot
PW="$(tr -d '\n' <"$HOME/.molt/pw")"
for to in g1qf7wy5p8rkm3fug336h9gjfcy5f8md3ytnw5l8 g1fwecj9f33pzqec7n0mldkk7jsh4nvncgfvv9ca g1mpj9gklrktwrrvy62v4dtp0gm3dy7q5zzspy8d; do
	for try in 1 2 3 4 5; do
		out="$(printf '%s\n' "$PW" | gnokey maketx send -to "$to" -send "$AMOUNT" \
			-gas-fee "$FEE" -gas-wanted 2000000 -broadcast -chainid "$CHAINID" \
			-remote "$REMOTE" -insecure-password-stdin molt-dev 2>&1)" && break
		echo "retry $try: $(echo "$out" | tail -1)"
		sleep 5
	done
	echo "$to: $(echo "$out" | grep -E 'TX HASH|HEIGHT|rror' | tr '\n' ' ')"
done
