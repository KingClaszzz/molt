#!/usr/bin/env bash
# Starts a local chain with gnoweb on http://127.0.0.1:8888, with every
# package in this repo deployed by the namespace owner and the demo keys
# funded. A block is made every second, so notice periods pass on their own.
set -euo pipefail
export GNOROOT="$HOME/gno"
export PATH="$HOME/gno-bin:$PATH"
cd "$(dirname "$0")/.."

NS=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
accounts=(-add-account "$NS=1000000000000ugnot")
# Every demo-* and bench-* key in the local keybase gets funds.
while read -r addr; do
	accounts+=(-add-account "$addr=100000000000ugnot")
done < <(gnokey list | grep -E ' (demo|bench)-[a-z0-9]+ ' | grep -o 'addr: g1[0-9a-z]*' | cut -d' ' -f2)

exec gnodev local -deploy-key "$NS" "${accounts[@]}" \
	-empty-blocks -empty-blocks-interval 1 -no-watch \
	-web-listener 127.0.0.1:8888 -node-rpc-listener 127.0.0.1:26657
