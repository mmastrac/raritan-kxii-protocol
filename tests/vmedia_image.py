#!/usr/bin/env python3
"""The contents of DATA.BIN, the one file on the virtual media test image.

  python3 tests/vmedia_image.py DATA.BIN

DATA.BIN is 4096 blocks of 2048 bytes. Each block starts with a tag naming its
index, and the rest is one of four kinds by index mod 4: random, zeros,
repeated text, random. In the test image it starts at ISO sector 25, so ISO
sector N holds block N - 25.
"""

import hashlib
import sys

BLOCK = 2048
BLOCKS = 4096


def block(i):
  tag = f"KVMLAB block {i:06d}\n".encode()
  kind = i % 4
  if kind == 1:
    body = bytes(BLOCK - len(tag))
  elif kind == 2:
    body = (f"sector {i} of the kvmlab virtual media test. " * 64).encode()
  else:
    seed = hashlib.sha256(f"kvmlab {i}".encode()).digest()
    body = b"".join(hashlib.sha256(seed + n.to_bytes(4, "big")).digest() for n in range(64))
  return (tag + body)[:BLOCK]


if __name__ == "__main__":
  if len(sys.argv) != 2:
    sys.exit(__doc__)
  with open(sys.argv[1], "wb") as f:
    for i in range(BLOCKS):
      f.write(block(i))
