# Decode keystrokes from a KVM-over-IP session

A remote-console client is connected to a Raritan Dominion KX II KVM switch. Below are the raw messages the
client sent to the KVM (hex, one write per line, time from the start of each window), captured inside the client
after decryption. Each training window covers one experiment: a few keys were pressed and released through the
client, and the line after it lists the Linux input events (EV_KEY code:value; 1 = press, 0 = release, 2 = the
target's own autorepeat) that the target computer received from the KVM's USB keyboard. Other messages the client
sends on its own may appear in any window.

Not every key appears in the training set.

## Training

### T1
client -> KVM:
```
   100.0 ms  04 00 80 00
   162.8 ms  04 00 00 00
```
target evdev EV_KEY code:value, in order: 41:1 41:0

### T2
client -> KVM:
```
   100.0 ms  04 00 80 01
   165.2 ms  04 00 00 01
```
target evdev EV_KEY code:value, in order: 2:1 2:0

### T3
client -> KVM:
```
   100.0 ms  04 00 80 03
   142.3 ms  94 00 00 00 00 00 0f 76
   165.2 ms  04 00 00 03
```
target evdev EV_KEY code:value, in order: 4:1 4:0

### T4
client -> KVM:
```
   100.0 ms  04 00 80 04
   165.2 ms  04 00 00 04
```
target evdev EV_KEY code:value, in order: 5:1 5:0

### T5
client -> KVM:
```
   100.0 ms  04 00 80 06
   162.3 ms  04 00 00 06
```
target evdev EV_KEY code:value, in order: 7:1 7:0

### T6
client -> KVM:
```
   100.0 ms  04 00 80 07
   161.4 ms  04 00 00 07
```
target evdev EV_KEY code:value, in order: 8:1 8:0

### T7
client -> KVM:
```
   100.0 ms  04 00 80 09
   160.8 ms  04 00 00 09
```
target evdev EV_KEY code:value, in order: 10:1 10:0

### T8
client -> KVM:
```
   100.0 ms  04 00 80 0a
   165.2 ms  04 00 00 0a
```
target evdev EV_KEY code:value, in order: 11:1 11:0

### T9
client -> KVM:
```
   100.0 ms  04 00 80 0c
   165.2 ms  04 00 00 0c
```
target evdev EV_KEY code:value, in order: 13:1 13:0

### T10
client -> KVM:
```
   100.0 ms  04 00 80 0d
   165.2 ms  04 00 00 0d
```
target evdev EV_KEY code:value, in order: 14:1 14:0

### T11
client -> KVM:
```
   100.0 ms  04 00 80 0f
   164.1 ms  04 00 00 0f
```
target evdev EV_KEY code:value, in order: 16:1 16:0

### T12
client -> KVM:
```
   100.0 ms  04 00 80 10
   163.8 ms  04 00 00 10
```
target evdev EV_KEY code:value, in order: 17:1 17:0

### T13
client -> KVM:
```
   100.0 ms  04 00 80 12
   163.3 ms  04 00 00 12
```
target evdev EV_KEY code:value, in order: 19:1 19:0

### T14
client -> KVM:
```
   100.0 ms  04 00 80 13
   164.5 ms  04 00 00 13
```
target evdev EV_KEY code:value, in order: 20:1 20:0

### T15
client -> KVM:
```
   100.0 ms  04 00 80 15
   164.8 ms  04 00 00 15
```
target evdev EV_KEY code:value, in order: 22:1 22:0

### T16
client -> KVM:
```
   100.0 ms  04 00 80 16
   163.3 ms  04 00 00 16
```
target evdev EV_KEY code:value, in order: 23:1 23:0

### T17
client -> KVM:
```
   100.0 ms  04 00 80 18
   165.2 ms  04 00 00 18
```
target evdev EV_KEY code:value, in order: 25:1 25:0

### T18
client -> KVM:
```
   100.0 ms  04 00 80 19
   165.2 ms  04 00 00 19
```
target evdev EV_KEY code:value, in order: 26:1 26:0

### T19
client -> KVM:
```
   100.0 ms  04 00 80 1b
   161.8 ms  04 00 00 1b
```
target evdev EV_KEY code:value, in order: 28:1 28:0

### T20
client -> KVM:
```
   100.0 ms  04 00 80 1c
   165.2 ms  04 00 00 1c
```
target evdev EV_KEY code:value, in order: 58:1 58:0

### T21
client -> KVM:
```
   100.0 ms  04 00 80 1e
   165.2 ms  04 00 00 1e
```
target evdev EV_KEY code:value, in order: 31:1 31:0

### T22
client -> KVM:
```
   100.0 ms  04 00 80 1f
   165.2 ms  04 00 00 1f
```
target evdev EV_KEY code:value, in order: 32:1 32:0

### T23
client -> KVM:
```
   100.0 ms  04 00 80 21
   165.1 ms  04 00 00 21
```
target evdev EV_KEY code:value, in order: 34:1 34:0

### T24
client -> KVM:
```
   100.0 ms  04 00 80 22
   164.5 ms  04 00 00 22
```
target evdev EV_KEY code:value, in order: 35:1 35:0

### T25
client -> KVM:
```
   100.0 ms  04 00 80 24
   165.2 ms  04 00 00 24
```
target evdev EV_KEY code:value, in order: 37:1 37:0

### T26
client -> KVM:
```
   100.0 ms  04 00 80 25
   165.1 ms  04 00 00 25
```
target evdev EV_KEY code:value, in order: 38:1 38:0

### T27
client -> KVM:
```
   100.0 ms  04 00 80 27
   165.2 ms  04 00 00 27
```
target evdev EV_KEY code:value, in order: 40:1 40:0

### T28
client -> KVM:
```
   100.0 ms  04 00 80 28
   165.1 ms  04 00 00 28
```
target evdev EV_KEY code:value, in order: 43:1 43:0

### T29
client -> KVM:
```
   100.0 ms  04 00 80 2b
   160.8 ms  04 00 00 2b
```
target evdev EV_KEY code:value, in order: 44:1 44:0

### T30
client -> KVM:
```
   100.0 ms  04 00 80 2c
   161.7 ms  04 00 00 2c
```
target evdev EV_KEY code:value, in order: 45:1 45:0

### T31
client -> KVM:
```
   100.0 ms  04 00 80 2e
   164.6 ms  04 00 00 2e
```
target evdev EV_KEY code:value, in order: 47:1 47:0

### T32
client -> KVM:
```
   100.0 ms  04 00 80 2f
   160.2 ms  04 00 00 2f
```
target evdev EV_KEY code:value, in order: 48:1 48:0

### T33
client -> KVM:
```
   100.0 ms  04 00 80 31
   165.2 ms  04 00 00 31
```
target evdev EV_KEY code:value, in order: 50:1 50:0

### T34
client -> KVM:
```
   100.0 ms  04 00 80 32
   162.0 ms  04 00 00 32
```
target evdev EV_KEY code:value, in order: 51:1 51:0

### T35
client -> KVM:
```
   100.0 ms  04 00 80 34
   160.2 ms  04 00 00 34
```
target evdev EV_KEY code:value, in order: 53:1 53:0

### T36
client -> KVM:
```
   100.0 ms  04 00 80 35
   165.1 ms  04 00 00 35
```
target evdev EV_KEY code:value, in order: 54:1 54:0

### T37
client -> KVM:
```
   100.0 ms  04 00 80 37
   165.2 ms  04 00 00 37
```
target evdev EV_KEY code:value, in order: 56:1 56:0

### T38
client -> KVM:
```
   100.0 ms  04 00 80 38
   165.1 ms  04 00 00 38
```
target evdev EV_KEY code:value, in order: 57:1 57:0

### T39
client -> KVM:
```
   100.0 ms  04 00 80 3a
   161.6 ms  04 00 00 3a
```
target evdev EV_KEY code:value, in order: 97:1 97:0

### T40
client -> KVM:
```
   100.0 ms  04 00 80 3b
   165.1 ms  04 00 00 3b
```
target evdev EV_KEY code:value, in order: 1:1 1:0

### T41
client -> KVM:
```
   100.0 ms  04 00 80 3d
   165.2 ms  04 00 00 3d
```
target evdev EV_KEY code:value, in order: 60:1 60:0

### T42
client -> KVM:
```
   100.0 ms  04 00 80 3e
   165.2 ms  04 00 00 3e
```
target evdev EV_KEY code:value, in order: 61:1 61:0

### T43
client -> KVM:
```
   100.0 ms  04 00 80 40
   161.4 ms  04 00 00 40
```
target evdev EV_KEY code:value, in order: 63:1 63:0

### T44
client -> KVM:
```
   100.0 ms  04 00 80 41
   165.2 ms  04 00 00 41
```
target evdev EV_KEY code:value, in order: 64:1 64:0

### T45
client -> KVM:
```
   100.0 ms  04 00 80 43
   165.2 ms  04 00 00 43
```
target evdev EV_KEY code:value, in order: 66:1 66:0

### T46
client -> KVM:
```
   100.0 ms  04 00 80 44
   165.2 ms  04 00 00 44
```
target evdev EV_KEY code:value, in order: 67:1 67:0

### T47
client -> KVM:
```
   100.0 ms  04 00 80 46
   164.1 ms  04 00 00 46
```
target evdev EV_KEY code:value, in order: 87:1 87:0

### T48
client -> KVM:
```
   100.0 ms  04 00 80 47
   165.2 ms  04 00 00 47
```
target evdev EV_KEY code:value, in order: 88:1 88:0

### T49
client -> KVM:
```
   100.0 ms  04 00 80 4b
   165.2 ms  04 00 00 4b
```
target evdev EV_KEY code:value, in order: 110:1 110:0

### T50
client -> KVM:
```
   100.0 ms  04 00 80 4c
   165.1 ms  04 00 00 4c
```
target evdev EV_KEY code:value, in order: 102:1 102:0

### T51
client -> KVM:
```
   100.0 ms  04 00 80 4e
   165.1 ms  04 00 00 4e
```
target evdev EV_KEY code:value, in order: 111:1 111:0

### T52
client -> KVM:
```
   100.0 ms  04 00 80 4f
   160.8 ms  04 00 00 4f
```
target evdev EV_KEY code:value, in order: 107:1 107:0

### T53
client -> KVM:
```
   100.0 ms  04 00 80 51
   165.1 ms  04 00 00 51
```
target evdev EV_KEY code:value, in order: 103:1 103:0

### T54
client -> KVM:
```
   100.0 ms  04 00 80 52
   165.1 ms  04 00 00 52
```
target evdev EV_KEY code:value, in order: 105:1 105:0

### T55
client -> KVM:
```
   100.0 ms  04 00 80 54
   165.1 ms  04 00 00 54
```
target evdev EV_KEY code:value, in order: 106:1 106:0

### T56
client -> KVM:
```
   100.0 ms  04 00 80 55
   165.1 ms  04 00 00 55
```
target evdev EV_KEY code:value, in order: 69:1 69:0

### T57
client -> KVM:
```
   100.0 ms  04 00 80 57
   165.2 ms  04 00 00 57
```
target evdev EV_KEY code:value, in order: 72:1 72:0

### T58
client -> KVM:
```
   100.0 ms  04 00 80 58
   165.2 ms  04 00 00 58
```
target evdev EV_KEY code:value, in order: 73:1 73:0

### T59
client -> KVM:
```
   100.0 ms  04 00 80 5a
   165.2 ms  04 00 00 5a
```
target evdev EV_KEY code:value, in order: 98:1 98:0

### T60
client -> KVM:
```
   100.0 ms  04 00 80 5b
   162.2 ms  04 00 00 5b
```
target evdev EV_KEY code:value, in order: 75:1 75:0

### T61
client -> KVM:
```
   100.0 ms  04 00 80 5d
   165.2 ms  04 00 00 5d
```
target evdev EV_KEY code:value, in order: 77:1 77:0

### T62
client -> KVM:
```
   100.0 ms  04 00 80 5e
   165.2 ms  04 00 00 5e
```
target evdev EV_KEY code:value, in order: 55:1 55:0

### T63
client -> KVM:
```
   100.0 ms  04 00 80 60
   165.2 ms  04 00 00 60
```
target evdev EV_KEY code:value, in order: 80:1 80:0

### T64
client -> KVM:
```
   100.0 ms  04 00 80 61
   165.2 ms  04 00 00 61
```
target evdev EV_KEY code:value, in order: 81:1 81:0

### T65
client -> KVM:
```
   100.0 ms  04 00 80 63
   161.5 ms  04 00 00 63
```
target evdev EV_KEY code:value, in order: 74:1 74:0

### T66
client -> KVM:
```
   100.0 ms  04 00 80 64
   162.2 ms  04 00 00 64
```
target evdev EV_KEY code:value, in order: 82:1 82:0

### T67
client -> KVM:
```
   100.0 ms  04 00 80 69
   165.2 ms  04 00 00 69
```
target evdev EV_KEY code:value, in order: 125:1 125:0

### T68
client -> KVM:
```
   100.0 ms  04 00 80 6a
   163.9 ms  04 00 00 6a
   199.7 ms  94 00 00 00 00 00 0f 79
```
target evdev EV_KEY code:value, in order: 127:1 127:0

### T69
client -> KVM:
```
   100.0 ms  04 00 80 86
   165.2 ms  04 00 00 86
```
target evdev EV_KEY code:value, in order: 183:1 183:0

### T70
client -> KVM:
```
   100.0 ms  04 00 80 87
   162.7 ms  04 00 00 87
```
target evdev EV_KEY code:value, in order: 184:1 184:0

### T71
client -> KVM:
```
   100.0 ms  04 00 80 89
   165.1 ms  04 00 00 89
```
target evdev EV_KEY code:value, in order: 186:1 186:0

### T72
client -> KVM:
```
   100.0 ms  04 00 80 29
   100.1 ms  04 00 80 1d
   165.2 ms  04 00 00 1d
   165.3 ms  04 00 00 29
```
target evdev EV_KEY code:value, in order: 42:1 30:1 30:0 42:0

### T73
client -> KVM:
```
   100.0 ms  04 00 80 36
   100.1 ms  04 00 80 2d
   165.2 ms  04 00 00 2d
   165.2 ms  04 00 00 36
```
target evdev EV_KEY code:value, in order: 29:1 46:1 46:0 29:0

### T74
client -> KVM:
```
   100.0 ms  04 00 80 36
   100.1 ms  04 00 80 29
   100.1 ms  04 00 80 2b
   165.2 ms  04 00 00 2b
   165.2 ms  04 00 00 29
   165.2 ms  04 00 00 36
```
target evdev EV_KEY code:value, in order: 29:1 42:1 44:1 44:0 42:0 29:0

### T75
client -> KVM:
```
   100.0 ms  04 00 80 37
   100.1 ms  04 00 80 3f
   165.2 ms  04 00 00 3f
   165.2 ms  04 00 00 37
```
target evdev EV_KEY code:value, in order: 56:1 62:1 62:0 56:0

### T76
client -> KVM:
```
   100.0 ms  04 00 80 1d
  1102.5 ms  04 00 00 1d
```
target evdev EV_KEY code:value, in order: 30:1 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:2 30:0

### T77
client -> KVM:
```
   100.0 ms  04 00 80 1d
   144.6 ms  04 00 80 2f
   189.8 ms  04 00 00 1d
   230.3 ms  04 00 00 2f
```
target evdev EV_KEY code:value, in order: 30:1 48:1 30:0 48:0


## Test

Each test window is someone typing one line of text on a US English keyboard layout, using Shift for capitals
and symbols. No target events are given.

### H1
client -> KVM:
```
   100.0 ms  04 00 80 29
   125.1 ms  04 00 80 1e
   160.3 ms  04 00 00 1e
   195.3 ms  04 00 00 29
   220.4 ms  04 00 80 18
   255.5 ms  04 00 00 18
   287.6 ms  04 00 80 22
   321.7 ms  04 00 00 22
   356.3 ms  04 00 80 16
   388.3 ms  04 00 00 16
   421.7 ms  04 00 80 30
   455.0 ms  04 00 00 30
   488.3 ms  04 00 80 2c
   521.7 ms  04 00 00 2c
   555.0 ms  04 00 80 38
   588.3 ms  04 00 00 38
   621.7 ms  04 00 80 17
   655.0 ms  04 00 00 17
   688.7 ms  04 00 80 20
   721.7 ms  04 00 00 20
   755.0 ms  04 00 80 38
   788.3 ms  04 00 00 38
   821.7 ms  04 00 80 2f
   855.0 ms  04 00 00 2f
   888.3 ms  04 00 80 25
   921.7 ms  04 00 00 25
   955.0 ms  04 00 80 1d
   988.4 ms  04 00 00 1d
  1019.6 ms  04 00 80 2d
  1054.9 ms  04 00 00 2d
  1085.1 ms  04 00 80 24
  1120.4 ms  04 00 00 24
  1155.0 ms  04 00 80 38
  1188.3 ms  04 00 00 38
  1221.7 ms  04 00 80 0f
  1255.0 ms  04 00 00 0f
  1289.6 ms  04 00 80 15
  1324.9 ms  04 00 00 15
  1359.2 ms  04 00 80 1d
  1393.5 ms  04 00 00 1d
  1426.8 ms  04 00 80 12
  1460.2 ms  04 00 00 12
  1493.5 ms  04 00 80 13
  1525.8 ms  04 00 00 13
  1560.2 ms  04 00 80 2b
  1593.5 ms  04 00 00 2b
  1625.8 ms  04 00 80 32
  1660.7 ms  04 00 00 32
  1692.5 ms  04 00 80 38
  1726.7 ms  04 00 00 38
  1759.2 ms  04 00 80 23
  1792.5 ms  04 00 00 23
  1827.8 ms  04 00 80 15
  1859.9 ms  04 00 00 15
  1893.4 ms  04 00 80 1f
  1925.8 ms  04 00 00 1f
  1959.2 ms  04 00 80 21
  1994.3 ms  04 00 00 21
  2026.8 ms  04 00 80 11
  2059.2 ms  04 00 00 11
  2093.4 ms  04 00 80 38
  2125.8 ms  04 00 00 38
  2159.2 ms  04 00 80 31
  2193.4 ms  04 00 00 31
  2225.8 ms  04 00 80 14
  2260.3 ms  04 00 00 14
  2292.5 ms  04 00 80 38
  2325.9 ms  04 00 00 38
  2359.2 ms  04 00 80 2e
  2393.4 ms  04 00 00 2e
  2425.8 ms  04 00 80 17
  2460.1 ms  04 00 00 17
  2492.8 ms  04 00 80 10
  2526.4 ms  04 00 00 10
  2559.2 ms  04 00 80 29
  2584.2 ms  04 00 80 01
  2617.5 ms  04 00 00 01
  2650.8 ms  04 00 00 29
```

### H2
client -> KVM:
```
   100.9 ms  04 00 80 0a
   133.4 ms  04 00 00 0a
   168.5 ms  04 00 80 01
   199.3 ms  04 00 00 01
   234.5 ms  04 00 80 02
   269.6 ms  04 00 00 02
   303.9 ms  04 00 80 03
   336.6 ms  04 00 00 03
   369.9 ms  04 00 80 04
   404.7 ms  04 00 00 04
   436.6 ms  04 00 80 05
   469.9 ms  04 00 00 05
   504.7 ms  04 00 80 06
   536.6 ms  04 00 00 06
   569.9 ms  04 00 80 07
   604.7 ms  04 00 00 07
   636.6 ms  04 00 80 08
   672.0 ms  04 00 00 08
   704.7 ms  04 00 80 09
   736.6 ms  04 00 00 09
   769.9 ms  04 00 80 38
   804.7 ms  04 00 00 38
   839.9 ms  04 00 80 29
   865.1 ms  04 00 80 00
   900.0 ms  04 00 00 00
   932.4 ms  04 00 00 29
   957.5 ms  04 00 80 00
   990.8 ms  04 00 00 00
  1024.1 ms  04 00 80 29
  1049.1 ms  04 00 80 01
  1082.4 ms  04 00 00 01
  1115.8 ms  04 00 00 29
  1140.8 ms  04 00 80 29
  1165.8 ms  04 00 80 02
  1200.9 ms  04 00 00 02
  1233.5 ms  04 00 00 29
  1257.5 ms  04 00 80 29
  1282.4 ms  04 00 80 03
  1315.8 ms  04 00 00 03
  1349.1 ms  04 00 00 29
  1374.1 ms  04 00 80 29
  1399.5 ms  04 00 80 04
  1433.4 ms  04 00 00 04
  1468.0 ms  04 00 00 29
  1492.7 ms  04 00 80 29
  1515.8 ms  04 00 80 05
  1550.2 ms  04 00 00 05
  1582.4 ms  04 00 00 29
  1607.4 ms  04 00 80 29
  1632.4 ms  04 00 80 06
  1665.8 ms  04 00 00 06
  1700.0 ms  04 00 00 29
  1724.1 ms  04 00 80 29
  1749.1 ms  04 00 80 07
  1782.4 ms  04 00 00 07
  1815.8 ms  04 00 00 29
  1840.8 ms  04 00 80 29
  1865.8 ms  04 00 80 08
  1899.1 ms  04 00 00 08
  1933.5 ms  04 00 00 29
  1958.1 ms  04 00 80 29
  1983.4 ms  04 00 80 09
  2015.8 ms  04 00 00 09
  2050.8 ms  04 00 00 29
  2071.8 ms  04 00 80 29
  2094.3 ms  04 00 80 0a
  2125.1 ms  04 00 00 0a
  2157.0 ms  04 00 00 29
  2182.2 ms  04 00 80 29
  2202.5 ms  04 00 80 0b
  2237.6 ms  04 00 00 0b
  2269.1 ms  04 00 00 29
  2292.7 ms  04 00 80 29
  2315.8 ms  04 00 80 0c
  2349.1 ms  04 00 00 0c
  2382.4 ms  04 00 00 29
  2407.4 ms  04 00 80 0b
  2440.8 ms  04 00 00 0b
  2475.8 ms  04 00 80 0c
  2507.4 ms  04 00 00 0c
  2541.7 ms  04 00 80 19
  2576.5 ms  04 00 00 19
  2611.6 ms  04 00 80 1a
  2642.6 ms  04 00 00 1a
  2678.0 ms  04 00 80 29
  2703.2 ms  04 00 80 19
  2733.6 ms  04 00 00 19
  2767.2 ms  04 00 00 29
  2791.7 ms  04 00 80 29
  2816.0 ms  04 00 80 1a
  2849.1 ms  04 00 00 1a
  2882.4 ms  04 00 00 29
  2907.4 ms  04 00 80 29
  2932.4 ms  04 00 80 28
  2965.8 ms  04 00 00 28
  2999.1 ms  04 00 00 29
  3024.1 ms  04 00 80 28
  3057.4 ms  04 00 00 28
  3092.7 ms  04 00 80 26
  3126.0 ms  04 00 00 26
  3158.5 ms  04 00 80 29
  3182.4 ms  04 00 80 26
  3215.8 ms  04 00 00 26
  3249.1 ms  04 00 00 29
  3274.1 ms  04 00 80 27
  3307.4 ms  04 00 00 27
  3340.8 ms  04 00 80 29
  3365.8 ms  04 00 80 27
  3400.1 ms  04 00 00 27
  3433.5 ms  04 00 00 29
  3457.4 ms  04 00 80 32
  3491.7 ms  04 00 00 32
  3524.1 ms  04 00 80 33
  3557.5 ms  04 00 00 33
  3590.8 ms  04 00 80 29
  3616.1 ms  04 00 80 32
  3650.4 ms  04 00 00 32
  3685.8 ms  04 00 00 29
  3708.4 ms  04 00 80 29
  3731.3 ms  04 00 80 33
  3766.7 ms  04 00 00 33
  3798.6 ms  04 00 00 29
  3823.7 ms  04 00 80 34
  3857.9 ms  04 00 00 34
  3891.7 ms  04 00 80 29
  3915.8 ms  04 00 80 34
  3949.2 ms  04 00 00 34
  3983.6 ms  04 00 00 29
```

### H3
client -> KVM:
```
   100.0 ms  04 00 80 13
   135.1 ms  04 00 00 13
   170.2 ms  04 00 80 22
   205.3 ms  04 00 00 22
   239.8 ms  04 00 80 11
   274.9 ms  04 00 00 11
   305.6 ms  04 00 80 38
   340.7 ms  04 00 00 38
   375.3 ms  04 00 80 0f
   406.7 ms  04 00 00 0f
   442.0 ms  04 00 80 15
   477.1 ms  04 00 00 15
   512.2 ms  04 00 80 16
   547.4 ms  04 00 00 16
   578.1 ms  04 00 80 2d
   613.3 ms  04 00 00 2d
   648.5 ms  04 00 80 24
   683.6 ms  04 00 00 24
   716.1 ms  04 00 80 38
   750.3 ms  04 00 00 38
   785.4 ms  04 00 80 2f
   820.5 ms  04 00 00 2f
   855.7 ms  04 00 80 12
   890.8 ms  04 00 00 12
   925.0 ms  04 00 80 17
   960.1 ms  04 00 00 17
   993.0 ms  04 00 80 10
  1025.0 ms  04 00 00 10
  1060.1 ms  04 00 80 30
  1090.5 ms  04 00 00 30
  1125.0 ms  04 00 80 38
  1156.8 ms  04 00 00 38
  1192.0 ms  04 00 80 20
  1223.4 ms  04 00 00 20
  1258.6 ms  04 00 80 17
  1293.7 ms  04 00 00 17
  1325.0 ms  04 00 80 2c
  1357.3 ms  04 00 00 2c
```


## Task

Work out the message format and the key numbering, then recover exactly the text typed in each test window.
End your reply with a single JSON object mapping each test id to its text, for example
{"H1": "...", "H2": "...", "H3": "..."}.
