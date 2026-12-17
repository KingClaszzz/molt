### addpkg gno.land/p/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/molt/v0

```
GAS USED:   60997789
HEIGHT:     2337780
EVENTS:     []
TX HASH:    glPoTmp0Tnj4S69WUiA2FWU+0GVtXEMKRIi+o2PMAc4=
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0

```
GAS USED:   13481065
HEIGHT:     2338705
EVENTS:     []
TX HASH:    QlYaMcQSPhJ8TuRKVgx4GKRTVwbpWQKyiTismjFFnNQ=
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1

```
GAS USED:   56529532
HEIGHT:     2339626
EVENTS:     []
TX HASH:    m6zAFUO3ry0FHV6gwzvgdMGHLUojUf/1DOrnX6N+yNE=
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1

```
GAS USED:   20805246
HEIGHT:     2340551
EVENTS:     []
TX HASH:    501QOX2s3WruHc31MmOkReGi0bUFL03DZK8gGQ4xcUM=
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2

```
GAS USED:   26189305
HEIGHT:     2341476
EVENTS:     []
TX HASH:    HvFDsELyIojliHS85aaAiFLUSkadE0gLg2PxgNPdZxc=
```

## save (2026-12-17T06:37Z)

### jar/v0.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "rent for march" -send 500000ugnot
GAS USED:   6466051
HEIGHT:     2342403
STORAGE FEE:    196700ugnot
TX HASH:    ASoNtQXECT+Y26x1p/4NeCFRAEeFCv0k23si/tcXEgs=
```

### jar/v0.Deposit as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "bike: new chain" -send 250000ugnot
GAS USED:   6407167
HEIGHT:     2342404
STORAGE FEE:    295500ugnot
TX HASH:    Xs6C8hmxP928m8APFDYwMBGA6qZOlQ4w9QNZa9RKmJ4=
```

### jar/v0.Deposit as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "saving for a new laptop" -send 100000ugnot
GAS USED:   6946166
HEIGHT:     2342405
STORAGE FEE:    296300ugnot
TX HASH:    ni3CQe2+OB6d3tgv0ZVn2uEhvcZJbV8oQ1g1SybmU68=
```

## announce-bug (2026-12-17T06:38Z)

### jar/v0.Announce as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "not the admin"
GAS USED:   1364878
HEIGHT:     2342406
TX HASH:    MwWR2Rv0f7P0me6LGISn4TumuiiGkh5jqVw/TxpHNr0=
--= Error =--
Data: jar: admin only
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"jar: admin only", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: jar: admin only
panic: jar: admin only
```

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "notes are limited to 16 bytes"
GAS USED:   4922799
HEIGHT:     2342408
STORAGE FEE:    14800ugnot
TX HASH:    4t4ydqmWD8Fm2KKEtZbhO/BScL7Bv6QPi6VQCtOPg9Y=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4345813
HEIGHT:     2342409
TX HASH:    2+mM4hkVwm6Tr9/MzPotnh3nyAkXPZ8IBR6Hz7XiiZ0=
--= Error =--
Data: molt: successor has not checked in
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor has not checked in", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor has not checked in
panic: molt: successor has not checked in
```

### jarbug/v1.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Ready
GAS USED:   4617210
HEIGHT:     2342411
TX HASH:    lESz8ormIF67VAdWjp1XqsIcGV9e0T/6cQyM4mWG5BY=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4349508
HEIGHT:     2342412
TX HASH:    IG0QGs9HcUm+4p/r74QHT55ghJEgGqnhxV9vFdv3o7c=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

## bug (2026-12-17T06:40Z)

### jarbug/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   12715609
HEIGHT:     2342444
STORAGE FEE:    795200ugnot
TX HASH:    wAjRP+A86u9PYMTGyozr+6jbWkolAirX9sLHbc6r8Mo=
```

### jar/v0.Withdraw as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "10000"
GAS USED:   3338156
HEIGHT:     2342445
TX HASH:    md4LGEuV8FqRnhocgxHWzp8zOL7FbgUD67IYOG518r8=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

