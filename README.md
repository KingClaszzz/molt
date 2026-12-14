# Molt

A Gno realm can't be changed after it's deployed. Its next version is a new
package path, and that path starts empty. Molt is a `/p/` package that moves
the old version's records and coins into the new one, on today's chain, with
no VM change.

The new version can't open until the old version's record count, digest and
coins match what the new version reports it stored and received. That catches a successor that loses data by
mistake. A successor written to lie is a matter for people, not code: its
code must be on chain before the notice period starts, so users can read it
and leave first.

| | Copy with a script | Proxy (as in `r/gov/dao`) | VM migration ([#6253](https://github.com/gnolang/gno/pull/6253)) | Molt |
|---|---|---|---|---|
| Runs on today's chain | yes | yes | no: consensus change, draft | yes |
| Who decides the new code | the deployer | whoever controls the proxy, at once | one upgrade authority | the old version names one successor, on chain, with a notice period |
| The new version can change its data model | yes | no: storage types stay | n/a | yes |
| Checked that nothing was lost | no | no copy is made | no copy is made | count, digest and coins, before the new version opens |
| If the move fails halfway | two half-filled realms | n/a | n/a | nothing changes; after a deadline anyone can reopen the old version |

## On Onyx

| Path | What it is |
|---|---|
| [`p/.../molt/v0`](https://onyx.testnets.gno.land/p/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/molt/v0) | the package |
| [`r/.../jar/v0`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0) | a savings jar, first version |
| [`r/.../jarbug/v1`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1) | a broken successor: it cuts long notes, so Molt refuses it |
| [`r/.../jar/v1`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1) | the working successor: adds savings goals, took over v0 |
| [`r/.../jar/v2`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2) | the next one: v1 has announced it, and the move is left for you |

The namespace is `g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q`. Every
transaction of the demo, including the calls that were meant to fail, is in
[`docs/evidence/onyx-1.md`](docs/evidence/onyx-1.md) with its block and hash.
[`web/index.html`](web/index.html) is a status page that reads all four
realms from the Onyx RPC in the browser, and shows a line diff between any
two versions, so you can see what a successor changes before it moves.

## Try it: finish the v1 → v2 move yourself

v1 has announced v2, v2 has checked in, and the notice period is over.
Unless someone got there first, nobody has run the move. You need an Onyx key
with a few GNOT for gas.

1. Optional: open a jar in v1 first, so your own jar moves with the others.
   ```
   gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 \
     -func Deposit -args "moving to v2" -send 1000000ugnot \
     -gas-fee 1000000ugnot -gas-wanted 20000000 -broadcast \
     -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 YOURKEY
   ```
2. Copy the jars: call `Pull` on `jar/v2` (its page has the form).
3. Call `Finish` on `jar/v2`. It checks the copy against v1 and opens v2.
4. Open v1: it says it moved, with a digest. v2 shows the same digest and
   your jar, with the new "last change" column.

If you call `Pull` and stop there, v1 stays frozen and anyone can carry on
with `Pull` and `Finish`. If nobody finishes within 2,400 blocks (about 2.4
hours on Onyx), anyone can thaw v1 and v2 is burned for good.

## The problem

We counted realms on Onyx and mainnet whose paths differ only by a version
suffix (2026-12-11, script output in
[`docs/data/redeploys.json`](docs/data/redeploys.json)):

- Mainnet: 64 of 416 realm names (15.4%) have two or more versions. In 46
  of them the versions were published at least a week apart, so these are
  upgrades, not quick redeploys. They come from 6 deployers, 51 of them from
  one (`g1manfred…`).
- Onyx: 358 of 2,674 realm names (13.4%) have two or more live versions.
  Most are testnet redeploys made within a day; 39 span a week or more.

In 20 sampled families we read the newer version's imports. Four import an
unversioned base realm that holds the state (the proxy pattern) and one only
reads from v0. None imports the older version to copy its records.

A deployer who wants to keep user data today reads the old realm and writes
each record into the new one with their own key. Users trust that the copy is
complete and that every coin arrived. Issue
[gnolang/gno#1835](https://github.com/gnolang/gno/issues/1835) asks for state
migration.

## How a move works

The old version holds a `molt.Source`, the new one a `molt.Sink`.

1. **`Announce`** on v0, by its admin: names the successor and says in one
   line what changes.
2. **Check-in**: the successor calls v0 from its own code (`Ready` in the
   jar realms, anyone can trigger it). A realm that isn't private can't
   change once deployed, so from here on the code users review is the code
   that will run. The notice period starts now, not at the announcement.
3. **Notice period**: users read the new code at `<path>$source` and can
   leave. Copying is refused until it ends.
4. **`Pull(max)`** on v1, by anyone: v1 takes the next records from v0,
   stores them, and reads each one back through its own `Get`, in v0's
   format. The first pull freezes v0.
5. **`Finish`** on v1, by anyone: v0 seals its count and digest and sends
   its coins. v1 checks the count, the number of records it actually holds,
   the digest, the coins that arrived and what it now owes its users. One
   mismatch reverts the whole transaction, and v0 keeps everything.
6. **`Thaw`** on v0, by anyone, after the deadline: if a move stalls, v0
   reopens. That successor is burned and can never be announced again.

A realm can hold a Sink and a Source, so moves chain: v0 → v1 → v2. A realm
can't announce its own move while it is still moving in.

Design, digest and threat model: [`docs/DESIGN.md`](docs/DESIGN.md).

## The demo on Onyx

The demo is staged: the jars belong to three test keys we control
(`demo-alice`, `demo-bob`, `demo-carol`), and the admin is our deploy key.
No one else's coins are involved. [`scripts/demo.sh`](scripts/demo.sh) runs
it in steps:

1. Three keys open jars in v0.
2. The admin announces `jarbug/v1`, a successor whose `Put` cuts notes to 16
   bytes. It checks in, waits out the notice and copies v0. Its `Finish`
   fails with `molt: digest mismatch`. v0 stays frozen, and a withdrawal is
   refused.
3. After the deadline, anyone thaws v0. Announcing `jarbug/v1` again is
   refused: it is burned. Its page shows each note as v0 held it next to how
   jarbug stored it.
4. The admin announces `jar/v1`, and it checks in. Calls that must fail are
   sent to the chain anyway, without simulation, so they land in blocks and
   fail there. One of them is v1 trying to announce v2 before v1 has opened.
5. After the notice, `jar/v1` pulls and finishes. v0 refuses every write and
   its page points to v1. Bob withdraws and sets a goal in v1.
6. v1 announces v2, and v2 checks in. The rest is the "Try it" section.

## Use it in your realm

The old version implements `molt.Exporter` over its own storage:

```go
type Exporter interface {
	Len() int
	At(i int) (key, value string) // records in a fixed order
	Escrow() int64                // ugnot the realm owes its users
}

func init(cur realm) {
	src = molt.NewSource(0, cur, exporter{}, nil, noticeBlocks, deadlineBlocks)
}

func CheckIn(cur realm)                   { src.CheckIn(0, cur) }
func Export(cur realm, max int) string    { return src.Export(0, cur, max) }
func Seal(cur realm) (int, string, int64) { return src.Seal(0, cur) }
func Thaw(cur realm)                      { src.Thaw(0, cur) }
```

It calls `src.AssertWritable()` at the top of every function that changes
state. `Announce` and `Cancel` are yours to guard: an admin, a DAO vote.

The new version implements `molt.Importer` (`Put`, `Get`, `Len`, `Escrow`)
and runs the move:

```go
func init(cur realm) {
	snk = molt.NewSink(0, cur, predecessor, importer{})
	src = molt.NewSource(0, cur, exporter{}, snk, noticeBlocks, deadlineBlocks) // for its own successor
}

func Ready(cur realm)          { jarv0.CheckIn(cross(cur)) }
func Pull(cur realm, max int) int {
	return snk.Ingest(0, cur, jarv0.Export(cross(cur), max))
}
func Finish(cur realm) {
	snk.Finish(0, cur, func() (int, string, int64) { return jarv0.Seal(cross(cur)) })
}
```

It calls `snk.AssertLive()` in every user-facing write.
[`r/jar/v0`](r/jar/v0/jar.gno), [`r/jar/v1`](r/jar/v1/jar.gno) and
[`r/jar/v2`](r/jar/v2/jar.gno) are complete examples.

`Banner(noun)` on both types returns Markdown for your `Render`, and `JSON()`
returns the state for clients. The jar realms expose it as `Move()`:

```
gnokey query vm/qeval -data 'gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1.Move()' \
  -remote https://rpc.onyx.testnets.gno.land:443
```

## What Molt does not protect against

- **A successor written to lie.** It can skip the checks in its own `Get`
  and take the coins at `Seal`. This is the implementation-substitution
  class in gno's security notes. Molt's answer is timing: the successor's
  code is on chain before the notice period starts and can't change after,
  and users can withdraw until the freeze.
- **A private successor.** A realm marked `private = true` can be redeployed
  in place by its creator, so its check-in proves less. Don't announce one
  unless you trust its creator.
- **Later edits to stored records.** The Sink checks each record as it is
  stored, and `Finish` checks that the record count still matches. A `Put`
  that rewrites an earlier record's value without dropping it is not caught.
- **A deadline that is too short.** Anyone can open many small jars during
  the notice, and every record must be copied before the deadline. Molt
  adds one block to the deadline per 100 records, which covers the extra
  `Pull` calls, but the base deadline still has to leave time for people to
  show up and run them.
- **Coins sent straight to the realm** outside `Deposit` aren't in its
  escrow and stay behind.
- A realm has to include a `Source` before it is deployed. Only native
  `ugnot` held in escrow moves with `Seal`; token balances move as records.

## Gas

From a local node with 60 jars ([`docs/evidence/bench-60.md`](docs/evidence/bench-60.md)):

| Call | Gas |
|---|---|
| `Pull` | about 1.95M per record, plus about 6.7M per call |
| `Finish` | 7.6M |
| `Deposit` | 6.2M to 9.4M |
| `Announce` | 4.4M to 4.9M |

Storage costs more than gas where it is 100 ugnot per byte, as on mainnet.
Measured on a local node with that price: deploying the five packages stores
157 KB (about 15.7 GNOT), and the whole demo stores about 2.5 GNOT more.

## Run it

With gno v1.8.1 and `GNOROOT` pointing at a gno checkout of the same
version:

```
gno test ./p/molt/v0 ./r/jar/v1 ./r/jar/v2 ./r/jarbug/v1
```

Or with the scripts (WSL or Linux):

```
scripts/setup.sh      # gno v1.8.1 into ~/gno-bin, its source into ~/gno
scripts/check.sh      # tests, lint and format
scripts/dev.sh        # local node with the demo keys funded
scripts/rehearse.sh   # the whole demo on that node, about five minutes
```

`CHAIN=onyx` or `CHAIN=mainnet` runs `deploy.sh`, `rehearse.sh` and
`demo.sh` against Onyx or gno.land mainnet. On mainnet every amount in the
demo is divided by 10 and fees follow its gas price.

Tests: 24 unit tests in `p/molt/v0` (codec, digest, every state change and
refusal, randomized moves) and 7 filetests: the full move, the refusals,
every page state, the broken successor, the thaw, a stopped successor and
escaped notes, and v0 → v1 → v2.

## Layout

```
p/molt/v0      the package: Source, Sink, digest, codec, Banner, JSON
r/jar/v0       demo app, first version
r/jar/v1       second version: adds goals, takes over v0
r/jar/v2       third version: shows each jar's last change, takes over v1
r/jarbug/v1    a successor that cuts notes, so Molt refuses it
web/           status page, one static file
scripts/       setup, checks, local node, deploy, demo, gas bench
docs/          design, data, evidence
```
