#!/usr/bin/env python3
"""Checks kxii_vmedia.py against tests/vmedia_vectors.json.

  python3 tests/test_vmedia.py

For each read the target made, the KVM's requests must parse to spans that
merge into exactly that read, each reply header must match the one
kxii_vmedia.py would build, and the reply data must be the image's sectors.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kxii_vmedia  # noqa: E402
import vmedia_image  # noqa: E402


def main():
  vectors = json.load(open(os.path.join(HERE, "vmedia_vectors.json")))
  first = vectors["image"]["data_bin_first_lba"]
  failed = 0
  for r in vectors["reads"]:
    parsed = [kxii_vmedia.parse_request(bytes.fromhex(h)) for h in r["requests"]]
    spans = [(lba, count) for lba, count, _, _ in parsed]
    data = b"".join(vmedia_image.block(n - first) for n in range(r["lba"], r["lba"] + r["sectors"]))
    checks = [
      kxii_vmedia.merge(spans) == [(r["lba"], r["sectors"])],
      all(count <= 8 and block == 2048 for _, count, block, _ in parsed),
      [h for h in r["reply_headers"]] == [kxii_vmedia.reply_header(c).hex() for _, c in spans],
      hashlib.sha256(data).hexdigest() == r["data_sha256"],
    ]
    ok = all(checks)
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} read lba {r['lba']} x{r['sectors']} in {len(spans)} request(s)")
  print(f"{len(vectors['reads']) - failed}/{len(vectors['reads'])} passed")
  sys.exit(1 if failed else 0)


if __name__ == "__main__":
  main()
