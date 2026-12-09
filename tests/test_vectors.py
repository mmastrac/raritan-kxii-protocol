#!/usr/bin/env python3
"""Checks kxii_video.py against tests/vectors.json.

  python3 tests/test_vectors.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import kxii_video  # noqa: E402


def region(fb, x, y, w, h):
  rows = (fb.pixels[((y + j) * fb.width + x) * 3 : ((y + j) * fb.width + x + w) * 3] for j in range(h))
  return b"".join(bytes(row) for row in rows)


def main():
  vectors = json.load(open(os.path.join(HERE, "vectors.json")))["vectors"]
  failed = 0
  for v in vectors:
    stream = bytes.fromhex(v["stream"])
    fb = kxii_video.Framebuffer(1024, 768)
    kxii_video.decode(stream, 0, len(stream), fb, kxii_video.Palette())
    ok = region(fb, *v["region"]) == bytes.fromhex(v["rgb"])
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {v['name']}: {v['description']}")
  print(f"{len(vectors) - failed}/{len(vectors)} vectors pass")
  sys.exit(1 if failed else 0)


if __name__ == "__main__":
  main()
