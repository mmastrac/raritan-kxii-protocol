# Dominion KX II video stream

This describes the video half of a Raritan Dominion KX II remote console session: the messages the KVM sends to the client after the session is set up, and the LRLE codec they use to draw the screen. It covers what a decoder needs to turn a captured stream into frames. The handshake, authentication and the client-to-server messages are out of scope here; [KEYBOARD.md](KEYBOARD.md) covers the keyboard messages.

Everything here was checked against captures from a KX2-432 (see [Validation](#validation)). Where a statement comes only from the vendor client's behavior and was not exercised by the captures, it says so.

## Conventions

- All multi-byte integers are big-endian.
- `u8`, `u16`, `u32` are unsigned; `s32` is signed.
- Offsets and lengths are in bytes unless stated otherwise.

## Session

The console connection runs on TCP port 443. The bytes described here are the application stream, after any TLS. The server's first bytes are an RFB-style version banner (`e-RIC RFB 01.29` in these captures), followed by an RFB-derived handshake that this document does not cover. Once the session is running, the server sends a sequence of messages, each starting with a one-byte type.

## Server-to-client messages

Two message types make up the video stream in the captures:

| type | name | length |
|---|---|---|
| 0 | FramebufferUpdate | 8-byte header (16 if flag bit 0 is set), plus `size` |
| 149 (0x95) | PingReply | 8 bytes |

The vendor client knows more server message types (bell, server init, user notifications, OSD state, video settings, keyboard layout, virtual media and others), but none appeared in the video stream after setup in these captures, and their layouts are not covered here. A decoder that meets an unknown type cannot skip it safely, because there's no generic length field.

### FramebufferUpdate (type 0)

| offset | size | field | notes |
|---|---|---|---|
| 0 | u8 | type | 0 |
| 1 | u8 | flags | bit 0: an extra 8 bytes follow the header. Always 0 in the captures. |
| 2 | u16 | count | number of rectangles |
| 4 | u32 | size | bytes of rectangles that follow the header, including their padding |
| 8 | 8 | extra | only if flags bit 0 is set: two `u32`s that the vendor client reads and ignores |

The next message starts at the end of the header plus `size`. `count` rectangles follow the header, each laid out as:

| offset | size | field |
|---|---|---|
| 0 | u16 | x |
| 2 | u16 | y |
| 4 | u16 | width |
| 6 | u16 | height |
| 8 | s32 | encoding |
| 12 | u32 | length (of data) |
| 16 | length | data |

Each rectangle is padded with zeros to a multiple of 4 bytes, so the next rectangle starts `(16 + length + 3) & ~3` bytes after this one.

An update can carry anything from one rectangle to several hundred (792 was the most in the captures). A full-screen redraw at 1024×768 arrived as two updates of one rectangle each, (0,0,1024,480) then (0,480,1024,288). Small changes arrive as rectangles covering only the 16×16 tiles that changed.

### PingReply (type 149)

| offset | size | field |
|---|---|---|
| 0 | u8 | type (149) |
| 1 | 3 | padding |
| 4 | u32 | serial |

These are interleaved with updates. They don't affect the picture.

## Rectangle encodings

The `encoding` field packs three parts:

| bits | meaning |
|---|---|
| 0–7 | encoding: `0x80` is LRLE |
| 8–11 | set by the client's compression options; 0 in the captures |
| 12–15 | LRLE sub-encoding, which selects the color configuration |

Every rectangle in the captures has encoding `0x1080`: LRLE, sub-encoding 1. The vendor client also has decoders for Raw, Hextile, Tight and a few others, which a KX II may use with other settings. They aren't covered here.

The client knows 14 LRLE sub-encodings. Consecutive pairs (0 and 1, 2 and 3, …) share a configuration; the client asks for one or the other of each pair depending on whether lossy video is allowed.

| sub-encoding | color data | color depth | grey depth |
|---|---|---|---|
| 0, 1 | 15-bit literals and greys | 15 | 6 |
| 2, 3 | 7-bit literals and greys | 7 | 4 |
| 4, 5 | compact (palette index and run in one byte) | 4 | 4 |
| 6, 7 | compact, grey only | 4 | 4 |
| 8, 9 | compact, grey only | 3 | 3 |
| 10, 11 | packed grey map | – | 2 |
| 12, 13 | packed grey map | – | 1 |

Only sub-encodings 0 and 1 are specified and tested below. The [Other sub-encodings](#other-sub-encodings) section sketches the rest from the client's behavior.

## LRLE, sub-encodings 0 and 1

### Tiles

A rectangle is split into 16×16 tiles, in raster order: left to right, then top to bottom. Tiles on the right and bottom edges are clipped to the rectangle, so they can be narrower or shorter than 16. Within a tile, pixels are also in raster order. The data is one stream of code bytes covering every tile in turn, with no per-tile headers or lengths. A tile ends when its last pixel has been written.

### Decoder state

The decoder keeps three pieces of state, all reset at the start of every rectangle:

- `color`: the current color, initially black.
- `copying`: whether the current operation copies from the row above, initially false.
- `above[16]`: one pixel per tile column (0–15), the last pixel written in that column, all initially black.

The state is not reset between tiles. In particular, `above` is indexed by the column within the tile, not by screen x, so at the top row of a tile "the pixel above" is the bottom row of the previous tile in the rectangle.

### Code bytes

Read a code byte `c`, then:

| `c` | meaning | pixels written |
|---|---|---|
| `0x00`–`0x7F` | **literal**: read one more byte `d`; `color = RGB555(c << 8 \| d)`; `copying = false` | 1 |
| `0x80`–`0xBF` | **grey**: `color = grey(c & 0x3F)`; `copying = false` | 1 |
| `0xC0`–`0xDF` | **repeat**: `n = c & 0x1F`; repeat the current operation | n + 1 |
| `0xE0`–`0xFE` | **copy above**: `n = c & 0x1F`; `copying = true` | n + 1 |
| `0xFF` | **copy above, long**: read one more byte `n`; `copying = true` | n + 1 |

A literal's 15 bits are `0rrrrrgggggbbbbb`: the high bit of `c` is always 0.

Writing one pixel at tile column `x`:

1. If not `copying`, set `above[x] = color`.
2. Draw `above[x]`.
3. Advance to the next pixel of the tile.

So a literal or grey draws its color once. A following repeat draws it `n + 1` more times. A copy-above run draws, for each pixel, whatever was last written in that column, which is usually the pixel directly above it in the tile. A repeat after a copy-above extends the copy.

The encoder never lets a run cross the end of a tile. The vendor client doesn't check, so a decoder that rejects such runs (as the reference decoder does) is stricter than the client.

### Color

The fields expand to 8-bit RGB as the vendor client does it:

- RGB555: each 5-bit channel `v` becomes `v * 33 / 4` (integer division), so 0 → 0 and 31 → 255.
- Grey: the 6-bit level `g` becomes `g * 65 / 16` for all three channels, so 0 → 0 and 63 → 255.

The KX II digitizes an analog video signal, so the codes describe what its digitizer saw, not the source pixels. The capture lab behind this document found:

- The black background arrives as grey 1 rather than 0, and pure white as grey 61 or 63.
- 1-pixel detail is softened: a single white pixel arrives as a bright pixel with grey neighbors.
- The digitizer ran about 25% hot and clipped. Colors that were 211–228 on the source decoded as 255, and a mid-level source value of 143 decoded as 173.

None of this is part of the protocol, and the KVM has its own video settings to adjust gain and offset. But it means a decoder fed by a mis-calibrated KVM can't reproduce the source exactly. The best fit to this lab's source images used `v * 33 / 5` for 5-bit channels, capped at 232, and `g * 33 / 10` for greys. That's a calibration for one setup, not part of the format.

### Examples

A solid red 16×16 tile is 5 bytes:

```
7c 00    literal 0x7c00 = (31, 0, 0) → red          1 pixel   (row 0, column 0)
de       repeat, n = 30                             31 pixels (to row 1, column 15)
ff df    copy above (long), n = 0xdf = 223          224 pixels (rows 2–15)
```

A white pixel at (1,0) of an otherwise black tile, as the KX2 encoded it (note the softened neighbor):

```
81       grey 1 (black as digitized)                1 pixel   (0,0)
7f bf    literal 0x7fbf = (31, 29, 31), near-white  1 pixel   (1,0)
8b       grey 11, a dim neighbor                    1 pixel   (2,0)
81       grey 1                                     1 pixel   (3,0)
de       repeat, n = 30                             31 pixels (to row 2, column 2)
c0       repeat, n = 0                              1 pixel   (row 2, column 3)
ff db    copy above (long), n = 219                 220 pixels (to the end of the tile)
```

The whole message that carried it, including the trailing ping reply:

```
00 00 00 01  00 00 00 1c                 FramebufferUpdate, flags 0, 1 rectangle, size 28
00 40 00 40  00 10 00 10                 x 64, y 64, 16 × 16
00 00 10 80  00 00 00 09                 encoding 0x1080 (LRLE, sub-encoding 1), length 9
81 7f bf 8b 81 de c0 ff db  00 00 00     data, padded to a multiple of 4
95 00 00 00  00 00 02 53                 PingReply, serial 0x253
```

`tests/vectors.json` has 13 such messages from the captures with the pixels they decode to.

## Other sub-encodings

These were not seen in the captures. This outline follows the vendor client's decoder and is untested.

- **7-bit (2, 3):** the same codes as above, except that a literal is a single byte (`0x00`–`0x7F`, an index into a 128-color table) and greys come from a 4-bit table (level `g` → `g * 17`).
- **Compact (4–9):** bytes `0xE0`–`0xFF` are copy-above codes as above. Any other byte carries both a color and a run. In 3-bit modes, the color is a palette index in bits 0–2 and the run in bits 3–7; in 4-bit modes, the index is in bits 0–3 and the run in bits 4–7. The byte writes run + 1 pixels and clears `copying`.
- **Grey map (10–13):** each tile is a bitmap of grey levels with no codes, one row at a time. A byte holds 8/depth pixels, the leftmost in the most significant bits, and a row's last byte holds any pixels left over.

## Validation

The captures came from a KX2-432 whose target was a Raspberry Pi showing known images: solid fills, rectangles, gradients, single pixels and patterns in one 16×16 tile, and photographs. The framebuffer was read back from the Pi after each image as ground truth. The capture lab is described in this repository's README.

`kxii_video.py` decoded the whole 13.7 MB stream from one session (75 checkpoints) under the strict rules above: 56,884 FramebufferUpdates carrying 63,423 rectangles, and 584 PingReplies. There were no format errors. Every rectangle used encoding `0x1080` and exactly its stated length, every update's flags were 0, all padding was zeros, and no run crossed a tile. Given the same color mapping, its frames were pixel-identical at every checkpoint to a decoder written independently. With nominal colors, an average of 83% of the pixels in each training checkpoint came out within ±24 per channel of the source. The remaining error is the digitizer's color gain, described under [Color](#color).

## Unknowns

- What the 8 extra header bytes (flags bit 0) contain, and when the KVM sends them.
- What bits 8–11 of the encoding select.
- The layouts of the other server message types, and anything about the handshake, authentication or client messages.
- How the 7-bit and compact palettes are defined, and whether the other sub-encodings and encodings behave as the client implies.