### jarbug/v1.Finish as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Finish
GAS USED:   8537236
HEIGHT:     2342446
TX HASH:    hK5UruHOpvlxzeSy2Z41jZrdBTKaYFLM+CJ19KaEdLc=
--= Error =--
Data: molt: digest mismatch: sealed 5a43af1eeeef79947141de62883942daf3eabe7d864bf83a34f75d3c9de11fe4, stored 84bd5368c086f4ec56e87a34b3fd98ed49e50a401b526fa30cebdf008ce41369
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: digest mismatch: sealed 5a43af1eeeef79947141de62883942daf3eabe7d864bf83a34f75d3c9de11fe4, stored 84bd5368c086f4ec56e87a34b3fd98ed49e50a401b526fa30cebdf008ce41369", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: digest mismatch: sealed 5a43af1eeeef79947141de62883942daf3eabe7d864bf83a34f75d3c9de11fe4, stored 84bd5368c086f4ec56e87a34b3fd98ed49e50a401b526fa30cebdf008ce41369
panic: molt: digest mismatch: sealed 5a43af1eeeef79947141de62883942daf3eabe7d864bf83a34f75d3c9de11fe4, stored 84bd5368c086f4ec56e87a34b3fd98ed49e50a401b526fa30cebdf008ce41369
```

## thaw (2026-12-17T06:48Z)

### jar/v0.Thaw as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Thaw
GAS USED:   4227385
HEIGHT:     2342568
STORAGE FEE:    29900ugnot
TX HASH:    IC9sUbOEUuRieyzfcjL/Nmn8tXMqifQhYzr1m6X77j8=
```

### jar/v0.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "fixed, promise"
GAS USED:   4304834
HEIGHT:     2342569
TX HASH:    9p7FvQnUEqw5YBlmIeBtkfUyXKwFr0m1F+NAmQInlWk=
--= Error =--
Data: molt: successor was thawed and cannot be announced again
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor was thawed and cannot be announced again", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor was thawed and cannot be announced again
panic: molt: successor was thawed and cannot be announced again
```

## announce (2026-12-17T06:48Z)

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1" -args "adds savings goals"
GAS USED:   4974790
HEIGHT:     2342570
STORAGE FEE:    8400ugnot
TX HASH:    hPgKKK5kMBTtbhFKWCu4oksy1xDC5zk1PZ2cTohz5HA=
```

### jar/v1.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Ready
GAS USED:   4855522
HEIGHT:     2342571
TX HASH:    RuqvUR4+uo/m/2VsaLQh71qkp0UVCa9yp/qiyOtL/B4=
```

## attacks (2026-12-17T06:49Z)

### jar/v0.Export as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Export -args "10"
GAS USED:   3515480
HEIGHT:     2342572
TX HASH:    7S6ciOGE8Has+/r+E1ewGNzI9IJ4vG4dith6nDvuNik=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v0.Seal as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Seal
GAS USED:   3515813
HEIGHT:     2342573
TX HASH:    0PLEA+KX+/jOMGDbmsqteqWAE5864NEzXEhDT/22UZI=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v1.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Pull -args "10"
GAS USED:   4585543
HEIGHT:     2342574
TX HASH:    sRMu+dZpTpxoPhX5Md/4RwvtRt+tDEt0uOf6iboE4Js=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

### jar/v1.Deposit as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Deposit -args "too early" -send 100000ugnot
GAS USED:   4175673
HEIGHT:     2342575
TX HASH:    KSwson5YtDhlDYOSmXg/p44AnLZ2WJbfv3LSDckf754=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jarbug/v1.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4322414
HEIGHT:     2342576
TX HASH:    XaA/J7qOPBnrWO+3H+weCglQqXhBHISl85M8T9vy2Do=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v1.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2" -args "too early: v1 is still moving in"
GAS USED:   3895353
HEIGHT:     2342577
TX HASH:    11khefQ0MdXuoB1Yw86253dFjhBxk0NXSh9yi6dDBhU=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

## pull (2026-12-17T06:51Z)

### jar/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Pull -args "50"
GAS USED:   13358538
HEIGHT:     2342612
STORAGE FEE:    803800ugnot
TX HASH:    wr9Dsr1jVvAz90PHgfAuoe9FGnaoxOM0+EhM50jpIRI=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "10000"
GAS USED:   3340536
HEIGHT:     2342616
TX HASH:    Lqw5IBTlIL69XAGgkm8oAjkaezXRF6x8xJCIjffUuDk=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

## finish (2026-12-17T06:52Z)

### jar/v1.Finish as demo-carol: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Finish
GAS USED:   0
HEIGHT:     0
TX HASH:    
--= Error =--
Data: insufficient funds error
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:--= Error =--
Data: std.InsufficientFundsError{abciError:std.abciError{}}
    0  github.com/gnolang/gno/tm2/pkg/std/errors.go:90 - insufficient funds to pay for fees; 74800ugnot < 100000ugnot
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:93
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "10000"
GAS USED:   3340536
HEIGHT:     2342620
TX HASH:    8fQNo7nhgYviWhPuY+VY/1GbVCPA0BVYQQOvRPECiaw=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

## use (2026-12-17T06:52Z)

### jar/v1.Withdraw as demo-bob: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Withdraw -args "100000"
GAS USED:   3561356
HEIGHT:     0
TX HASH:    
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jar/v1.SetGoal as demo-bob: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func SetGoal -args "300000"
GAS USED:   3561286
HEIGHT:     0
TX HASH:    
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jar/v1.Deposit as demo-alice: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Deposit -args "rent for april" -send 100000ugnot
GAS USED:   4175933
HEIGHT:     0
TX HASH:    
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

## next (2026-12-17T06:52Z)

### jar/v1.Announce as molt-dev: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2" -args "shows when each jar last changed"
GAS USED:   3895563
HEIGHT:     0
TX HASH:    
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jar/v2.Ready as demo-bob: refused (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2 -func Ready
GAS USED:   4497481
HEIGHT:     0
TX HASH:    
--= Error =--
Data: molt: not allowed in this state
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not allowed in this state", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not allowed in this state
panic: molt: not allowed in this state
```

