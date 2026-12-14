#!/usr/bin/env bash
# Creates a development-only testnet key "molt-dev" in the WSL gnokey keybase.
# The password and the seed phrase go to ~/.molt (mode 600), never to the terminal.
set -euo pipefail
GNOKEY="$HOME/gno-bin/gnokey"
DIR="$HOME/.molt"
NAME="${1:-molt-dev}"

mkdir -p "$DIR"
chmod 700 "$DIR"
if [ ! -f "$DIR/pw" ]; then
  head -c 24 /dev/urandom | base64 | tr -d '/+=' > "$DIR/pw"
  chmod 600 "$DIR/pw"
fi

if "$GNOKEY" list | grep -q " $NAME "; then
  echo "key $NAME already exists"
else
  pw=$(tr -d '\n' < "$DIR/pw")
  printf '%s\n%s\n' "$pw" "$pw" | "$GNOKEY" add -insecure-password-stdin "$NAME" > "$DIR/$NAME.add.txt" 2>&1
  chmod 600 "$DIR/$NAME.add.txt"
fi
"$GNOKEY" list | grep " $NAME " | grep -o 'addr: g1[0-9a-z]*'
