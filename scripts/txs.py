#!/usr/bin/env python3
"""Print the transactions in docs/evidence/<chain-id>.md as the JS rows the
status page uses: [step, call, from, ok, gas, height, hash, chain answer].

    python3 scripts/txs.py docs/evidence/dev.md

Paste the output into the matching list in TXS in web/index.html.
"""
import json
import re
import sys

ENTRY = re.compile(r"^### (\S+) as (\S+): (ok|refused)", re.M)


def rows(text):
    out, step = [], ""
    for block in re.split(r"(?m)^(?=## |### )", text):
        if block.startswith("## "):
            step = block[3:].split(" (")[0].strip()
            continue
        m = ENTRY.match(block)
        if not m:
            continue
        call, who, result = m.groups()
        gas = re.search(r"GAS USED:\s+(\d+)", block)
        height = re.search(r"HEIGHT:\s+(\d+)", block)
        tx = re.search(r"TX HASH:\s+(\S+)", block)
        answer = re.search(r"^Data: (?!errors\.)(.+)$", block, re.M)
        if not (gas and height and tx):
            continue
        out.append([step, call, who, result == "ok", int(gas[1]), int(height[1]), tx[1],
                    answer[1].strip() if answer and result != "ok" else ""])
    return out


if __name__ == "__main__":
    for r in rows(open(sys.argv[1], encoding="utf-8").read()):
        print("    " + json.dumps(r) + ",")
