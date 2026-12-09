#!/usr/bin/env python3
"""Reference decoder for the Raritan Dominion KX II video stream.

Decodes the server-to-client half of a KVM session, starting at the first
message after the handshake, into an RGB framebuffer. See SPEC.md for the
format. This is written for clarity, not speed.

  kxii_video.py STREAM START END OUT.ppm [--size WxH] [--gain G]

decodes the messages in STREAM[START:END] onto a black framebuffer and writes
the result as a binary PPM. --gain scales decoded colors (1.0 is the nominal
mapping; see "Color" in SPEC.md for why a capture may need less).
"""

import struct
import sys

# Server-to-client message types seen in the video stream.
FRAMEBUFFER_UPDATE = 0
PING_REPLY = 149

# Rectangle encodings: the low byte is the encoding, bits 12-15 a sub-encoding.
ENCODING_LRLE = 0x80


class FormatError(Exception):
  pass


class Framebuffer:
  def __init__(self, width, height):
    self.width, self.height = width, height
    self.pixels = bytearray(width * height * 3)

  def put(self, x, y, rgb):
    if 0 <= x < self.width and 0 <= y < self.height:
      i = (y * self.width + x) * 3
      self.pixels[i : i + 3] = rgb

  def ppm(self):
    return b"P6 %d %d 255\n" % (self.width, self.height) + bytes(self.pixels)


class Palette:
  """Maps LRLE color fields to RGB, as the vendor client does, times a gain."""

  def __init__(self, gain=1.0):
    scale = lambda v: min(255, round(v * gain))  # noqa: E731
    self.level5 = [scale(v * 33 // 4) for v in range(32)]  # 5-bit channel: 31 -> 255
    self.grey6 = [scale(g * 65 // 16) for g in range(64)]  # 6-bit grey: 63 -> 255

  def rgb555(self, v):
    return bytes((self.level5[v >> 10 & 31], self.level5[v >> 5 & 31], self.level5[v & 31]))

  def grey(self, g):
    return bytes((self.grey6[g],) * 3)


BLACK = bytes(3)


def decode_lrle(fb, palette, x, y, w, h, data):
  """Draws one LRLE rectangle (sub-encodings 0 and 1: 15-bit color, 6-bit grey).

  Returns the number of data bytes consumed."""
  pos = 0

  def byte():
    nonlocal pos
    if pos >= len(data):
      raise FormatError(f"LRLE data ends early ({len(data)} bytes) in {w}x{h} at ({x},{y})")
    pos += 1
    return data[pos - 1]

  above = [BLACK] * 16  # last pixel written in each tile column; carries across tiles
  color, copying = BLACK, False
  for ty in range(y, y + h, 16):
    for tx in range(x, x + w, 16):
      tw, th = min(16, x + w - tx), min(16, y + h - ty)
      px = py = 0
      while py < th:
        code = byte()
        if code & 0xE0 == 0xE0:  # copy the pixel above, n + 1 times
          copying = True
          run = byte() if code == 0xFF else code & 0x1F
        elif code < 0x80:  # 15-bit literal (two bytes), one pixel
          color, copying, run = palette.rgb555(code << 8 | byte()), False, 0
        elif code < 0xC0:  # 6-bit grey, one pixel
          color, copying, run = palette.grey(code & 0x3F), False, 0
        else:  # 0xC0-0xDF: repeat the previous operation n more times
          run = code & 0x1F
        for _ in range(run + 1):
          if py >= th:
            raise FormatError(f"run crosses the end of the tile at ({tx},{ty})")
          if not copying:
            above[px] = color
          fb.put(tx + px, ty + py, above[px])
          px += 1
          if px == tw:
            px, py = 0, py + 1
  return pos


def decode(stream, start, end, fb, palette):
  """Applies every message in stream[start:end]. Returns where it stopped."""
  pos = start
  while pos < end:
    kind = stream[pos]
    if kind == PING_REPLY:  # u8 type, 3 pad, u32 serial
      pos += 8
      continue
    if kind != FRAMEBUFFER_UPDATE:
      raise FormatError(f"unknown message type {kind} at {pos}")
    flags, count, size = struct.unpack_from(">BHI", stream, pos + 1)
    body = pos + 8 + (8 if flags & 1 else 0)
    if body + size > end:
      break  # the update continues past the window
    at = body
    for _ in range(count):
      rx, ry, rw, rh, encoding, length = struct.unpack_from(">HHHHiI", stream, at)
      data = stream[at + 16 : at + 16 + length]
      if encoding & 0xFF == ENCODING_LRLE and encoding >> 12 & 0xF in (0, 1):
        used = decode_lrle(fb, palette, rx, ry, rw, rh, data)
        if used != length:
          raise FormatError(f"rectangle at {at} used {used} of {length} bytes")
      else:
        raise FormatError(f"unsupported encoding {encoding:#x} at {at}")
      at += (16 + length + 3) & ~3
    pos = body + size
  return pos


def main(argv):
  if len(argv) < 4:
    sys.exit(__doc__)
  path, start, end, out, *rest = argv
  width, height, gain = 1024, 768, 1.0
  while rest:
    flag, value, *rest = rest
    if flag == "--size":
      width, height = map(int, value.split("x"))
    elif flag == "--gain":
      gain = float(value)
    else:
      sys.exit(__doc__)
  stream = open(path, "rb").read()
  fb = Framebuffer(width, height)
  stopped = decode(stream, int(start), min(int(end), len(stream)), fb, Palette(gain))
  open(out, "wb").write(fb.ppm())
  print(f"decoded {stopped - int(start)} bytes", file=sys.stderr)


if __name__ == "__main__":
  main(sys.argv[1:])
