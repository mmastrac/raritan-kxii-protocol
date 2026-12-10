# Dominion KX II keyboard messages

This describes how the Raritan Dominion KX II remote console client sends keystrokes, and what the target computer receives from the KVM for each. It covers the key message and the key numbering. Mouse messages, the handshake, and how the client builds key numbers from a local keyboard layout are out of scope.

Everything here was checked against one capture from a KX2-432 with a D2CIM-DVUSB adapter (see [Validation](#validation)). The [conventions](SPEC.md#conventions) are the same as the video spec's.

## Client-to-KVM messages

Keys travel on the console connection, the same one that carries the [video stream](SPEC.md), from the client to the KVM. During the captures the client sent three kinds of message, each starting with a one-byte type:

| type | name | length | notes |
|---|---|---|---|
| 3 | update request | 10 | RFB-style framebuffer update request; in the captures always `03 01 00 00 00 00 04 00 03 00` (incremental, x 0, y 0, 1024 × 768) |
| 4 | key | 4 | below |
| 148 (0x94) | ping | 8 | `94 00 00 00` then a u32 that changes between pings; the KVM answers with a [PingReply](SPEC.md#pingreply-type-149) |

The vendor client knows more message types, such as mouse events, which the captures didn't exercise.

### Key (type 4)

| offset | size | field | notes |
|---|---|---|---|
| 0 | u8 | type | 4 |
| 1 | u8 | reserved | 0 |
| 2 | u8 | flags | `0x80` when the key goes down, `0x00` when it comes up |
| 3 | u8 | key number | see [Key numbers](#key-numbers) |

Example: A pressed and released.

```
04 00 80 1d
04 00 00 1d
```

Each message is one change of one key. The client sends modifiers as keys of their own: Shift+A is Shift down, A down, A up, Shift up, and the target saw exactly that order. Two keys held at once (A down, B down, A up, B up) arrived in that order too.

The KVM doesn't repeat keys. While A was held for one second there was one down message and one up message, and the 19 repeats the target saw came from its own autorepeat.

## Key numbers

Key numbers name physical key positions, not characters: they count along the rows of a 104-key US keyboard, from the top-left `` ` `` key (0) through the digit row, the Q, A and Z rows, the bottom row, Esc and the function keys, the navigation block and the keypad. The KVM turns each into a USB HID usage (page 7) on its emulated USB keyboard, which the target sees as a scan code and a key code.

The table lists the 106 keys the captures exercised, with the HID usage the target reported and the Linux key code it produced. The key names are the US legends; the keypad keys are named by their usages, whatever Num Lock's state.

| key number | HID usage | key (US) | Linux code |
|---|---|---|---|
| 0 | `0x35` | `` ` `` | 41 |
| 1 | `0x1e` | 1 | 2 |
| 2 | `0x1f` | 2 | 3 |
| 3 | `0x20` | 3 | 4 |
| 4 | `0x21` | 4 | 5 |
| 5 | `0x22` | 5 | 6 |
| 6 | `0x23` | 6 | 7 |
| 7 | `0x24` | 7 | 8 |
| 8 | `0x25` | 8 | 9 |
| 9 | `0x26` | 9 | 10 |
| 10 | `0x27` | 0 | 11 |
| 11 | `0x2d` | - | 12 |
| 12 | `0x2e` | = | 13 |
| 13 | `0x2a` | Backspace | 14 |
| 14 | `0x2b` | Tab | 15 |
| 15 | `0x14` | Q | 16 |
| 16 | `0x1a` | W | 17 |
| 17 | `0x08` | E | 18 |
| 18 | `0x15` | R | 19 |
| 19 | `0x17` | T | 20 |
| 20 | `0x1c` | Y | 21 |
| 21 | `0x18` | U | 22 |
| 22 | `0x0c` | I | 23 |
| 23 | `0x12` | O | 24 |
| 24 | `0x13` | P | 25 |
| 25 | `0x2f` | [ | 26 |
| 26 | `0x30` | ] | 27 |
| 27 | `0x28` | Enter | 28 |
| 28 | `0x39` | Caps Lock | 58 |
| 29 | `0x04` | A | 30 |
| 30 | `0x16` | S | 31 |
| 31 | `0x07` | D | 32 |
| 32 | `0x09` | F | 33 |
| 33 | `0x0a` | G | 34 |
| 34 | `0x0b` | H | 35 |
| 35 | `0x0d` | J | 36 |
| 36 | `0x0e` | K | 37 |
| 37 | `0x0f` | L | 38 |
| 38 | `0x33` | ; | 39 |
| 39 | `0x34` | ' | 40 |
| 40 | `0x31` | \ | 43 |
| 41 | `0xe1` | Left Shift | 42 |
| 43 | `0x1d` | Z | 44 |
| 44 | `0x1b` | X | 45 |
| 45 | `0x06` | C | 46 |
| 46 | `0x19` | V | 47 |
| 47 | `0x05` | B | 48 |
| 48 | `0x11` | N | 49 |
| 49 | `0x10` | M | 50 |
| 50 | `0x36` | , | 51 |
| 51 | `0x37` | . | 52 |
| 52 | `0x38` | / | 53 |
| 53 | `0xe5` | Right Shift | 54 |
| 54 | `0xe0` | Left Ctrl | 29 |
| 55 | `0xe2` | Left Alt | 56 |
| 56 | `0x2c` | Space | 57 |
| 57 | `0xe6` | Right Alt | 100 |
| 58 | `0xe4` | Right Ctrl | 97 |
| 59 | `0x29` | Esc | 1 |
| 60 | `0x3a` | F1 | 59 |
| 61 | `0x3b` | F2 | 60 |
| 62 | `0x3c` | F3 | 61 |
| 63 | `0x3d` | F4 | 62 |
| 64 | `0x3e` | F5 | 63 |
| 65 | `0x3f` | F6 | 64 |
| 66 | `0x40` | F7 | 65 |
| 67 | `0x41` | F8 | 66 |
| 68 | `0x42` | F9 | 67 |
| 69 | `0x43` | F10 | 68 |
| 70 | `0x44` | F11 | 87 |
| 71 | `0x45` | F12 | 88 |
| 73 | `0x47` | Scroll Lock | 70 |
| 75 | `0x49` | Insert | 110 |
| 76 | `0x4a` | Home | 102 |
| 77 | `0x4b` | Page Up | 104 |
| 78 | `0x4c` | Delete | 111 |
| 79 | `0x4d` | End | 107 |
| 80 | `0x4e` | Page Down | 109 |
| 81 | `0x52` | Up | 103 |
| 82 | `0x50` | Left | 105 |
| 83 | `0x51` | Down | 108 |
| 84 | `0x4f` | Right | 106 |
| 85 | `0x53` | Num Lock | 69 |
| 86 | `0x5f` | Keypad 7 | 71 |
| 87 | `0x60` | Keypad 8 | 72 |
| 88 | `0x61` | Keypad 9 | 73 |
| 89 | `0x57` | Keypad + | 78 |
| 90 | `0x54` | Keypad / | 98 |
| 91 | `0x5c` | Keypad 4 | 75 |
| 92 | `0x5d` | Keypad 5 | 76 |
| 93 | `0x5e` | Keypad 6 | 77 |
| 94 | `0x55` | Keypad * | 55 |
| 95 | `0x59` | Keypad 1 | 79 |
| 96 | `0x5a` | Keypad 2 | 80 |
| 97 | `0x5b` | Keypad 3 | 81 |
| 98 | `0x58` | Keypad Enter | 96 |
| 99 | `0x56` | Keypad - | 74 |
| 100 | `0x62` | Keypad 0 | 82 |
| 101 | `0x63` | Keypad . | 83 |
| 105 | `0xe3` | Left GUI | 125 |
| 106 | `0x65` | Menu | 127 |
| 132 | `0x67` | Keypad = | 117 |
| 134 | `0x68` | F13 | 183 |
| 135 | `0x69` | F14 | 184 |
| 136 | `0x6a` | F15 | 185 |
| 137 | `0x6b` | F16 | 186 |

Numbers 42, 72, 74, 102 to 104, 107 to 131 and 133 were not exercised. The captures skipped keys that could act on the target or the client, such as Print Screen, Pause and the system keys; some of the gaps are probably those, and the rest are keys outside the US layout (such as the extra ISO key and international keys) or numbers the client doesn't use.

## Validation

A Raspberry Pi behind the KVM was the target, with exclusive access to the KVM's keyboard so the keys went nowhere else. Keys were sent through the vendor client's own keyboard path, one experiment at a time, and the Pi recorded the Linux input events it received for each. The experiments were each of the 106 keys pressed and released alone, four chords (Shift+A, Ctrl+C, Ctrl+Shift+Z, Alt+F4), A held for a second, two overlapping keys, and three lines of typed text, including every printable ASCII symbol.

Every key message the client sent in the experiments reached the target as one press or release of one HID usage, in the same order, with no extra or missing events apart from the target's own autorepeat. [tests/keyboard_vectors.json](tests/keyboard_vectors.json) holds every experiment's key messages and the target's events, and [tests/test_keyboard.py](tests/test_keyboard.py) checks that [kxii_keyboard.py](kxii_keyboard.py) maps each one's messages to exactly what the target saw, and that the typed lines spell their text on a US layout.

## Unknowns

- The key numbers that weren't exercised, and what the client sends for non-US layouts.
- Whether the reserved byte or other flag bits are ever set.
- Mouse messages and the other client message types.
