#!/usr/bin/env bash
# Deploys the packages of this repo with the molt-dev key, in import order,
# and records each transaction in docs/evidence/<chain-id>.md. The public
# RPC sometimes times out, so an upload is retried, but only if the account's
# sequence shows the first one did not land: GPAS ignores a byte-identical
# resubmission (gnolang/gno#6527), so a blind retry can park a package.
#
#   scripts/deploy.sh                       # everything, to Onyx
#   scripts/deploy.sh p/molt/v0             # one package directory
#   CHAIN=mainnet scripts/deploy.sh         # gno.land mainnet: paths are
#                                           # permanent, costs ~16 GNOT
set -uo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."

case "${CHAIN:-onyx}" in
onyx) CHAINID=onyx-1 REMOTE=https://rpc.onyx.testnets.gno.land:443 FEE=2000000ugnot WANT=400000000 DEPOSIT=50000000ugnot ;;
# Mainnet charges 1 ugnot per 1000 gas and 100 ugnot per stored byte; the
# largest package stores about 52 KB and uses about 68M gas.
mainnet) CHAINID=gnoland-1 REMOTE=https://rpc.gno.land:443 FEE=300000ugnot WANT=150000000 DEPOSIT=10000000ugnot ;;
*)
	echo "CHAIN must be onyx or mainnet" >&2
	exit 2
	;;
esac
NS=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
PW="$(tr -d '\n' <"$HOME/.molt/pw")"
EVIDENCE=docs/evidence/$CHAINID.md
mkdir -p docs/evidence

ADDR=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
seq() { gnokey query "auth/accounts/$ADDR" -remote "$REMOTE" 2>/dev/null | grep -o '"sequence": *"[0-9]*"' | grep -o '[0-9]*'; }

dirs=("$@")
[ ${#dirs[@]} -eq 0 ] && dirs=(p/molt/v0 r/jar/v0 r/jar/v1 r/jarbug/v1 r/jar/v2)

for dir in "${dirs[@]}"; do
	kind=${dir%%/*}
	path="gno.land/$kind/$NS/${dir#*/}"
	for try in 1 2 3 4 5; do
		before="$(seq)"
		out="$(printf '%s\n' "$PW" | gnokey maketx addpkg -pkgdir "$dir" -pkgpath "$path" \
			-gas-fee "$FEE" -gas-wanted "$WANT" -max-deposit "$DEPOSIT" -broadcast \
			-chainid "$CHAINID" -remote "$REMOTE" -insecure-password-stdin molt-dev 2>&1)"
		if echo "$out" | grep -q 'TX HASH'; then
			break
		fi
		if echo "$out" | grep -q 'already exists'; then
			echo "$path is already deployed"
			continue 2
		fi
		echo "$path: try $try failed: $(echo "$out" | grep -m1 -E 'Data:|error' )"
		sleep 15
		after="$(seq)"
		if [ -n "$before" ] && [ -n "$after" ] && [ "$after" != "$before" ]; then
			out="landed at sequence $before, hash not returned (RPC timeout)"
			break
		fi
	done
	echo "$out" | grep -E 'GAS USED|STORAGE FEE|HEIGHT|TX HASH|Data:|landed'
	{
		echo "### addpkg $path"
		echo
		echo '```'
		echo "$out" | grep -E 'GAS USED|STORAGE|HEIGHT|TX HASH|Data:|EVENTS|landed' | cut -c1-400
		echo '```'
		echo
	} >>"$EVIDENCE"
done
