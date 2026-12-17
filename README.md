<p align="center"><img src="brand/logo.svg" width="96" alt="Molt logo"></p>

<h1 align="center">Molt</h1>

<p align="center">Move a Gno realm's records and coins to its next version, and have the chain check that nothing was lost before the new version opens.</p>

<p align="center"><a href="https://molt-five.vercel.app/"><b>Live status page</b></a> · <a href="docs/DESIGN.md">Design and threat model</a> · <a href="docs/evidence/">Evidence</a> · <a href="p/molt/v0">Package source</a> · <a href="https://github.com/gnolang/gno/issues/1835">gnolang/gno#1835</a></p>

Built for the Gnome Tavern hackathon on gno.land. The demo is staged with our
own test keys; see [What is staged](#what-is-staged).

![Molt status page](docs/screens/hero.png)

## Where it runs

| Network | State |
|---|---|
| Local node (`gnodev`) | The whole demo runs end to end: 30 transactions, every one with the outcome it was meant to have. Log: [`docs/evidence/dev.md`](docs/evidence/dev.md) |
| Onyx testnet (`onyx-1`) | All five packages are live. The same 30-transaction demo ran there on 15 Dec, blocks 1866904 to 1867136, every one with the outcome it was meant to have. `jar/v2`'s move is left for anyone to run. Log: [`docs/evidence/onyx-1.md`](docs/evidence/onyx-1.md) |
| gno.land mainnet (`gnoland-1`) | All packages are live. On 17 Dec `jar/v0` moved to [`jar/v3`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3) at block 2345531 with 3 jars and 0.85 GNOT, matching digests. The first try, to `jar/v1`, stalled and was thawed; see [the mainnet run](#the-mainnet-run). `jar/v3` has announced [`jar/v4`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4), and that move is left for anyone to run. Log: [`docs/evidence/gnoland-1.md`](docs/evidence/gnoland-1.md) |

## What it does

A Gno realm can't be changed after it's deployed. Its next version is a new
package path, and that path starts empty. Molt is a `/p/` package that moves
the old version's records and coins into the new one, on today's chain, with
no VM change.

The old version holds a `molt.Source` and the new one a `molt.Sink`. The old
version announces its successor. The successor checks in from its own code,
which starts a notice period so users can read that code and leave. Then
anyone copies the records across in batches and calls `Finish`. `Finish`
moves the coins and compares the old version's count, digest and coins with
what the new version reports it stored and received. One mismatch reverts
the transaction and the old version keeps everything. If a move stalls,
anyone can reopen the old version after a deadline.

That catches a successor that loses data by mistake. A successor written to
lie can skip the check; the defense there is that its code is on chain before
the notice starts. See [Limits](#limits).

## Who does what

| Party | What it does | Calls |
|---|---|---|
| Old version's admin | Names one successor and says in one line what changes. Can cancel; cancelling after the copy started burns that successor | `Announce`, `Cancel` on the old version |
| Successor realm | Checks in from its own code, stores each record through its own `Put` and reads it back through its own `Get` | `CheckIn`, `Export`, `Seal` on the old version, from its code |
| Anyone | Runs the move once the notice is over, or reopens a stalled move after the deadline | `Ready`, `Pull`, `Finish` on the new version; `Thaw` on the old one |
| Users | Keep using the old version during the notice, or withdraw and leave | the app's own functions |

Nobody has to trust whoever runs `Pull` and `Finish`. They can only move what
the old version exports to the successor it announced, and the successor
checks it.

## How the pieces connect

```mermaid
flowchart LR
  Admin(["v0 admin"])
  Anyone(["anyone"])
  Users(["users"])
  subgraph chain["gno.land"]
    subgraph v0["r/.../jar/v0"]
      Src["molt.Source<br/>live, announced, frozen, moved"]
    end
    subgraph v1["r/.../jar/v1"]
      Snk["molt.Sink<br/>pending, importing, open"]
      Src1["molt.Source<br/>for v2"]
    end
    Pkg["p/.../molt/v0<br/>codec, digest, checks"]
  end
  Admin -- "Announce(v1)" --> Src
  Anyone -- "Ready, Pull, Finish" --> v1
  Anyone -- "Thaw after the deadline" --> Src
  Users -- "Deposit, Withdraw" --> v0
  v1 -- "CheckIn, Export, Seal" --> Src
  Src -- "coins at Seal" --> v1
  Snk -. uses .-> Pkg
  Src -. uses .-> Pkg
```

A realm can hold a Sink and a Source at once, so moves chain: v0 → v1 → v2.
A realm can't announce its own move while it is still moving in.

## One move, step by step

```mermaid
sequenceDiagram
  autonumber
  participant A as v0 admin
  participant V0 as jar/v0 (Source)
  participant V1 as jar/v1 (Sink)
  participant K as anyone
  A->>V0: Announce(v1, "adds savings goals")
  K->>V1: Ready
  V1->>V0: CheckIn (from v1's code)
  Note over V0: notice period starts (30 blocks in the demo)
  K->>V1: Pull(50)
  V1->>V0: Export(50)
  Note over V0: the first export freezes v0
  V0-->>V1: the next records, folded into v0's digest
  Note over V1: Put each record, read it back with Get in v0's format, fold it into v1's digest
  K->>V1: Finish
  V1->>V0: Seal
  V0-->>V1: count, digest, coins (sent in the same transaction)
  Note over V1: five checks, then open
```

### What `Finish` checks

`Finish` panics on the first failed check, which reverts the seal and the
coin transfer with it:

1. the count v0 sealed equals the number of records v1 ingested (`molt: record count mismatch`);
2. the number of records v1's storage holds now equals that count, so a later `Put` can't have dropped one (`molt: record count mismatch`, "held N");
3. the digest v0 sealed equals the digest v1 built from what it read back (`molt: digest mismatch`);
4. v1's balance went up by exactly the coins v0 sealed (`molt: coins received do not match coins sent`);
5. what v1 now owes its users equals those coins (`molt: coins received do not match the realm's escrow`).

Then v1 opens and its page shows the receipt: records, coins and digest.

### What is refused before that

- `Announce` from anyone but the admin, to a path with markup in it, to a
  successor that was burned, or while the realm is still moving in.
- `CheckIn` from any realm but the announced successor, or twice.
- `Export` before the check-in, during the notice, from any caller but the
  successor, with a batch over 100, or after the deadline.
- Every write to the old version once it is frozen or moved, and every write
  to the new version before it opens.
- `Thaw` before the deadline. The deadline is a fixed number of blocks after
  the freeze plus one block per 100 records, so filling the realm with small
  records during the notice can't make the copy too long to finish.

## How it compares

| | Copy with a script | Proxy (as in `r/gov/dao`) | VM migration ([#6253](https://github.com/gnolang/gno/pull/6253)) | Molt |
|---|---|---|---|---|
| Runs on today's chain | yes | yes | no: consensus change, draft | yes |
| Who decides the new code | the deployer | whoever controls the proxy, at once | one upgrade authority | the old version names one successor, on chain, with a notice period |
| The new version can change its data model | yes | no: storage types stay | n/a | yes |
| Checked that nothing was lost | no | no copy is made | no copy is made | count, digest and coins, before the new version opens |
| If the move fails halfway | two half-filled realms | n/a | n/a | nothing changes; after a deadline anyone can reopen the old version |

### Other work on the same problem

- [RealmRelay](https://github.com/Shruti-Gupta-8/realmrelay), another Gnome
  Tavern entry, retires a v1 tip jar and lets each user move their own
  balance to v2 with `MigrateFrom`; v2 checks that the user's coins arrived.
  It moves balances one user at a time, with no notice period and no
  deadline. Molt moves every record and the whole escrow, in batches anyone
  can run, and opens the new version only when the count, the digest and the
  coins all match. If the move stalls, anyone can reopen the old version.
- [`moul/gno-contracts` x/upgrade](https://github.com/moul/gno-contracts/pull/240)
  collects six upgrade patterns. The two that carry data forward are `lazy`
  (each record is converted on first touch) and `lock` (the successor folds
  in the predecessor's frozen total); neither describes a check of what was
  carried. The meta issue
  [moul/gno-contracts#241](https://github.com/moul/gno-contracts/issues/241)
  lists "Migration that finishes" as open: a paged `MigrateN(n)` that drains
  the predecessor in batches, with the gas ceiling of a batch measured. Molt's
  `Export(max)`, `Seal` and `Finish` do that and check the result at the end;
  gas per batch is under [Gas and storage](#gas-and-storage). The same item
  asks whether a migrated record can be reclaimed. Molt does not do that yet
  (see [Limits](#limits)).
- [gno-upgradable](https://github.com/notJoon/gno-upgradable) is a proxy:
  state, coins and tokens stay in one realm, and an approved implementation
  realm is swapped in after an on-chain delay. Nothing is copied, so schema
  changes have to be additive. Molt is for when the next version is a new
  realm with its own data model.

## Screenshots

The broken successor. `jarbug/v1` cut a note to 16 bytes while it copied it.
Its `Finish` failed with a digest mismatch, v0 was thawed, and the page shows
each note as v0 held it next to how jarbug stored it.

![jarbug/v1 on gnoweb: stopped, with the cut note next to the original](docs/screens/realm-jarbug.png)

The working successor after the move. v1 shows what came over and the digest
it matched, and warns that it is itself moving to v2.

![jar/v1 on gnoweb: the receipt and the notice for v2](docs/screens/realm-v1.png)

The old version after the move: read-only, pointing to v1.

![jar/v0 on gnoweb: moved, read-only](docs/screens/realm-v0.png)

The status page reads `Move()` from each realm and shows where each move
stands.

![Status page: the four realms and their state](docs/screens/live.png)

During a notice period users can read what the successor changes. The status
page reads both versions' source from the chain with `vm/qfile` and shows a
line diff.

![Status page: line diff between jar/v0 and jar/v1](docs/screens/diff.png)

These screenshots come from a local node running the same code as Onyx, after
[`scripts/rehearse.sh`](scripts/rehearse.sh) ran the demo.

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

## Proof

- **The whole demo on a local node**: 30 transactions, including the 14 calls
  that were meant to fail, each with its block, hash and gas, in
  [`docs/evidence/dev.md`](docs/evidence/dev.md). Among them:
  `jarbug/v1.Finish` refused with `molt: digest mismatch`, a re-announce of
  the burned jarbug refused, v1 trying to move out before it opened refused,
  and the real move from v0 to v1: 3 jars and 8.5 GNOT, with matching digests.
- **The same demo on Onyx**: 30 transactions in blocks 1866904 to 1867136,
  in [`docs/evidence/onyx-1.md`](docs/evidence/onyx-1.md). `jarbug/v1.Finish`
  was refused with `molt: digest mismatch` at block 1866946, and `jar/v1`
  took over v0 at block 1867130.
- **On gno.land mainnet**: `jarbug/v1.Finish` was refused with
  `molt: digest mismatch` at block 2342446, and `jar/v3` took over v0 at
  block 2345531. Every call is in
  [`docs/evidence/gnoland-1.md`](docs/evidence/gnoland-1.md).
- **Tests**: 24 unit tests in `p/molt/v0` (codec, digest, every state change
  and refusal, randomized moves, the growing deadline, escaping) and 7
  filetests (the full move, the refusals, every page state, the broken
  successor, the thaw, a stopped successor with escaped notes, and
  v0 → v1 → v2). CI runs them with lint and format checks on every push.
- **On Onyx**, the latest upload of each package:

| Package | Height | Transaction |
|---|---|---|
| [`p/.../molt/v0`](https://onyx.testnets.gno.land/p/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/molt/v0) | 1799961 | `JrYpUm40ZsPAhISD2oo8endslhNcGwlg9OLURpDhiLk=` |
| [`r/.../jar/v0`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0) | 1844059 | `Vz5VXCrqLHAIkHpnMM+zzz5kx0YQx0y7fqqPZhjzrIw=` |
| [`r/.../jarbug/v1`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1) | 1799970 | `VmaCCsxMYDUGvmxHWddNIk+vnV6xI7y2V7aZ7ZXdngs=` |
| [`r/.../jar/v1`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1) | 1844061 | `aPMosy3XxIbmP/HpHKGvpUV3RFEtgYeKDYcpTMjsYGE=` |
| [`r/.../jar/v2`](https://onyx.testnets.gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2) | 1844181 | `rPvD+x6Y3/A/UuF5v7+1c6fucIYiBw0d2ENg+GB0lxw=` |

- **On gno.land mainnet**:

| Package | Height | Transaction |
|---|---|---|
| [`p/.../molt/v0`](https://gno.land/p/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/molt/v0) | 2337780 | `glPoTmp0Tnj4S69WUiA2FWU+0GVtXEMKRIi+o2PMAc4=` |
| [`r/.../jar/v0`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0) | 2338705 | `QlYaMcQSPhJ8TuRKVgx4GKRTVwbpWQKyiTismjFFnNQ=` |
| [`r/.../jar/v1`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1) | 2339626 | `m6zAFUO3ry0FHV6gwzvgdMGHLUojUf/1DOrnX6N+yNE=` |
| [`r/.../jarbug/v1`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1) | 2340551 | `501QOX2s3WruHc31MmOkReGi0bUFL03DZK8gGQ4xcUM=` |
| [`r/.../jar/v2`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2) | 2341476 | `HvFDsELyIojliHS85aaAiFLUSkadE0gLg2PxgNPdZxc=` |
| [`r/.../jar/v3`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3) | 2343050 | `XrFYVmnjXGfYfnF45xsaAKT6DXAnxAR/j1wTlx1yN1g=` |
| [`r/.../jar/v4`](https://gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4) | 2343985 | `6YQli/FcCHAVcKP6fUML2vgjy+M+1IMUwFWFbOfVZvI=` |

The namespace is `g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q`.

### The mainnet run

The first move on mainnet, from `jar/v0` to `jar/v1`, did not finish.
`demo-carol` pulled all three jars at block 2342612, which froze v0, but her
key no longer had enough GNOT for the fee on `Finish` (each pull pays about
0.8 GNOT in storage). By the time we retried from another key, v0's deadline
had passed and `Finish` was refused with `molt: migration deadline has passed`.

That is the failure Molt is built for. v0 stayed frozen with every jar and
coin in it, nothing reached `jar/v1`, and after the deadline carol called
`Thaw` (block 2343045). v0 reopened, `jar/v1` was burned and can never be
announced again, and `jar/v2`, which imports it, can no longer take part.

Gno has no way to reuse a package path, so we deployed the same code as
`jar/v1` and `jar/v2` again under [`r/jar/v3`](r/jar/v3) and
[`r/jar/v4`](r/jar/v4), and ran the move again. It finished at block 2345531.
The demo script now stops at the first unexpected result instead of carrying
on.

## What is staged

The jar realms are a demo app written for this project. The jars belong to
three test keys we control (`demo-alice`, `demo-bob`, `demo-carol`), and the
admin is our deploy key. No one else's coins are involved. `jarbug/v1` is
broken on purpose: its `Put` cuts notes to 16 bytes. The calls that must fail
are sent without simulation, so they land in blocks and fail there.

[`scripts/demo.sh`](scripts/demo.sh) runs the demo in steps:

1. Three keys open jars in v0.
2. The admin announces `jarbug/v1`. It checks in, waits out the notice and
   copies v0. Its `Finish` fails with `molt: digest mismatch`. v0 stays
   frozen, and a withdrawal is refused.
3. After the deadline, anyone thaws v0. Announcing `jarbug/v1` again is
   refused: it is burned.
4. The admin announces `jar/v1`, and it checks in. Six calls that must fail
   are sent anyway.
5. After the notice, `jar/v1` pulls and finishes. v0 refuses every write and
   its page points to v1. Bob withdraws and sets a goal in v1.
6. v1 announces v2, and v2 checks in. The rest is left for visitors.

## Try it: finish the v1 → v2 move yourself

Once the demo has run on a network, v1 has announced v2 and v2 has checked
in (on mainnet these are `jar/v3` and `jar/v4`), and nobody on our side runs the move. You need a few GNOT on that network.

The shortest way is the [status page](https://molt-five.vercel.app/#try):
connect the [Adena](https://adena.app/) wallet and press the buttons. Each
one sends a single realm call, and is only enabled when the chain would
accept it. The steps below do the same with `gnokey`, for Onyx; the status
page shows the commands for the network it reads.

1. Optional: open a jar in v1 first, so your own jar moves with the others.
   ```
   gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 \
     -func Deposit -args "moving to v2" -send 1000000ugnot \
     -gas-fee 100000ugnot -gas-wanted 20000000 -broadcast \
     -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 YOURKEY
   ```
2. Copy the jars: call `Pull` on `jar/v2` (its page has the form).
3. Call `Finish` on `jar/v2`. It checks the copy against v1 and opens v2.
4. Open v1: it says it moved, with a digest. v2 shows the same digest and
   your jar, with the new "last change" column.

If you call `Pull` and stop there, v1 stays frozen and anyone can carry on
with `Pull` and `Finish`. If nobody finishes within 2,400 blocks (about 2.4
hours), anyone can thaw v1 and v2 is burned for good.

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

func Ready(cur realm) { jarv0.CheckIn(cross(cur)) }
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

Every method of the package that acts for a realm takes a token parameter,
`(_ int, rlm realm)`, and checks `rlm.IsCurrent()` and the realm's path, the
same convention as `ExecRlm` in `p/demo/tests`.

`Banner(noun)` on both types returns Markdown for your `Render`, and `JSON()`
returns the state for clients. The jar realms expose both through one function:

```go
func Move() string { return `{"in":` + snk.JSON() + `,"out":` + src.JSON() + `}` }
```

Any realm that does the same can be read in the status page's Inspect box,
or linked directly:
`https://molt-five.vercel.app/?net=onyx&realm=gno.land/r/you/app/v1`.
From the command line:

```
gnokey query vm/qeval -data 'gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1.Move()' \
  -remote https://rpc.onyx.testnets.gno.land:443
```

## Layout

```
p/molt/v0      the package: Source, Sink, digest, codec, Banner, JSON, tests
r/jar/v0       demo app, first version
r/jar/v1       second version: adds goals, takes over v0
r/jar/v2       third version: shows each jar's last change, takes over v1
r/jar/v3, v4   v1 and v2 again under new paths, for mainnet (see above)
r/jarbug/v1    a successor that cuts notes, so Molt refuses it
web/           status page, one static HTML file, no build step
scripts/       setup, checks, local node, deploy, demo, gas bench, data
docs/          design, data, evidence, screenshots
brand/         logo
```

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
scripts/dev.sh        # local node with the demo keys funded, gnoweb on :8888
scripts/rehearse.sh   # the whole demo on that node, about five minutes
```

The status page is one file. Serve `web/` with any static server, for example
`python -m http.server -d web`. It reads mainnet by default; `?net=onyx`
reads Onyx.

### Deploy your own

1. Create a key with `scripts/newkey.sh` and fund it. The deploy key must own
   the namespace in the package paths, so replace
   `g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q` everywhere with your address.
2. Deploy, in import order. Each transaction goes to
   `docs/evidence/<chain-id>.md`:
   ```
   scripts/deploy.sh                  # Onyx
   CHAIN=mainnet scripts/deploy.sh    # mainnet: paths are permanent
   ```
3. Run the demo with the waits between steps:
   ```
   CHAIN=onyx scripts/rehearse.sh
   ```
   On mainnet every amount is divided by 10 and fees follow its gas price.

## Gas and storage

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

## Gno notes

- New packages on Onyx and mainnet are parked until the package checker
  (GPAS) enables them. Resubmitting byte-identical code to a parked path is
  silently ignored ([gnolang/gno#6527](https://github.com/gnolang/gno/issues/6527)),
  so `deploy.sh` only retries when the account sequence shows the first try
  did not land.
- A realm marked `private = true` can be redeployed in place by its creator.
  None of the Molt realms are private, which is what gives a check-in its
  meaning.
- The realm pages print the deposit command for the chain they run on, using
  `runtime.ChainID()`.

## Limits

- **A successor written to lie.** It can skip the checks in its own `Get`
  and take the coins at `Seal`. This is the implementation-substitution
  class in gno's security notes. Molt's answer is timing: the successor's
  code is on chain before the notice period starts and can't change after,
  and users can withdraw until the freeze.
- **A private successor.** It can be redeployed in place, so its check-in
  proves less. Don't announce one unless you trust its creator.
- **Later edits to stored records.** The Sink checks each record as it is
  stored, and `Finish` checks that the record count still matches. A `Put`
  that rewrites an earlier record's value without dropping it is not caught.
- **The base deadline still needs room** for people to show up and run
  `Pull`. Withdrawals are blocked while a move is frozen, for at most the
  deadline.
- **Coins sent straight to the realm** outside `Deposit` aren't in its
  escrow and stay behind. Only native `ugnot` moves with `Seal`; token
  balances move as records.
- **A realm has to include a `Source` before it is deployed.** Realms
  already on chain without one can't use Molt to move out.
- **The old version keeps its copy.** After the move it is read-only but
  still stores every record, so the storage deposit for that data stays
  locked. Freeing it would need the old realm to delete its records after
  `Seal`; the jar realms don't.
- **No external audit.**

[`docs/DESIGN.md`](docs/DESIGN.md) has the state machine, the digest, the
codec and the full threat model.

## Credits

- [gno](https://github.com/gnolang/gno): `p/nt/avl`, `p/nt/uassert`,
  `p/nt/urequire` and `p/nt/testutils`, imported as published on chain.

## License

MIT. See [LICENSE](LICENSE).
