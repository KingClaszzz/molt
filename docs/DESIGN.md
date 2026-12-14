# Molt: design

## Problem

A Gno realm cannot be changed once it is deployed. A new version is a new
package path (`.../v0` becomes `.../v1`) that starts with empty state.

- gnolang/gno [#1835](https://github.com/gnolang/gno/issues/1835) ("State
  Migration between Realm versions") is open.
- PR [#6253](https://github.com/gnolang/gno/pull/6253) is a draft that carries
  state on an in-place redeploy at the VM level. It is consensus-breaking,
  "not meant to merge as is", and lets one `[upgrade] authority` address
  redeploy.
- `effective-gno.md` lists the upgrade pattern as a TODO.
- [#6455](https://github.com/gnolang/gno/issues/6455) says: "Before migrating
  to a new version, users should be able to review the code changes and
  understand what they are trusting."

Today a project that wants to keep its users' data has its deployer read the
old realm and write every record into the new one. Users then have to trust
that the copy is faithful and the funds were moved in full.

Molt is a userland pattern that works on today's chain with no VM change:

1. The old version announces its successor on chain. The successor checks in
   from its own code, and users get a notice period to read that code and
   leave if they disagree.
2. The new version pulls the old version's records and coins itself.
3. The chain checks that the new version stored exactly what the old one
   held before the new version opens.

## Parts

- `p/<ns>/molt/v0`: the library. A `Source` goes in the old realm and a
  `Sink` in the new one. The library has no state of its own: both objects
  live in the realm that creates them.
- `r/<ns>/jar/v0`, `jar/v1` and `jar/v2`: a small savings-jar app built with
  Molt. Users put GNOT in a jar with a note. v1 changes the data model to add
  savings goals; v2 adds the block of each jar's last change. The demo moves
  v0 to v1 live on Onyx and leaves v1 to v2 for visitors to run.
- `r/<ns>/jarbug/v1`: a successor that cuts long notes while importing, so
  Molt refuses it.

## Source states (old realm)

```
            Announce              first Export (successor, after
  LIVE ─────────────────► ANNOUNCED ─────────────────────► FROZEN
                          (CheckIn starts the notice)     notice)
   ▲  ◄────────────────────┘                                 │  │
   │         Cancel                                           │  │ Seal (successor,
   │                                                          │  │ cursor == total)
   └─────────── Thaw (anyone, after deadline) ────────────────┘  ▼
                                                                MOVED (final)
```

- **LIVE**: normal operation.
- **ANNOUNCED**: the successor path, a short note on what changes, and the
  announcement height are public. Users keep full use of the realm, so anyone
  who disagrees with the new code can withdraw. The successor then calls
  `CheckIn` from its own code. That call can only come from code that is
  deployed, and a realm that isn't private can't change after that, so the
  notice period counts from the check-in, not from the announcement. Export
  is refused until the successor has checked in and `notice` blocks have
  passed.
- **FROZEN**: set by the first Export. The app calls `AssertWritable()` at
  the top of every function that changes state, so state cannot change under
  the copy. Export hands out records in order from an internal cursor and
  folds each one into a running digest.
- **MOVED**: set by Seal once every record has been exported. Seal sends the
  escrowed coins to the successor's address and returns the count, the digest
  and the coin amount. The realm stays read-only for good, and its page links
  to the successor.
- **Thaw**: if the successor has not sealed within `deadline` blocks of the
  freeze, anyone can return the source to LIVE. The window is `deadline` blocks plus one per
  `MaxBatch` records, so filling the realm with small records during the
  notice can't make the copy too long to finish. A broken successor can
  stall a migration, and block withdrawals, for at most that window; it can't
  take the coins. A successor
  that was thawed is burned and cannot be announced again, because its sink
  already holds a partial copy.

**Who may Announce and Cancel is the realm's decision, not Molt's.** The
library takes the realm's `cur` and leaves the authorization policy (an
owner, a DAO vote, a multisig) to the realm. Molt enforces only what every
policy needs: the notice period, the freeze, the order of records, the
digest and the deadline.

## Sink states (new realm)

```
  PENDING ──Ingest──► IMPORTING ──Finish──► OPEN
```

- The new realm calls `AssertLive()` in every user-facing write, so it
  refuses writes until it is OPEN.
- `Ingest(batch)` decodes the records and stores each through the app's
  `Put`. It then reads the record back through the app's `Get` and folds what
  `Get` returns into its own digest. `Get` returns the record **in the
  predecessor's encoding, rebuilt from what the successor stored**. The new
  version can change its data model (v1 adds goals), and the check still
  covers what it reports it stored, in the old version's terms.
- `Finish(seal)` reads the realm's balance, calls `seal` (which calls the
  predecessor's `Seal`), and checks five things:
  - the sealed count equals the number of records the Sink stored
  - the app's `Len()` equals that count too, so a `Put` that overwrote or
    dropped an earlier record fails
  - the digests match
  - the realm's balance rose by exactly the coin amount
  - the app's own escrow total equals that amount

  If any check fails, the transaction panics and nothing is written. The
  source stays FROZEN (and can Thaw), and the sink stays IMPORTING.
- A realm can hold a Sink (from its predecessor) and a Source (for its own
  successor), so v0 → v1 → v2 chains work. Pass the Sink to `NewSource`:
  `Announce` is then refused until the Sink is open. Without that, a realm
  could move out while still moving in, and the coins arriving from its
  predecessor would land in a realm that no longer accepts writes.

## Digest

```
d0     = sha256("molt/v0" | source path | successor path)
d(i+1) = sha256(d(i) | len(key) | key | len(value) | value)   # lengths as 4-byte big-endian
```

The digest is bound to both paths, so a digest from one migration does not
validate another. Lengths are prefixed, so `("ab","c")` and `("a","bc")` hash
differently.

## Who can call what

| Call | Who | Check |
|---|---|---|
| `Announce`, `Cancel` | the realm's own policy | Molt: state, the realm's own Sink is open, successor path valid, not burned, not self |
| `CheckIn` | the announced successor realm only | caller is the successor, once per announcement |
| `Export` | the announced successor realm only | `cur.Previous().PkgPath() == successor`, `height ≥ checkedIn + notice` |
| `Seal` | the announced successor realm only | same caller check, cursor == total |
| `Thaw` | anyone | FROZEN and `height > frozenAt + deadline` |
| `Pull`, `Finish` (new realm) | anyone (they only crank) | Molt's checks |

Library methods that act for a realm take its `cur` as a token parameter
(`_ int, rlm realm`, as `p/demo/tests`' `ExecRlm` does). They check
`rlm.IsCurrent()` and that `rlm.PkgPath()` is the realm that created the
object, so a pointer leaked to another realm cannot drive the migration.

## Threat model

| Attack | Result |
|---|---|
| A realm other than the announced successor calls Export or Seal | refused |
| A user calls Export directly | refused (no realm path) |
| Switching the successor without warning | impossible: Cancel and re-Announce restart the notice |
| Announcing a successor that isn't deployed yet, then deploying other code after the notice | the notice only starts at the check-in, which needs deployed code |
| A realm announcing its own move while still moving in | refused until its Sink is open |
| A successor path with markup in it, to fake a link on the old version's page | refused: only `a-z 0-9 _ / .` |
| A notice or deadline so large that the height wraps | refused: both are capped at `MaxWait` |
| Export before the notice ends | refused |
| A write to the old realm during the copy | refused (FROZEN) |
| Skipping or replaying records | impossible: Export takes no start argument and reads the cursor |
| Seal before every record is exported, or twice | refused |
| The new version stores a record differently from what it received, or loses one | `Finish` refused: digest or count mismatch |
| A later `Put` drops an earlier record | `Finish` refused: `Len()` differs from the count |
| Wrong coin amount moved, or coins not credited to users | `Finish` refused: balance or escrow mismatch |
| Forged batch injected into the sink | `Finish` refused: digest mismatch |
| The successor never finishes | anyone can Thaw after the deadline; that successor is burned |
| A user writes to the new version before Finish | refused (PENDING or IMPORTING) |

## What Molt does not protect against

Molt cannot stop a successor whose own code is malicious. Such a successor
could skip the Sink checks and take the coins at Seal. The defense is the
announcement:
- the successor's code is on chain before the notice starts, and fixed
- its source is readable on chain at `<path>$source`
- users can withdraw before the freeze

Molt enforces that window on chain. v0's page links to the
successor's `$source` during the notice period, which is the review step
#6455 asks for, and the status page in `web/` shows a line diff between
the two versions, read from the chain with `vm/qfile`. Users still decide.

This is Class 3 (implementation substitution) in `gno-security.md`: the
successor supplies the `Importer`, so the Sink's check is only as honest as
the successor's `Get`. Molt narrows the attack to code that sits on chain,
unchanged, for the whole notice period. A private successor can be
redeployed in place by its creator, so this holds only for successors that
are not private.

Checked against `gno-security-guide.md`:
- §5.1a (`/p/` types with mutator methods): every method on `Source` and
  `Sink` that changes state takes the home realm's `cur` and checks
  `rlm.IsCurrent()` and the path, so a leaked pointer cannot drive them.
- §8: Molt stores no realm values, has no getter that returns an internal
  pointer, and `Burned()` returns a copy of the slice.
- Coins: `Deposit` in the jar realms pairs `cur.Previous().IsUserCall()` with
  `unsafe.OriginSend()`, as effective-gno recommends, and a filetest checks
  that a deposit routed through another realm is refused.

Other limits:
- A realm has to include a `Source` before it is deployed. Realms already
  on chain without one can't use Molt to move out.
- Records are (key, value) strings, and the app chooses the encoding.
- Only native `ugnot` held in escrow moves with Seal. GRC20 balances move as
  records.
- Batches are capped, so large realms need several `Pull` transactions. The
  cursor makes this safe across transactions. Every record has to be copied
  before the deadline, and anyone can add records during the notice, so set
  the deadline with room for the copy; Molt adds one block per `MaxBatch`
  records on top.
- The Sink checks each record when it is stored, and the count at `Finish`.
  A `Put` that rewrites an earlier record's value without dropping it is not
  caught.
- Coins sent straight to the old realm, outside its own deposit function,
  are not in its escrow and stay behind.

## Molt and the proxy pattern

`r/gov/dao` keeps state in place and swaps the implementation behind a proxy.

| | Proxy | Molt |
|---|---|---|
| Who can change behavior | whoever can swap the implementation, at once | nobody can swap the code of v0 or v1 (see below); settings an admin controls and realms they import can still change |
| User notice | none built in | `notice` blocks, enforced on chain |
| Data model | v1 must keep v0's storage types | v1 can redefine its data model |
| Old version afterwards | gone | read-only, with a receipt and a link to v1 |
| Needs governance or a VM change | depends | no |

A note on "immutable": a realm marked `private = true` in `gnomod.toml` can
be redeployed in place by its creator, and its state survives. The Molt
realms are not private. A private realm's users already trust its creator
with every line of code, so Molt adds little there.

## Reading the state

`Source.JSON()` and `Sink.JSON()` describe each object for clients. The jar
realms expose them through `Move()`, which anyone can read without a
transaction:

```
gnokey query vm/qeval -data 'gno.land/r/<ns>/jar/v1.Move()' -remote <rpc>
```

v0 returns `{"out": <source>}`, v1 returns `{"in": <sink>, "out": <source>}`,
because v1 can itself move to a v2 later. Heights that do not apply yet are 0.
The page in `web/` reads these from the Onyx RPC in the browser.

## Gas

Measured on a local node with 60 jars (`docs/evidence/bench-60.md`):

| Call | Gas |
|---|---|
| `Pull`, per record | about 1.95M, plus about 6.7M per call |
| `Pull(24)`, the largest batch measured | 53.9M |
| `Finish` | 7.6M |
| `Deposit` | 6.2M to 9.4M |
| `Announce` | 4.4M |

A realm with N records needs about N × 2M gas in `Pull` calls, spread over as
many transactions as needed. The cursor makes the batches safe to split.
