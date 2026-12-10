#!/usr/bin/env python3
"""Checks kxii_keyboard.py against tests/keyboard_vectors.json.

  python3 tests/test_keyboard.py

For each step, the client's key messages, mapped through the key table, must
give the same presses and releases, in the same order, as the target saw
(ignoring the target's own autorepeat), and typed steps must spell their
text on a US layout.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import kxii_keyboard  # noqa: E402

SHIFTED = dict(zip("`1234567890-=[]\\;',./", "~!@#$%^&*()_+{}|:\"<>?"))
SHIFTS = {0xE1, 0xE5}


def typed(events):
  """The text a sequence of (usage, pressed) spells on a US layout."""
  out, shift = [], False
  for usage, pressed in events:
    if usage in SHIFTS:
      shift = pressed
      continue
    if not pressed:
      continue
    name = kxii_keyboard.KEYS[kxii_keyboard.USAGES[usage]][1]
    char = " " if name == "Space" else name
    if len(char) != 1:
      raise ValueError(f"cannot type {name}")
    if char.isalpha():
      out.append(char if shift else char.lower())
    else:
      out.append(SHIFTED.get(char, char) if shift else char)
  return "".join(out)


def main():
  vectors = json.load(open(os.path.join(HERE, "keyboard_vectors.json")))
  failed = 0
  for k in vectors["keys"]:
    if kxii_keyboard.KEYS.get(k["keyno"], (None,))[0] != k["hid_usage"]:
      failed += 1
      print(f"FAIL key table: {k}")
  for s in vectors["steps"]:
    stream = b"".join(bytes.fromhex(m["hex"]) for m in s["messages"])
    sent = [(kxii_keyboard.KEYS[n][0], p) for n, p in kxii_keyboard.key_events(stream)]
    seen = [(usage, value == 1) for usage, _, value in s["target"] if value != 2]
    ok = sent == seen
    if "text" in s:
      ok = ok and typed(sent) == s["text"]
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {s['id']}: {len(sent)} key events")
  # An update request and a ping from the same session around a press of A.
  mixed = bytes.fromhex("03010000000004000300" "04008001" "9400000000000f76" "04000001")
  ok = kxii_keyboard.key_events(mixed) == [(1, True), (1, False)]
  failed += not ok
  print(f"{'ok  ' if ok else 'FAIL'} mixed: key messages between other client messages")
  total = len(vectors["steps"]) + len(vectors["keys"]) + 1
  print(f"{total - failed}/{total} passed ({len(vectors['keys'])} keys, {len(vectors['steps'])} steps)")
  sys.exit(1 if failed else 0)


if __name__ == "__main__":
  main()
