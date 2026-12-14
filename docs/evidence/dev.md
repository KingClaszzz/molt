# Local rehearsal (gnodev)

A dry run of `scripts/demo.sh` on a local node before Onyx, with the same
code and the same steps (`scripts/rehearse.sh`). Heights are local.

## save (2026-12-13T14:01Z)

### jar/v0.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "rent for march" -send 5000000ugnot
GAS USED:   6462072
HEIGHT:     143
STORAGE FEE:    196700ugnot
TX HASH:    lsoCmjUll6Nkn1DCZ/nuctJ219U0VkcJbroPHMA/guQ=
```

### jar/v0.Deposit as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "bike: new chain" -send 2500000ugnot
GAS USED:   6403309
HEIGHT:     145
STORAGE FEE:    295500ugnot
TX HASH:    CPEU5DZj54pSfeiEsqfEMY8zvokQMxeblY2e9EQuXDI=
```

### jar/v0.Deposit as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Deposit -args "saving for a new laptop" -send 1000000ugnot
GAS USED:   6942308
HEIGHT:     147
STORAGE FEE:    296300ugnot
TX HASH:    EdbxWHrZZNc/Dpu332N6HRNzNJ/iA63iL8df8oXaLMQ=
```

## announce-bug (2026-12-13T14:01Z)

### jar/v0.Announce as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "not the admin"
GAS USED:   1360775
HEIGHT:     149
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
GAS USED:   4915707
HEIGHT:     151
STORAGE FEE:    14800ugnot
TX HASH:    nrXF3k29QVwiTS26CUxWweGlIWaGvTlwMigChbTNx3E=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4419120
HEIGHT:     153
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
GAS USED:   4601011
HEIGHT:     155
TX HASH:    8KCwnohd0rGu3gm23W1R6TDxcdUHKMZQyTPUR1DVIRs=
```

### jarbug/v1.Pull as demo-carol: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   4422815
HEIGHT:     157
TX HASH:    UTQh/Bn4EMVZEW3JOeXRUQhQk1wNTF1rbF7Qr4qK+Uo=
--= Error =--
Data: molt: notice period has not ended
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: notice period has not ended", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: notice period has not ended
panic: molt: notice period has not ended
```

## bug (2026-12-13T14:01Z)

### jarbug/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1 -func Pull -args "50"
GAS USED:   12533010
HEIGHT:     190
STORAGE FEE:    795200ugnot
TX HASH:    YbhwX8Y42gaWRfOdDiUPBf6jdUYTWmYoU+3TCKZ4Kbw=
```

### jar/v0.Withdraw as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3334125
HEIGHT:     192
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
GAS USED:   8532720
HEIGHT:     194
TX HASH:    SM3O9AoemO9Agwgnb29AErvYXSCJaVmpT8FgRXeKsbU=
--= Error =--
Data: molt: digest mismatch: sealed 073adf30abfc61df68771e4603b65694af122509fc18d97910e70e2356584893, stored 7223fd8d1103d7655d5fedb1c016099f90a1dd8e83da367a56b8cf269d8321f5
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: digest mismatch: sealed 073adf30abfc61df68771e4603b65694af122509fc18d97910e70e2356584893, stored 7223fd8d1103d7655d5fedb1c016099f90a1dd8e83da367a56b8cf269d8321f5", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: digest mismatch: sealed 073adf30abfc61df68771e4603b65694af122509fc18d97910e70e2356584893, stored 7223fd8d1103d7655d5fedb1c016099f90a1dd8e83da367a56b8cf269d8321f5
panic: molt: digest mismatch: sealed 073adf30abfc61df68771e4603b65694af122509fc18d97910e70e2356584893, stored 7223fd8d1103d7655d5fedb1c016099f90a1dd8e83da367a56b8cf269d8321f5
```

## thaw (2026-12-13T14:04Z)

### jar/v0.Thaw as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Thaw
GAS USED:   4220293
HEIGHT:     317
STORAGE FEE:    29900ugnot
TX HASH:    LTnU6aRupku5Ak6ZegscvtVbnKe2nowB6l1FmSw6qek=
```

### jar/v0.Announce as molt-dev: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jarbug/v1" -args "fixed, promise"
GAS USED:   4300793
HEIGHT:     319
TX HASH:    jUtOY/3k8hAA2FogXTxKQNbdrzz15cJdzKsHNTkoa9w=
--= Error =--
Data: molt: successor was thawed and cannot be announced again
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: successor was thawed and cannot be announced again", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: successor was thawed and cannot be announced again
panic: molt: successor was thawed and cannot be announced again
```

## announce (2026-12-13T14:04Z)

### jar/v0.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1" -args "adds savings goals"
GAS USED:   4967698
HEIGHT:     321
STORAGE FEE:    8400ugnot
TX HASH:    fi5728MrTPycfCobQudi5Sv5p44MWzp72fF8JYXCUcs=
```

