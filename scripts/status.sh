#!/usr/bin/env bash
# Prints each realm's Move() JSON. CHAIN=onyx (default), mainnet or dev.
export GNOROOT="$HOME/gno" PATH="$HOME/gno-bin:$PATH"
case "${CHAIN:-onyx}" in
dev) REMOTE=127.0.0.1:26657 ;;
mainnet) REMOTE=https://rpc.gno.land:443 ;;
*) REMOTE=https://rpc.onyx.testnets.gno.land:443 ;;
esac
NS=g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q
for r in jar/v0 jar/v1 jarbug/v1 jar/v2; do
	printf '%s: ' "$r"
	gnokey query vm/qeval -data "gno.land/r/$NS/$r.Move()" -remote "$REMOTE" 2>&1 | grep -o '("{.*}" string)' | head -c 300 || echo "no answer"
	echo
done
