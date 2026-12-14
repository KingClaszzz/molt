#!/usr/bin/env python3
"""
How often do Gno.land realms get redeployed under a new version path?

Read-only. It only sends GraphQL queries to the official tx-indexers and
abci_query calls to the official RPC nodes. It signs and sends nothing.

    python scripts/data/redeploys.py                  # both networks
    python scripts/data/redeploys.py --nets mainnet   # one network

Writes docs/data/redeploys.json (relative to the repo root).

Method, in short:
  * Pin a snapshot height per network (the indexer's latestBlockHeight at
    start) and page through every transaction holding a message with
    typeUrl "add_package" (MsgAddPackage), plus "enable_package" and
    "reject_package" (both chains park new packages until an approver
    enables them).
  * A path is "live" if it was added at genesis (height 0) or enabled by a
    successful MsgEnablePackage. vm/qpaths and vm/qinertpaths on the RPC are
    used as a cross-check of that derivation.
  * Version family (strict): realm paths (/r/) grouped by base path after
    stripping a trailing element matching ^v[0-9]+$.
  * Name-suffix family (heuristic): same parent, last element of the base
    equal to a stem or stem + [-_]?v?N (N <= 19), e.g. hello, hello2, hello_v3.
  * Import check: for up to 10 strict families per network, read the newest
    live version's .gno files with vm/qfile and look for an import of an
    older version's path.
"""
import argparse
import base64
import json
import random
import re
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import requests

NETS = {
    "onyx": {
        "indexer": "https://indexer.onyx.testnets.gno.land/graphql/query",
        "rpc": "https://rpc.onyx.testnets.gno.land:443",
    },
    "mainnet": {
        "indexer": "https://indexer.gno.land/graphql/query",
        "rpc": "https://rpc.gno.land:443",
    },
}
MIN_INTERVAL = 0.5          # seconds between requests to one host (<= 2 req/s)
PAGE_LIMIT = 1000           # getTransactions page size (server hard cap: 10000)
SAMPLE_SEED = 20261211      # import-check sampling seed
SAMPLE_SIZE = 10
HEURISTIC_MAX_N = 19        # name-suffix numbers above this are treated as names (grc20, base64)
OUT_DEFAULT = Path(__file__).resolve().parents[2] / "docs" / "data" / "redeploys.json"

VERSION_RE = re.compile(r"^v[0-9]+$")
SUFFIX_RE = re.compile(r"^(?P<stem>.*?[a-z_])(?P<suffix>[-_]?v?(?P<num>[0-9]+))$")

# --------------------------------------------------------------------------
# GraphQL queries (recorded verbatim in the output)
# --------------------------------------------------------------------------
Q_LATEST = "query Latest { latestBlockHeight }"

Q_BLOCK_TIMES = """query BlockTimes($where: FilterBlock!) {
  getBlocks(where: $where, order: {height: ASC}, limit: 10000) {
    height
    time
    chain_id
  }
}"""

Q_TXS = {
    "add_package": """query AddPackageTxs($where: FilterTransaction!, $limit: Int!) {
  getTransactions(where: $where, order: {heightAndIndex: ASC}, limit: $limit) {
    block_height
    index
    hash
    success
    messages {
      typeUrl
      route
      value {
        __typename
        ... on MsgAddPackage {
          creator
          package { path }
        }
      }
    }
  }
}""",
    "enable_package": """query EnablePackageTxs($where: FilterTransaction!, $limit: Int!) {
  getTransactions(where: $where, order: {heightAndIndex: ASC}, limit: $limit) {
    block_height
    index
    hash
    success
    messages {
      typeUrl
      value {
        __typename
        ... on MsgEnablePackage { approver pkg_path pkg_height }
      }
    }
  }
}""",
    "reject_package": """query RejectPackageTxs($where: FilterTransaction!, $limit: Int!) {
  getTransactions(where: $where, order: {heightAndIndex: ASC}, limit: $limit) {
    block_height
    index
    hash
    success
    messages {
      typeUrl
      value {
        __typename
        ... on MsgRejectPackage { sender pkg_path }
      }
    }
  }
}""",
    "add_package_failed": """query FailedAddPackageTxs($where: FilterTransaction!, $limit: Int!) {
  getTransactions(where: $where, order: {heightAndIndex: ASC}, limit: $limit) {
    block_height
    index
    hash
    response { error log }
    messages {
      typeUrl
      value {
        __typename
        ... on MsgAddPackage { creator package { path } }
      }
    }
  }
}""",
}
WHERE_TEMPLATES = {
    "add_package": {"messages": {"typeUrl": {"eq": "add_package"}}, "block_height": "<window>"},
    "enable_package": {"messages": {"typeUrl": {"eq": "enable_package"}}, "block_height": "<window>"},
    "reject_package": {"messages": {"typeUrl": {"eq": "reject_package"}}, "block_height": "<window>"},
    "add_package_failed": {"success": {"eq": False}, "messages": {"typeUrl": {"eq": "add_package"}},
                           "block_height": "<window>"},
    "block_times": {"height": {"gt": "<first-1>", "lt": "<last+1>"},
                    "_or": [{"height": {"eq": "<h>"}}, "..."]},
}