### jar/v1.Ready as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Ready
GAS USED:   4835859
HEIGHT:     323
TX HASH:    DA0fCsuqqJ61LWGrX0rIgcAWpgN3ebeYlW0hhCFeCS0=
```

## attacks (2026-12-13T14:04Z)

### jar/v0.Export as demo-bob: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Export -args "10"
GAS USED:   3511439
HEIGHT:     325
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
GAS USED:   3511772
HEIGHT:     327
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
GAS USED:   4655252
HEIGHT:     329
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
GAS USED:   4171521
HEIGHT:     331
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
GAS USED:   4395821
HEIGHT:     333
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
GAS USED:   3891312
HEIGHT:     335
TX HASH:    cKSe4Si8Oqnz5nv7c1zM+ZMkZUs0xOFRHzaWnN7o8NI=
--= Error =--
Data: molt: not open until the migration finishes
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: not open until the migration finishes", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: not open until the migration finishes
panic: molt: not open until the migration finishes
```

## pull (2026-12-13T14:04Z)

### jar/v1.Pull as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Pull -args "50"
GAS USED:   13169547
HEIGHT:     368
STORAGE FEE:    803800ugnot
TX HASH:    3PC9oAZPP7TFG4DtwAZY4RpoY2mANfR/2iLK/MGOdM4=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3336443
HEIGHT:     370
TX HASH:    krL/zUvhRr+JIWqY77tMHjEktjxh1mcm6mYIEPwY4fA=
--= Error =--
Data: molt: frozen while moving to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: frozen while moving to the successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: frozen while moving to the successor
panic: molt: frozen while moving to the successor
```

## finish (2026-12-13T14:04Z)

### jar/v1.Finish as demo-carol: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Finish
GAS USED:   9058936
HEIGHT:     372
TX HASH:    IBuVdlh6JASnpeGCGD+HwU7U3sFbnJ2hWuu+Ku5jCK8=
```

### jar/v0.Withdraw as demo-alice: refused (expected fail)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v0 -func Withdraw -args "100000"
GAS USED:   3336329
HEIGHT:     374
TX HASH:    1fF6qPl9nBiFi+KYBoqwrgamHDrszKO1p6vUQEm9/XQ=
--= Error =--
Data: molt: moved to the successor
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - deliver transaction failed: log:msg:0,success:false,log:--= Error =--
Data: errors.FmtError{format:"molt: moved to the successor", args:[]interface {}(nil)}
    0  /__w/gno/gno/tm2/pkg/errors/errors.go:103 - VM panic: molt: moved to the successor
panic: molt: moved to the successor
```

## use (2026-12-13T14:04Z)

### jar/v1.Withdraw as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Withdraw -args "1000000"
GAS USED:   7284269
HEIGHT:     376
STORAGE FEE:    3000ugnot
TX HASH:    fPh0Ati4A2Pr83HS+3YBCnMW8dm1sJOt0013vcT0piQ=
```

### jar/v1.SetGoal as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func SetGoal -args "3000000"
GAS USED:   6315704
HEIGHT:     378
TX HASH:    xYT82MJtbwG57+HASJIG1PyjS8dULxUIzCpUZr6X8KQ=
```

### jar/v1.Deposit as demo-alice: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Deposit -args "rent for april" -send 1000000ugnot
GAS USED:   7470300
HEIGHT:     380
STORAGE FEE:    3000ugnot
TX HASH:    QvqKFq4z041EnhFHIJBVXaXghbG/cgFj27z8Pg4BGqM=
```

## next (2026-12-13T14:04Z)

### jar/v1.Announce as molt-dev: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v1 -func Announce -args "gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2" -args "shows when each jar last changed"
GAS USED:   5248787
HEIGHT:     382
STORAGE FEE:    14800ugnot
TX HASH:    s7+3xKAvYKJInC7+VGedRWX3N2bdSDxfwUqIad37MW0=
```

### jar/v2.Ready as demo-bob: ok (expected ok)

```
gnokey maketx call -pkgpath gno.land/r/g1su6hdx9j3tnrv2vt2yhwguugh73sau3udt9e5q/jar/v2 -func Ready
GAS USED:   5160686
HEIGHT:     384
TX HASH:    ACMz1ZMmLhZ6nbCyUm+oSMvXsrE+g2WHwfIJv4xlelE=
```

## status (2026-12-13T14:04Z)

