# Local rehearsal (gnodev)

A dry run of `scripts/demo.sh` on a local node before Onyx, with the same
code and the same steps (`scripts/rehearse.sh`). Heights are local.

## save (2026-12-14T01:58Z)

### jar/v0.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "rent for march" -send 5000000ugnot
GAS USED:   6468479
HEIGHT:     4
STORAGE FEE:    196700ugnot
TX HASH:    lsoCmjUll6Nkn1DCZ/nuctJ219U0VkcJbroPHMA/guQ=
```

### jar/v0.Deposit as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "bike: new chain" -send 2500000ugnot
GAS USED:   6409716
HEIGHT:     6
STORAGE FEE:    295500ugnot
TX HASH:    CPEU5DZj54pSfeiEsqfEMY8zvokQMxeblY2e9EQuXDI=
```

### jar/v0.Deposit as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "saving for a new laptop" -send 1000000ugnot
GAS USED:   6948715
HEIGHT:     8
STORAGE FEE:    296300ugnot
TX HASH:    EdbxWHrZZNc/Dpu332N6HRNzNJ/iA63iL8df8oXaLMQ=
```

## announce-bug (2026-12-14T01:58Z)

### jar/v0.Announce as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "not the admin"
GAS USED:   1364238
HEIGHT:     10
TX HASH:    oDmu4BLP0/0gRsqZSnIqHJC5M2yhBxCAOBYJ3KC+dac=
--= Error =--
Data: jar: admin only
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"jar: admin only", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: jar: admin only
panic: jar: admin only
```

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "notes are limited to 16 bytes"
GAS USED:   4921091
HEIGHT:     12
STORAGE FEE:    14800ugnot
TX HASH:    nhNXRKzQkXaQ+j9m+TAiwCnq3R0F9ALSOOj0nWaIh/0=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4422627
HEIGHT:     14
TX HASH:    UslYgc89Ui71amlxZuZINohA5QTP4isJhKU711p84TM=
--= Error =--
Data: molt: successor has not checked in
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor has not checked in", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor has not checked in
panic: molt: successor has not checked in
```

### jarbug/v1.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Ready
GAS USED:   4589847
HEIGHT:     16
TX HASH:    8KCwnohd0rGu3gm23W1R6TDxcdUHKMZQyTPUR1DVIRs=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4426322
HEIGHT:     18
TX HASH:    UTQh/Bn4EMVZEW3JOeXRUQhQk1wNTF1rbF7Qr4qK+Uo=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

## bug (2026-12-14T01:59Z)

### jarbug/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   12339471
HEIGHT:     52
STORAGE FEE:    795200ugnot
TX HASH:    YbhwX8Y42gaWRfOdDiUPBf6jdUYTWmYoU+3TCKZ4Kbw=
```

### jar/v0.Withdraw as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3337605
HEIGHT:     54
TX HASH:    D39cxDfjaSOnszAx/5GZIu+uvIPVHaq/SwahY80FSds=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

### jarbug/v1.Finish as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Finish
GAS USED:   8539185
HEIGHT:     56
TX HASH:    SM3O9AoemO9Agwgnb29AErvYXSCJaVmpT8FgRXeKsbU=
--= Error =--
Data: molt: digest mismatch: sealed 0f16884c88fac977ce80e21bcee9dde8069f86da69947bb8d6ae31b739fb202b, stored 9cdc7989acd4eb56af9fc08ced8174d62cc2d26766738e401b1fd5035328cb42
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: digest mismatch: sealed 0f16884c88fac977ce80e21bcee9dde8069f86da69947bb8d6ae31b739fb202b, stored 9cdc7989acd4eb56af9fc08ced8174d62cc2d26766738e401b1fd5035328cb42", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: digest mismatch: sealed 0f16884c88fac977ce80e21bcee9dde8069f86da69947bb8d6ae31b739fb202b, stored 9cdc7989acd4eb56af9fc08ced8174d62cc2d26766738e401b1fd5035328cb42
panic: molt: digest mismatch: sealed 0f16884c88fac977ce80e21bcee9dde8069f86da69947bb8d6ae31b739fb202b, stored 9cdc7989acd4eb56af9fc08ced8174d62cc2d26766738e401b1fd5035328cb42
```

## thaw (2026-12-14T02:01Z)

### jar/v0.Thaw as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Thaw
GAS USED:   4226731
HEIGHT:     179
STORAGE FEE:    29900ugnot
TX HASH:    LTnU6aRupku5Ak6ZegscvtVbnKe2nowB6l1FmSw6qek=
```