def utcnow():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Client:
    """requests.Session with per-host pacing and retries."""

    def __init__(self):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "gno-redeploy-stats/1.0 (read-only research script)"
        self.last = {}
        self.count = Counter()

    def post(self, url, body, timeout=120):
        host = url.split("/")[2]
        for attempt in range(5):
            wait = self.last.get(host, 0.0) + MIN_INTERVAL - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self.last[host] = time.monotonic()
            self.count[host] += 1
            try:
                r = self.s.post(url, json=body, timeout=timeout)
                if r.status_code == 429 or r.status_code >= 500:
                    raise requests.HTTPError(f"HTTP {r.status_code}")
                r.raise_for_status()
                return r.json()
            except (requests.RequestException, ValueError) as e:
                if attempt == 4:
                    raise
                print(f"    retry {attempt + 1} after {e!r}", file=sys.stderr)
                time.sleep(2 * 2 ** attempt)


def gql(c, net, query, variables=None):
    d = c.post(NETS[net]["indexer"], {"query": query, "variables": variables or {}})
    return d.get("data") or {}, d.get("errors") or []


def err_codes(errs):
    return {(e.get("extensions") or {}).get("code") for e in errs}


# --------------------------------------------------------------------------
# Indexer paging
# --------------------------------------------------------------------------
def fetch_txs(c, net, kind, snapshot):
    """All txs of `kind` with block_height <= snapshot, ascending.

    Pages by block height. A full page may end mid-block, so its last block is
    dropped and re-read by the next page. A deadline error halves the window.
    """
    query, type_url = Q_TXS[kind], kind.replace("_failed", "")
    out, log = [], []
    cursor, window, limit = -1, snapshot + 1, PAGE_LIMIT   # cursor = last height fully read
    while cursor < snapshot:
        upper = min(snapshot, cursor + window)
        bh = {"lt": upper + 1}
        if cursor >= 0:                       # gt:-1 makes the indexer return null
            bh["gt"] = cursor
        where = {"messages": {"typeUrl": {"eq": type_url}}, "block_height": bh}
        if kind == "add_package_failed":
            where["success"] = {"eq": False}
        data, errs = gql(c, net, query, {"where": where, "limit": limit})
        codes = err_codes(errs)
        txs = data.get("getTransactions") or []
        log.append({"where": where, "limit": limit, "returned": len(txs),
                    "error_codes": sorted(x for x in codes if x)})
        if "QUERY_DEADLINE_EXCEEDED" in codes:
            window = max(1, (upper - cursor) // 2)
            continue
        if "MAX_ELEMENTS_REACHED" in codes:
            lch = next((e["extensions"]["lastCompleteBlockHeight"] for e in errs
                        if (e.get("extensions") or {}).get("code") == "MAX_ELEMENTS_REACHED"))
            out += [t for t in txs if t["block_height"] <= lch]
            cursor = lch
            continue
        if errs:
            raise RuntimeError(f"{net} {kind}: unexpected GraphQL errors: {errs}")
        if len(txs) >= limit:
            last_h = txs[-1]["block_height"]
            keep = [t for t in txs if t["block_height"] < last_h]
            if not keep:
                if limit >= 10000:
                    raise RuntimeError(f"{net} {kind}: block {last_h} exceeds 10000 txs")
                limit = min(limit * 2, 10000)
                continue
            out += keep
            cursor = last_h - 1
            continue
        out += txs
        cursor = upper
        window = min(window * 2, snapshot + 1)
    return out, log


def fetch_block_times(c, net, heights, max_span=20000, max_n=150):
    """{height: time} using range-bounded _or batches (unbounded _or scans the chain)."""
    hs = sorted(set(heights))
    batches, i = [], 0
    while i < len(hs):
        j = i
        while j + 1 < len(hs) and hs[j + 1] - hs[i] <= max_span and j + 1 - i < max_n:
            j += 1
        batches.append(hs[i:j + 1])
        i = j + 1
    res, n_req, chain_ids = {}, 0, set()
    while batches:
        b = batches.pop(0)
        bh = {"lt": b[-1] + 1}
        if b[0] > 0:
            bh["gt"] = b[0] - 1
        where = {"height": bh, "_or": [{"height": {"eq": h}} for h in b]}
        data, errs = gql(c, net, Q_BLOCK_TIMES, {"where": where})
        n_req += 1
        if "QUERY_DEADLINE_EXCEEDED" in err_codes(errs) and len(b) > 1:
            batches[:0] = [b[:len(b) // 2], b[len(b) // 2:]]
            continue
        if errs:
            raise RuntimeError(f"{net} getBlocks errors: {errs}")
        for blk in data.get("getBlocks") or []:
            res[blk["height"]] = blk["time"]
            chain_ids.add(blk["chain_id"])
    missing = [h for h in hs if h not in res]
    return res, n_req, missing, sorted(chain_ids)


# --------------------------------------------------------------------------
# RPC
# --------------------------------------------------------------------------
def abci(c, net, path, data):
    body = {"jsonrpc": "2.0", "id": 1, "method": "abci_query",
            "params": {"path": path, "data": base64.b64encode(data.encode()).decode()}}
    d = c.post(NETS[net]["rpc"], body, timeout=90)
    if "result" not in d:
        return "", f"jsonrpc error: {d.get('error')}"
    rb = d["result"]["response"]["ResponseBase"]
    out = base64.b64decode(rb["Data"]).decode("utf-8", "replace") if rb.get("Data") else ""
    err = rb.get("Error")
    if err:
        log = (rb.get("Log") or "").splitlines()
        detail = next((ln.strip() for ln in log if ln.strip().startswith("0 ")), "")
        return out, f"{err.get('@type')} {detail}".strip()
    return out, None


SPLIT_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789_-/"
PATHS_BUDGET = 400          # max qpaths/qinertpaths requests per network


def list_paths(c, net, endpoint, prefix, log, depth=0, max_depth=4):
    """vm/qpaths or vm/qinertpaths for a prefix; split the prefix one character
    deeper when the node times out (or the 10000 cap is hit)."""
    if len(log) >= PATHS_BUDGET:
        return [], [prefix + " (budget)"]
    out, err = abci(c, net, f"vm/{endpoint}?limit=10000", prefix)
    lines = [ln for ln in out.splitlines() if ln]
    log.append({"endpoint": endpoint, "prefix": prefix, "paths": len(lines), "error": err})
    if err is None and len(lines) < 10000:
        return lines, []
    if (err and "QueryTimeoutError" not in err) or depth >= max_depth:
        return lines, [prefix]
    res, unresolved = [], []
    for ch in SPLIT_CHARS:
        got, bad = list_paths(c, net, endpoint, prefix + ch, log, depth + 1, max_depth)
        res += got
        unresolved += bad
    return res, unresolved


IMPORT_BLOCK = re.compile(r"(?ms)^\s*import\s*\((.*?)\)")
IMPORT_SINGLE = re.compile(r'(?m)^\s*import\s+(?:[A-Za-z_.][\w]*\s+)?"([^"]+)"')


def parse_imports(src):
    found = []
    for m in IMPORT_BLOCK.finditer(src):
        for ln in m.group(1).splitlines():
            mm = re.search(r'"([^"]+)"', ln)
            if mm:
                found.append((mm.group(1), ln.strip()))
    for m in IMPORT_SINGLE.finditer(src):
        found.append((m.group(1), m.group(0).strip()))
    return found


# --------------------------------------------------------------------------
# Analysis helpers
# --------------------------------------------------------------------------
def kind_of(path):
    parts = (path or "").split("/")
    return parts[1] if len(parts) > 1 and parts[1] in ("r", "p") else "other"


def split_version(path):
    head, _, last = path.rpartition("/")
    if head and VERSION_RE.match(last):
        return head, last
    return path, None


def vnum(v):
    return -1 if v is None else int(v[1:])


def day(t):
    return t[:10] if t else None


def span_days(times_):
    """Days between the earliest and latest RFC3339 timestamps (sub-second part ignored)."""
    ts = [datetime.strptime(t[:19], "%Y-%m-%dT%H:%M:%S") for t in times_ if t]
    return round((max(ts) - min(ts)).total_seconds() / 86400, 2) if len(ts) >= 2 else None


def build_families(paths, info):
    """Strict families: base path -> members, for a set of /r/ paths."""
    fam = defaultdict(list)
    for p in sorted(paths):
        base, v = split_version(p)
        fam[base].append((vnum(v), v, p))
    out = []
    for base, mem in fam.items():
        if len(mem) < 2:
            continue
        mem.sort()
        members = []
        for _, v, p in mem:
            i = info[p]
            members.append({
                "path": p, "version": v or "(none)",
                "first_submit_height": i["first_ok_height"],
                "first_submit_date_utc": day(i["first_ok_time"]),
                "submissions_ok": i["ok_submissions"],
                "status": i["status"],
                "creators": sorted(i["creators"]),
            })
        hs = [m["first_submit_height"] for m in members]
        out.append({
            "base": base,
            "n_versions": len(members),
            "versions": [m["version"] for m in members],
            "genesis_class": ("genesis_only" if all(h == 0 for h in hs) else
                              "post_genesis_only" if all(h > 0 for h in hs) else "mixed"),
            "span_days_first_to_last_version": span_days([info[p]["first_ok_time"] for _, _, p in mem]),
            "same_creator_all_versions": len({c for m in members for c in m["creators"]}) == 1,
            "members": members,
        })
    out.sort(key=lambda f: (-f["n_versions"], f["base"]))
    return out


def family_counts(fams):
    span = [f["span_days_first_to_last_version"] or 0 for f in fams]
    by_creator = Counter(c for f in fams for c in {c for m in f["members"] for c in m["creators"]})
    return {
        "families_2plus": len(fams),
        "families_3plus": sum(f["n_versions"] >= 3 for f in fams),
        "paths_in_families": sum(f["n_versions"] for f in fams),
        "genesis_only": sum(f["genesis_class"] == "genesis_only" for f in fams),
        "with_post_genesis_version": sum(f["genesis_class"] != "genesis_only" for f in fams),
        "post_genesis_only": sum(f["genesis_class"] == "post_genesis_only" for f in fams),
        "families_including_unversioned_base": sum("(none)" in f["versions"] for f in fams),
        "families_only_vN_elements": sum("(none)" not in f["versions"] for f in fams),
        "span_under_1_day": sum(s < 1 for s in span),
        "span_1_day_or_more": sum(s >= 1 for s in span),
        "span_7_days_or_more": sum(s >= 7 for s in span),
        "single_creator_families": sum(f["same_creator_all_versions"] for f in fams),
        "distinct_creators": len(by_creator),
        "most_families_by_one_creator": max(by_creator.values(), default=0),
        "top_creators_by_families": by_creator.most_common(5),
        "max_versions": max((f["n_versions"] for f in fams), default=0),
    }


def heuristic_families(paths, info):
    """Name-suffix families over /r/ paths, after stripping a trailing /vN."""
    groups = defaultdict(dict)           # (parent, stem) -> {name: [paths]}
    for p in sorted(paths):
        base, _ = split_version(p)
        parent, _, name = base.rpartition("/")
        m = SUFFIX_RE.match(name)
        if m and int(m.group("num")) <= HEURISTIC_MAX_N:
            stem = m.group("stem").rstrip("-_")
        else:
            stem = name
        groups[(parent, stem)].setdefault(name, []).append(p)
    out = []
    for (parent, stem), names in groups.items():
        if len(names) < 2:
            continue
        ps = sorted(p for v in names.values() for p in v)
        hs = [info[p]["first_ok_height"] for p in ps]
        out.append({
            "parent": parent, "stem": stem, "names": sorted(names),
            "bare_stem_present": stem in names,
            "paths": ps,
            "first_submit_dates_utc": {p: day(info[p]["first_ok_time"]) for p in ps},
            "has_post_genesis": any(h > 0 for h in hs),
        })
    out.sort(key=lambda f: (-len(f["names"]), f["parent"], f["stem"]))
    return out


# --------------------------------------------------------------------------
# Per-network run
# --------------------------------------------------------------------------
def run_net(c, net):
    t0 = utcnow()
    print(f"[{net}] start {t0}", file=sys.stderr)
    R = {"endpoints": NETS[net], "run_started_utc": t0}

    data, _ = gql(c, net, Q_LATEST)
    snapshot = data["latestBlockHeight"]
    R["snapshot"] = {"indexer_latest_block_height": snapshot,
                     "rule": "every indexer query is bounded by block_height <= this height"}

    raw, logs = {}, {}
    for kind in ("add_package", "enable_package", "reject_package", "add_package_failed"):
        raw[kind], logs[kind] = fetch_txs(c, net, kind, snapshot)
        print(f"[{net}] {kind}: {len(raw[kind])} txs in {len(logs[kind])} requests", file=sys.stderr)

    # ---- deployments (one row per MsgAddPackage message)
    rows = []
    for t in raw["add_package"]:
        for mi, m in enumerate(t["messages"]):
            if m["typeUrl"] != "add_package":
                continue
            v = m["value"]
            rows.append({"h": t["block_height"], "i": t["index"], "mi": mi, "hash": t["hash"],
                         "ok": t["success"], "path": (v.get("package") or {}).get("path"),
                         "creator": v.get("creator")})
    undecoded = sum(1 for r in rows if not r["path"])

    enables = [(t["block_height"], m["value"]) for t in raw["enable_package"] if t["success"]
               for m in t["messages"] if m["typeUrl"] == "enable_package"]
    rejects = [(t["block_height"], m["value"]) for t in raw["reject_package"] if t["success"]
               for m in t["messages"] if m["typeUrl"] == "reject_package"]
    enabled_at = defaultdict(list)
    for h, v in enables:
        enabled_at[v["pkg_path"]].append({"height": h, "pkg_height": v["pkg_height"]})
    rejected_at = defaultdict(list)
    for h, v in rejects:
        rejected_at[v["pkg_path"]].append(h)

    # ---- block times for every add_package height + enable heights + snapshot + genesis
    heights = {r["h"] for r in rows} | {h for h, _ in enables} | {0, snapshot}
    times, n_blk_req, missing, chain_ids = fetch_block_times(c, net, heights)
    R["chain_id"] = chain_ids
    R["snapshot"]["snapshot_block_time_utc"] = times.get(snapshot)
    R["snapshot"]["genesis_block_time_utc"] = times.get(0)
    print(f"[{net}] block times: {len(times)} heights in {n_blk_req} requests, missing {len(missing)}",
          file=sys.stderr)

    # ---- per-path info
    info = {}
    for r in rows:
        p = r["path"]
        if not p:
            continue
        i = info.setdefault(p, {"ok_submissions": 0, "failed_submissions": 0, "first_ok_height": None,
                                "first_ok_time": None, "creators": set()})
        if r["ok"]:
            i["ok_submissions"] += 1
            i["creators"].add(r["creator"])
            if i["first_ok_height"] is None:
                i["first_ok_height"], i["first_ok_time"] = r["h"], times.get(r["h"])
        else:
            i["failed_submissions"] += 1
    ok_paths = {p for p, i in info.items() if i["ok_submissions"]}
    genesis_paths = {r["path"] for r in rows if r["ok"] and r["h"] == 0}
    live_derived = genesis_paths | (set(enabled_at) & ok_paths)

    # ---- RPC cross-check: live (qpaths) and parked (qinertpaths)
    rpc = {"queried_at_utc": utcnow()}
    qlog = []
    rpc_live, unresolved = [], []
    for pfx in ("gno.land/r/", "gno.land/p/"):
        got, bad = list_paths(c, net, "qpaths", pfx, qlog)
        rpc_live += got
        unresolved += bad
    inert, bad_inert = list_paths(c, net, "qinertpaths", "gno.land/", qlog)
    rpc_live, inert = set(rpc_live), set(inert)
    rpc.update({
        "qpaths_live_paths": len(rpc_live),
        "qpaths_live_by_kind": dict(Counter(kind_of(p) for p in rpc_live)),
        "qpaths_unresolved_prefixes": unresolved,
        "qinertpaths_parked_paths": len(inert),
        "qinertpaths_unresolved_prefixes": bad_inert,
        "requests": len(qlog),
        "timeouts_then_split": sum(1 for x in qlog if x["error"]),
        "live_in_rpc_not_in_indexer_derivation": sorted(rpc_live - live_derived),
        "live_in_indexer_derivation_not_in_rpc": sorted(live_derived - rpc_live),
        "note": "RPC state is read a few minutes after the indexer snapshot; vm/qpaths lists only "
                "live packages, vm/qinertpaths only parked ones.",
    })
    R["rpc_crosscheck"] = rpc

    for p, i in info.items():
        if not i["ok_submissions"]:
            i["status"] = "never_submitted_ok"
        elif p in live_derived:
            i["status"] = "live"
        elif p in inert:
            i["status"] = "parked"
        elif p in rejected_at:
            i["status"] = "rejected"
        else:
            i["status"] = "not_live"

    # ---- 1. totals
    def split(paths):
        k = Counter(kind_of(p) for p in paths)
        return {"total": len(paths), "r": k.get("r", 0), "p": k.get("p", 0), "other": k.get("other", 0)}

    ok_rows = [r for r in rows if r["ok"]]
    R["deployments"] = {
        "msg_add_package_total": len(rows),
        "msg_add_package_in_successful_txs": split([r["path"] for r in ok_rows]),
        "msg_add_package_in_failed_txs": sum(1 for r in rows if not r["ok"]),
        "msg_add_package_at_genesis": sum(1 for r in ok_rows if r["h"] == 0),
        "msg_add_package_post_genesis_ok": sum(1 for r in ok_rows if r["h"] > 0),
        "add_package_txs": len(raw["add_package"]),
        "undecoded_messages": undecoded,
        "distinct_paths_submitted_ok": split(ok_paths),
        "distinct_paths_live": split(live_derived),
        "distinct_paths_live_post_genesis": split(live_derived - genesis_paths),
        "paths_with_2plus_ok_submissions": sum(1 for p in ok_paths if info[p]["ok_submissions"] > 1),
        "status_of_submitted_paths": dict(Counter(info[p]["status"] for p in ok_paths)),
        "definitions": {
            "msg_add_package_in_successful_txs": "MsgAddPackage messages whose tx succeeded "
                                                 "(genesis + post-genesis). Post-genesis ones are parked "
                                                 "until enabled.",
            "distinct_paths_live": "added at genesis, or enabled by a successful MsgEnablePackage",
        },
    }

    # ---- approval flow + failures
    post_ok = [r for r in ok_rows if r["h"] > 0]
    enabled_pairs = {(p, e["pkg_height"]) for p, es in enabled_at.items() for e in es}
    R["approval_flow"] = {
        "enable_package_msgs_ok": len(enables),
        "reject_package_msgs_ok": len(rejects),
        "approvers": dict(Counter(v["approver"] for _, v in enables)),
        "post_genesis_ok_submissions_enabled_same_height": sum(
            1 for r in post_ok if (r["path"], r["h"]) in enabled_pairs),
        "post_genesis_ok_submissions": len(post_ok),
        "enables_for_paths_never_submitted_ok": sorted(set(enabled_at) - ok_paths),
    }
    # A path that went live more than once was replaced in place. On gno master,
    # AddPackage refuses a live path ("package already exists") unless the live
    # package is private (gnomod private = true) and the submitter is its original
    # creator; the new code then runs over the realm state persisted at that path.
    went_live = {p: ([0] if p in genesis_paths else []) + [e["height"] for e in enabled_at.get(p, [])]
                 for p in live_derived}
    in_place = {p: hs for p, hs in went_live.items() if len(hs) >= 2}
    R["in_place_redeploys"] = {
        "paths_made_live_more_than_once": len(in_place),
        "by_kind": dict(Counter(kind_of(p) for p in in_place)),
        "times_made_live_distribution": dict(Counter(len(hs) for hs in in_place.values())),
        "paths": {p: {"went_live_heights": hs, "went_live_dates_utc": [day(times.get(h)) for h in hs],
                      "creators": sorted(info[p]["creators"])}
                  for p, hs in sorted(in_place.items())},
        "note": "Counted from genesis + successful MsgEnablePackage. On gno master only a private "
                "package (gnomod private = true) can be re-added at its own path, by its original "
                "creator, and the new code takes over the realm state stored there.",
    }
    # Verify the private flag on the live gnomod.toml (vm/qfile), at most 30 paths.
    for p in sorted(in_place)[:30]:
        gm, e = abci(c, net, "vm/qfile", p + "/gnomod.toml")
        R["in_place_redeploys"]["paths"][p]["gnomod_private_true"] = (
            None if e else bool(re.search(r"(?m)^\s*private\s*=\s*true\b", gm)))
    flags = [v.get("gnomod_private_true") for v in R["in_place_redeploys"]["paths"].values()]
    R["in_place_redeploys"]["gnomod_checked"] = sum(f is not None for f in flags)
    R["in_place_redeploys"]["gnomod_private_true"] = sum(f is True for f in flags)
    fail_kinds = Counter()
    exists = []
    for t in raw["add_package_failed"]:
        log = t["response"]["log"] or ""
        m = re.search(r"Data: ([\w.]+)\{", log)
        k = m.group(1) if m else ("out of gas" if "gas used" in log and "exceeds" in log
                                  else (t["response"]["error"] or log.split("\n")[0])[:80])
        fail_kinds[k] += 1
        if k == "vm.PkgExistError":
            exists += [m2["value"]["package"]["path"] for m2 in t["messages"]
                       if m2["typeUrl"] == "add_package"]
    R["failed_add_package_txs"] = {
        "txs": len(raw["add_package_failed"]),
        "by_error": dict(fail_kinds.most_common()),
        "package_already_exists_paths": sorted(set(exists)),
        "note": "vm.PkgExistError = an add_package to a path that already holds a package "
                "(paths are immutable).",
    }

    # ---- 5. date range
    ok_h = sorted(r["h"] for r in ok_rows)
    post_h = [h for h in ok_h if h > 0]
    R["date_range_utc"] = {
        "genesis_block_time": times.get(0),
        "snapshot_block_time": times.get(snapshot),
        "first_post_genesis_add_package": times.get(post_h[0]) if post_h else None,
        "last_add_package": times.get(ok_h[-1]) if ok_h else None,
    }

    # ---- 2. strict version families (realms)
    live_r = {p for p in live_derived if kind_of(p) == "r"}
    ok_r = {p for p in ok_paths if kind_of(p) == "r"}
    fam_live = build_families(live_r, info)
    fam_ok = build_families(ok_r, info)
    fam_p = build_families({p for p in live_derived if kind_of(p) == "p"}, info)
    R["version_families"] = {
        "rule": "realm paths (/r/) grouped by base path after stripping a trailing element "
                "matching ^v[0-9]+$; an unversioned base counts as version '(none)'",
        "over_live_realms": {"realm_paths": len(live_r),
                             "distinct_bases": len({split_version(p)[0] for p in live_r}),
                             **family_counts(fam_live)},
        "over_all_submitted_realms": {"realm_paths": len(ok_r),
                                      "distinct_bases": len({split_version(p)[0] for p in ok_r}),
                                      **family_counts(fam_ok)},
        "packages_p_same_rule_over_live": family_counts(fam_p),
        "realm_paths_ending_in_vN_live": sum(1 for p in live_r if split_version(p)[1]),
        "realm_paths_with_non_trailing_vN_element_live": sum(
            1 for p in live_r if any(VERSION_RE.match(e) for e in p.split("/")[:-1])),
        "families_live": fam_live,
        "families_submitted_not_live_only": [f for f in fam_ok if f["base"] not in
                                             {g["base"] for g in fam_live}],
    }
    # Up to 15 examples: most versions first, then longest span; at most 2 per namespace
    # (first three path elements) so one busy deployer does not fill the list.
    post = sorted((f for f in fam_live if f["genesis_class"] != "genesis_only"),
                  key=lambda f: (-f["n_versions"], -(f["span_days_first_to_last_version"] or 0),
                                 f["base"]))
    gen = [f for f in fam_live if f["genesis_class"] == "genesis_only"]
    ex, per_ns = [], Counter()
    for f in post:
        ns = "/".join(f["base"].split("/")[:3])
        if per_ns[ns] >= 2:
            continue
        per_ns[ns] += 1
        ex.append(f)
        if len(ex) == 15:
            break
    ex += [f for f in post if f not in ex][:15 - len(ex)]   # top up if few namespaces
    ex += gen[:15 - len(ex)]
    R["examples"] = [{
        "base": f["base"], "class": f["genesis_class"],
        "span_days_first_to_last_version": f["span_days_first_to_last_version"],
        "versions": {m["version"]: {"first_submit_date_utc": m["first_submit_date_utc"],
                                    "height": m["first_submit_height"], "status": m["status"]}
                     for m in f["members"]},
    } for f in ex]
    R["examples_selection"] = ("families with a post-genesis version, sorted by number of versions "
                               "then span; max 2 per namespace, then topped up in the same order "
                               "if fewer than 15; genesis-only families last")

    # ---- 3. heuristic name-suffix families
    h_live = heuristic_families(live_r, info)
    R["heuristic_name_suffix_families"] = {
        "label": "HEURISTIC",
        "rule": "realm paths with the same parent whose last element (after stripping a trailing "
                f"/vN) is a stem or stem + [-_]?v?N with N <= {HEURISTIC_MAX_N} "
                "(hello, hello2, hello-v2, hello_v2, hellov2); needs 2+ distinct names",
        "known_false_positives": "numbered siblings that are not versions (level1/level2, "
                                 "token0/token1, test1/test2)",
        "over_live_realms": {
            "families": len(h_live),
            "with_bare_stem_present": sum(f["bare_stem_present"] for f in h_live),
            "with_post_genesis_member": sum(f["has_post_genesis"] for f in h_live),
            "paths_in_families": sum(len(f["paths"]) for f in h_live),
        },
        "families": h_live,
    }

    # ---- 4. import check on up to 10 strict families
    eligible = [f for f in fam_live if f["genesis_class"] != "genesis_only"]
    pool = "families with a post-genesis version"
    if len(eligible) < SAMPLE_SIZE:
        eligible = eligible + [f for f in fam_live if f["genesis_class"] == "genesis_only"]
        pool = "families with a post-genesis version, topped up with genesis-only families"
    sample = (eligible if len(eligible) <= SAMPLE_SIZE
              else random.Random(SAMPLE_SEED).sample(sorted(eligible, key=lambda f: f["base"]),
                                                     SAMPLE_SIZE))
    checks = []
    for f in sorted(sample, key=lambda f: f["base"]):
        newest = f["members"][-1]["path"]
        older = [m["path"] for m in f["members"][:-1]]
        listing, err = abci(c, net, "vm/qfile", newest)
        chk = {"base": f["base"], "newer": newest, "older": older, "files_checked": [],
               "imports_older_in_non_test_files": [], "imports_older_in_test_files": [],
               "qfile_error": err}
        for fn in [x for x in listing.splitlines() if x.endswith(".gno")]:
            src, ferr = abci(c, net, "vm/qfile", f"{newest}/{fn}")
            chk["files_checked"].append(fn)
            if ferr:
                chk.setdefault("file_errors", {})[fn] = ferr
                continue
            for ip, line in parse_imports(src):
                if ip in older:
                    key = "imports_older_in_test_files" if fn.endswith("_test.gno") \
                        else "imports_older_in_non_test_files"
                    chk[key].append({"file": fn, "import": ip, "line": line})
        chk["imports_older"] = bool(chk["imports_older_in_non_test_files"])
        imported = sorted({x["import"] for x in chk["imports_older_in_non_test_files"]})
        chk["imported_older_paths"] = imported
        chk["imports_an_older_vN_path"] = any(split_version(p)[1] for p in imported)
        chk["imports_unversioned_base"] = f["base"] in imported
        # File listing of each imported older realm, to show what it is (e.g. proxy.gno).
        for p in imported:
            lst, e = abci(c, net, "vm/qfile", p)
            chk.setdefault("imported_older_file_listing", {})[p] = e or lst.splitlines()
        checks.append(chk)
    R["import_check"] = {
        "method": "vm/qfile on the newest live version: list files, read each .gno file, parse "
                  "import statements, match against the family's older paths. _test.gno files "
                  "reported separately (test imports do not carry state).",
        "sampling": {"pool": pool, "pool_size": len(eligible), "seed": SAMPLE_SEED,
                     "sampled": len(sample)},
        "families_where_newer_imports_older": sum(x["imports_older"] for x in checks),
        "of_which_import_unversioned_base": sum(x["imports_unversioned_base"] for x in checks),
        "of_which_import_an_older_vN_path": sum(x["imports_an_older_vN_path"] for x in checks),
        "families_where_older_imported_only_in_tests": sum(
            (not x["imports_older"]) and bool(x["imports_older_in_test_files"]) for x in checks),
        "families_checked": len(checks),
        "checks": checks,
    }

    vf = R["version_families"]["over_live_realms"]
    R["headline"] = {
        "msg_add_package_ok": R["deployments"]["msg_add_package_in_successful_txs"],
        "distinct_paths_submitted_ok": R["deployments"]["distinct_paths_submitted_ok"],
        "distinct_paths_live": R["deployments"]["distinct_paths_live"],
        "live_realm_paths": vf["realm_paths"],
        "live_realm_bases": vf["distinct_bases"],
        "strict_realm_families_2plus_live": vf["families_2plus"],
        "share_of_live_realm_bases_with_2plus_versions": round(
            vf["families_2plus"] / vf["distinct_bases"], 4) if vf["distinct_bases"] else None,
        "live_realm_paths_in_families": vf["paths_in_families"],
        "strict_realm_families_with_post_genesis_version": vf["with_post_genesis_version"],
        "strict_realm_families_genesis_only": vf["genesis_only"],
        "strict_realm_families_span_1_day_or_more": vf["span_1_day_or_more"],
        "strict_realm_families_span_7_days_or_more": vf["span_7_days_or_more"],
        "strict_realm_families_distinct_creators": vf["distinct_creators"],
        "heuristic_name_suffix_families_live": len(h_live),
        "import_check": f"{R['import_check']['families_where_newer_imports_older']}"
                        f"/{R['import_check']['families_checked']} newer versions import an older path "
                        f"in non-test code ({R['import_check']['of_which_import_unversioned_base']} "
                        f"import the unversioned base, "
                        f"{R['import_check']['of_which_import_an_older_vN_path']} an older vN path)",
        "failed_add_package_package_already_exists": fail_kinds.get("vm.PkgExistError", 0),
        "in_place_redeploys_paths": R["in_place_redeploys"]["paths_made_live_more_than_once"],
    }

    # ---- compact raw tables
    R["request_log"] = {k: v for k, v in logs.items()}
    R["request_log"]["getBlocks_requests"] = n_blk_req
    R["request_log"]["getBlocks_missing_heights"] = missing
    R["request_log"]["rpc_paths_queries"] = qlog
    R["paths"] = {
        "columns": ["path", "kind", "status", "ok_submissions", "failed_submissions",
                    "first_ok_height", "first_ok_time_utc", "creators", "enabled_heights",
                    "rejected_heights"],
        "rows": [[p, kind_of(p), i["status"], i["ok_submissions"], i["failed_submissions"],
                  i["first_ok_height"], i["first_ok_time"], sorted(i["creators"]),
                  [e["height"] for e in enabled_at.get(p, [])], rejected_at.get(p, [])]
                 for p, i in sorted(info.items())],
    }
    R["deployment_rows"] = {
        "columns": ["block_height", "tx_index", "msg_index", "tx_hash", "success", "path", "creator"],
        "rows": [[r["h"], r["i"], r["mi"], r["hash"], r["ok"], r["path"], r["creator"]] for r in rows],
    }
    R["run_finished_utc"] = utcnow()
    print(f"[{net}] done {R['run_finished_utc']}", file=sys.stderr)
    order = ["chain_id", "endpoints", "run_started_utc", "run_finished_utc", "snapshot",
             "date_range_utc", "headline", "deployments", "approval_flow", "in_place_redeploys",
             "failed_add_package_txs", "rpc_crosscheck", "version_families", "examples",
             "examples_selection", "heuristic_name_suffix_families", "import_check"]
    return {**{k: R[k] for k in order if k in R}, **{k: v for k, v in R.items() if k not in order}}


def _dict_free(x):
    if isinstance(x, dict):
        return False
    return all(_dict_free(y) for y in x) if isinstance(x, list) else True


def dumps(o, level=0):
    """JSON with one-space indent, but dict-free lists (table rows) kept on one line each."""
    pad, pad1 = " " * level, " " * (level + 1)
    if isinstance(o, dict):
        if not o:
            return "{}"
        body = ",\n".join(f"{pad1}{json.dumps(str(k))}: {dumps(v, level + 1)}" for k, v in o.items())
        return "{\n" + body + "\n" + pad + "}"
    if isinstance(o, list) and o:
        if _dict_free(o) and all(not isinstance(x, list) for x in o) and len(json.dumps(o)) <= 100:
            return json.dumps(o, ensure_ascii=False)
        items = [json.dumps(x, ensure_ascii=False) if _dict_free(x) else dumps(x, level + 1) for x in o]
        return "[\n" + ",\n".join(pad1 + s for s in items) + "\n" + pad + "]"
    return json.dumps(o, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nets", default="onyx,mainnet")
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    a = ap.parse_args()
    c = Client()
    doc = {
        "generated_by": "scripts/data/redeploys.py",
        "run_started_utc": utcnow(),
        "run_finished_utc": None,
        "read_only": True,
        "headline": {},
        "graphql_queries": {**Q_TXS, "latest": Q_LATEST, "block_times": Q_BLOCK_TIMES},
        "graphql_where_templates": WHERE_TEMPLATES,
        "rpc_queries": {
            "live_paths": "abci_query path=vm/qpaths?limit=10000 data=<prefix> (prefix split "
                          "one character deeper on node timeout)",
            "parked_paths": "abci_query path=vm/qinertpaths?limit=10000 data=gno.land/",
            "files": "abci_query path=vm/qfile data=<pkgpath> (listing) and <pkgpath>/<file> (body)",
        },
        "networks": {},
    }
    for net in [n.strip() for n in a.nets.split(",") if n.strip()]:
        doc["networks"][net] = run_net(c, net)
    doc["run_finished_utc"] = utcnow()
    doc["headline"] = {net: R["headline"] for net, R in doc["networks"].items()}
    doc["requests_per_host"] = dict(c.count)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(dumps(doc) + "\n", encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)", file=sys.stderr)


if __name__ == "__main__":
    main()