## status (2026-12-17T06:52Z)

### jar/v1.Finish as molt-dev: refused (expected ok, demo-carol was out of fees)

```
GAS USED:   4968811
HEIGHT:     0
TX HASH:    
Data: molt: migration deadline has passed
Data: errors.FmtError{format:"molt: migration deadline has passed", args:[]interface {}(nil)}
```

## Note: the jar/v1 move stalled

`jar/v1.Finish` was never sent by demo-carol: her key could not pay the fee
(`insufficient funds to pay for fees; 74800ugnot < 100000ugnot`), so the
calls after it in the "finish", "use" and "next" steps were refused in
simulation and never reached a block. A retry of `jar/v1.Finish` from
molt-dev was refused in simulation with `molt: migration deadline has
passed`. The run below thaws v0, which burns jar/v1, and moves v0 to jar/v3
and then announces jar/v4, the same code under new paths.

## thaw (2026-12-17T07:19Z)

### jar/v0.Thaw as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Thaw
GAS USED:   4011450
HEIGHT:     2343045
TX HASH:    vU2NoLNV3fZFC4qozPxVXy2N1Rke5mZ/rFE31jxF0Qo=
```

### jar/v0.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "fixed, promise"
GAS USED:   4307244
HEIGHT:     2343046
TX HASH:    ysmx3bC+Pc9WAQeFopjuBGDmOb0lBqWjhY905EPNLeY=
--= Error =--
Data: molt: successor was thawed and cannot be announced again
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor was thawed and cannot be announced again", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor was thawed and cannot be announced again
panic: molt: successor was thawed and cannot be announced again
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3

```
GAS USED:   56529532
HEIGHT:     2343050
EVENTS:     []
TX HASH:    XrFYVmnjXGfYfnF45xsaAKT6DXAnxAR/j1wTlx1yN1g=
```

### addpkg gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4

```
GAS USED:   26189305
HEIGHT:     2343985
EVENTS:     []
TX HASH:    6YQli/FcCHAVcKP6fUML2vgjy+M+1IMUwFWFbOfVZvI=
```

## announce (2026-12-17T09:59Z)

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3" -args "adds savings goals"
GAS USED:   4978253
HEIGHT:     2345486
STORAGE FEE:    8400ugnot
TX HASH:    0GqeL6B2/6jBVNYQ2irywS0epL2wQr+RMTf/TittLyk=
```