### jar/v0.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "fixed, promise"
GAS USED:   4304273
HEIGHT:     181
TX HASH:    TWOLUx8JP855BB6IBd9iMmwqnYVEjnDTAN/vWKtWeTI=
--= Error =--
Data: molt: successor was thawed and cannot be announced again
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor was thawed and cannot be announced again", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor was thawed and cannot be announced again
panic: molt: successor was thawed and cannot be announced again
```

## announce (2026-12-14T02:01Z)

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1" -args "adds savings goals"
GAS USED:   4974136
HEIGHT:     183
STORAGE FEE:    8400ugnot
TX HASH:    TdnvcP+vJ3Ifr+DEMMmXFPP8A020D7YkVo7oONd8PGE=
```

### jar/v1.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Ready
GAS USED:   4845804
HEIGHT:     185
TX HASH:    DA0fCsuqqJ61LWGrX0rIgcAWpgN3ebeYlW0hhCFeCS0=
```

## attacks (2026-12-14T02:01Z)

### jar/v0.Export as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Export -args "10"
GAS USED:   3514919
HEIGHT:     187
TX HASH:    8aMLqit/02M4A0yKc6HPqOCDpyHYikvX82s/dpq5e9s=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v0.Seal as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Seal
GAS USED:   3515252
HEIGHT:     189
TX HASH:    lbrOexLQS4EKUbm4FbjgJvjxzDO/4IYChrWtrCT7j/U=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v1.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Pull -args "10"
GAS USED:   4662239
HEIGHT:     191
TX HASH:    SaE5t0zbKTVT3AauvlZfvJOATN3DlKFhMGI1voCVSAM=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

### jar/v1.Deposit as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Deposit -args "too early" -send 1000000ugnot
GAS USED:   4175001
HEIGHT:     193
TX HASH:    yKewVxP91b/0Qp1uQQ0G//79+OnyqzjUZYFAOabL210=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

### jarbug/v1.Pull as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4399328
HEIGHT:     195
TX HASH:    FrQwdrKkj1gsbUVDLNRUwoJXxQGPNKlYnRdtm8kzW84=
--= Error =--
Data: molt: caller is not the announced successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: caller is not the announced successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: caller is not the announced successor
panic: molt: caller is not the announced successor
```

### jar/v1.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2" -args "too early: v1 is still moving in"
GAS USED:   3894792
HEIGHT:     197
TX HASH:    EKVyqkW6zvHAM59hJL/a+EgO9+ZODtY3EbDoOWwOkZE=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

## pull (2026-12-14T02:02Z)

### jar/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Pull -args "50"
GAS USED:   12982446
HEIGHT:     230
STORAGE FEE:    803800ugnot
TX HASH:    3PC9oAZPP7TFG4DtwAZY4RpoY2mANfR/2iLK/MGOdM4=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3339923
HEIGHT:     232
TX HASH:    krL/zUvhRr+JIWqY77tMHjEktjxh1mcm6mYIEPwY4fA=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

## finish (2026-12-14T02:02Z)

### jar/v1.Finish as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Finish
GAS USED:   9068881
HEIGHT:     234
TX HASH:    IBuVdlh6JASnpeGCGD+HwU7U3sFbnJ2hWuu+Ku5jCK8=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3339809
HEIGHT:     236
TX HASH:    1fF6qPl9nBiFi+KYBoqwrgamHDrszKO1p6vUQEm9/XQ=
--= Error =--
Data: molt: moved to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: moved to the successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: moved to the successor
panic: molt: moved to the successor
```

## use (2026-12-14T02:02Z)

### jar/v1.Withdraw as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Withdraw -args "1000000"
GAS USED:   7290707
HEIGHT:     238
STORAGE FEE:    3000ugnot
TX HASH:    fPh0Ati4A2Pr83HS+3YBCnMW8dm1sJOt0013vcT0piQ=
```

### jar/v1.SetGoal as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func SetGoal -args "3000000"
GAS USED:   6322142
HEIGHT:     240
TX HASH:    xYT82MJtbwG57+HASJIG1PyjS8dULxUIzCpUZr6X8KQ=
```

### jar/v1.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Deposit -args "rent for april" -send 1000000ugnot
GAS USED:   7476738
HEIGHT:     242
STORAGE FEE:    3000ugnot
TX HASH:    QvqKFq4z041EnhFHIJBVXaXghbG/cgFj27z8Pg4BGqM=
```

## next (2026-12-14T02:02Z)

### jar/v1.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2" -args "shows when each jar last changed"
GAS USED:   5255225
HEIGHT:     244
STORAGE FEE:    14800ugnot
TX HASH:    wusqLhDIYERYzuF+RyZWYb3OE2A0ENEzQF6Qx7SwLrU=
```

### jar/v2.Ready as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2 -func Ready
GAS USED:   5170631
HEIGHT:     246
TX HASH:    ACMz1ZMmLhZ6nbCyUm+oSMvXsrE+g2WHwfIJv4xlelE=
```

## status (2026-12-14T02:02Z)

