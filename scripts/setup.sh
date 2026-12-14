#!/usr/bin/env bash
# Installs the gno toolchain that matches the Onyx testnet (v1.8.1, commit 296f29ac3)
# into ~/gno-bin, and checks out the gno source at the same commit into ~/gno
# (gno test needs GNOROOT for the stdlibs and the examples' p/ packages).
set -euo pipefail

VERSION=v1.8.1
COMMIT=296f29ac3a70e2110bdc84c0975aa43625b31132
BIN="$HOME/gno-bin"
SRC="$HOME/gno"

mkdir -p "$BIN"
cd "$BIN"
base="https://github.com/gnolang/gno/releases/download/$VERSION"
curl -sSL -o CHECKSUMS.txt "$base/CHECKSUMS.txt"
for b in gno gnokey gnodev gnoweb; do
  if [ ! -x "$b" ]; then
    curl -sSL -o "${b}_linux_amd64" "$base/${b}_linux_amd64"
    grep " ${b}_linux_amd64\$" CHECKSUMS.txt | sha256sum -c -
    mv "${b}_linux_amd64" "$b"
    chmod +x "$b"
  fi
done

if [ ! -d "$SRC/.git" ]; then
  git init -q "$SRC"
  git -C "$SRC" remote add origin https://github.com/gnolang/gno.git
fi
git -C "$SRC" fetch -q --depth 1 origin "$COMMIT"
git -C "$SRC" checkout -q FETCH_HEAD

echo "export GNOROOT=$SRC"
echo "export PATH=$BIN:\$PATH"
"$BIN/gno" version || true