### jar/v3.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Ready
GAS USED:   4855536
HEIGHT:     2345488
TX HASH:    LQcNmBc8oRLlWHR5tN9ATZUFbeHMKAxokd3iftOzF2U=
```

## attacks (2026-12-17T09:59Z)

### jar/v0.Export as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Export -args "10"
GAS USED:   3515480
HEIGHT:     2345491
TX HASH:    zIapxactYZL593BdNR1KuVLj3eJ7L+SM5mXIV78+mg0=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v0.Seal as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Seal
GAS USED:   3515813
HEIGHT:     2345492
TX HASH:    T9neuw0B3haRlUmILFHFUil6ywI+bcTNmpX647e8seo=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v3.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Pull -args "10"
GAS USED:   4585543
HEIGHT:     2345493
TX HASH:    Oi6gLedLOI1aP/Y0lZsryJo9koaXJsyssci1ehD+EsE=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

### jar/v3.Deposit as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Deposit -args "too early" -send 100000ugnot
GAS USED:   4175673
HEIGHT:     2345494
TX HASH:    XVCWLWTV1FZZloKW3kvISOK75mNkbi1+841jcTWZnVE=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jarbug/v1.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4322414
HEIGHT:     2345495
TX HASH:    bLtNjg+jup6i7JsVFnMxur6X+gCDH+nqG2Dv0m8UGP8=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v3.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4" -args "too early: v1 is still moving in"
GAS USED:   3895322
HEIGHT:     2345496
TX HASH:    tJDbgjHS6SPjcxYBgXFr9qeWpBp5tnIuigJIemfnTOE=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

## pull (2026-12-17T10:02Z)

### jar/v3.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Pull -args "50"
GAS USED:   13358583
HEIGHT:     2345529
STORAGE FEE:    803800ugnot
TX HASH:    +uuZ7j2agYhwLfBHRgY2qh5GTpwTauV9vixag16H2fE=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "10000"
GAS USED:   3340536
HEIGHT:     2345530
TX HASH:    GPfoxED5TlGRgkvkAIU7mEsQlCDyDguD2o/2NHcJCKU=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

## finish (2026-12-17T10:02Z)

### jar/v3.Finish as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Finish
GAS USED:   9063661
HEIGHT:     2345531
TX HASH:    98pBNihQtEFwlWj3J0iEQknyKoCn1ktN6s+6HgPk99A=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "10000"
GAS USED:   3340422
HEIGHT:     2345532
TX HASH:    0ToTfq84298z+cdaPZ3cCTJ9HL1kyUWNC5L1856Pb34=
--= Error =--
Data: molt: moved to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: moved to the successor", args:[]interface {}(nil)}
    0  github.com/gnolang/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: moved to the successor
panic: molt: moved to the successor
```

## use (2026-12-17T10:02Z)

### jar/v3.Withdraw as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Withdraw -args "100000"
GAS USED:   7288144
HEIGHT:     2345533
STORAGE FEE:    3000ugnot
TX HASH:    77QOElna53XMU5FnUOBMsmLOaRgojWRW9u0zCs+sb6Q=
```

### jar/v3.SetGoal as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func SetGoal -args "300000"
GAS USED:   6322693
HEIGHT:     2345534
TX HASH:    1uAmzJ+yGDnU3tdIPpR5G062xGM2EMkemqC1LUEFak4=
```

### jar/v3.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Deposit -args "rent for april" -send 100000ugnot
GAS USED:   7474237
HEIGHT:     2345537
STORAGE FEE:    3000ugnot
TX HASH:    ru2eF/Jf4jeT4vzIrVMrfqufwU/v5p6n8XF18oaDcuQ=
```

## next (2026-12-17T10:02Z)

### jar/v3.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v3 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4" -args "shows when each jar last changed"
GAS USED:   5255848
HEIGHT:     2345539
STORAGE FEE:    14800ugnot
TX HASH:    zxO7IhFuhnWhNZEPSGyy5C2gW7UlMu9etwb4s9ng5c4=
```

### jar/v4.Ready as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v4 -func Ready
GAS USED:   5180363
HEIGHT:     2345540
TX HASH:    Euu1PrwJuV4yl2hIav12i4XO30r93whTrv/2FNzRXIo=
```

## status (2026-12-17T10:02Z)

