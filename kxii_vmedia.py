#!/usr/bin/env python3
"""Reference parser for Dominion KX II virtual media read messages, following
VIRTUAL-MEDIA.md.

  python3 kxii_vmedia.py REQUESTS.hex

reads a hex dump of the server-to-client bytes after setup and prints each
read request as its first block and length.
"""

import struct
import sys

REQUEST = struct.Struct(">BHB4sQ")  # type, block size, count, tag, lba
REPLY = struct.Struct(">BHBH10s")  # type, reserved, count, block size, reserved
READ, DATA, KEEPALIVE, KEEPALIVE_REPLY = 0x81, 0x02, 0x04, 0x05


class FormatError(ValueError):
  pass


def parse_request(msg):
  """(lba, count, block size, tag) from one 16-byte read request."""
  if len(msg) != REQUEST.size:
    raise FormatError(f"read request is {REQUEST.size} bytes, got {len(msg)}")
  kind, block, count, tag, lba = REQUEST.unpack(msg)
  if kind != READ:
    raise FormatError(f"not a read request: type {kind:#04x}")
  return lba, count, block, tag


def reply_header(count, block=2048):
  """The 16-byte header the client sends before count blocks of data."""
  return REPLY.pack(DATA, 0, count, block, bytes(10))


def parse_reply(stream, offset=0):
  """(count, data, next offset) for the reply at offset."""
  kind, _, count, block, _ = REPLY.unpack_from(stream, offset)
  if kind != DATA:
    raise FormatError(f"not a data reply: type {kind:#04x}")
  start = offset + REPLY.size
  end = start + count * block
  if end > len(stream):
    raise FormatError("reply data runs past the end of the stream")
  return count, stream[start:end], end


def requests(stream):
  """Every read request in a server-to-client stream, skipping keepalives."""
  i = 0
  while i < len(stream):
    if stream[i] == KEEPALIVE:
      i += 1
      continue
    yield parse_request(stream[i : i + REQUEST.size])
    i += REQUEST.size


def merge(spans):
  """Join (lba, count) spans that continue each other into single reads. The
  KVM splits a target read into requests of at most 8 blocks and sends them
  back to back, so contiguity only identifies one read when the requests also
  arrive together; callers should split on time first."""
  out = []
  for lba, count in spans:
    if out and out[-1][0] + out[-1][1] == lba:
      out[-1][1] += count
    else:
      out.append([lba, count])
  return [tuple(s) for s in out]


def main(argv):
  if len(argv) != 1:
    sys.exit(__doc__)
  stream = bytes.fromhex("".join(open(argv[0]).read().split()))
  for lba, count, block, _ in requests(stream):
    print(f"read lba {lba} count {count} ({block}-byte blocks)")


if __name__ == "__main__":
  main(sys.argv[1:])
