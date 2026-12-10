#!/usr/bin/env python3
"""Reference parser for Dominion KX II keyboard messages, following
KEYBOARD.md.

  python3 kxii_keyboard.py STREAM.hex

reads a hex dump of the client-to-KVM bytes after setup, skips the other
client messages and prints each key event.
"""

import sys

KEY, UPDATE_REQUEST, PING = 0x04, 0x03, 0x94
LENGTHS = {KEY: 4, UPDATE_REQUEST: 10, PING: 8}
PRESSED = 0x80

# Key number: (USB HID usage on page 7, key on a US layout). Only the keys
# the captures exercised; see KEYBOARD.md for the gaps.
KEYS = {
  0: (0x35, "`"),
  1: (0x1e, "1"),
  2: (0x1f, "2"),
  3: (0x20, "3"),
  4: (0x21, "4"),
  5: (0x22, "5"),
  6: (0x23, "6"),
  7: (0x24, "7"),
  8: (0x25, "8"),
  9: (0x26, "9"),
  10: (0x27, "0"),
  11: (0x2d, "-"),
  12: (0x2e, "="),
  13: (0x2a, "Backspace"),
  14: (0x2b, "Tab"),
  15: (0x14, "Q"),
  16: (0x1a, "W"),
  17: (0x08, "E"),
  18: (0x15, "R"),
  19: (0x17, "T"),
  20: (0x1c, "Y"),
  21: (0x18, "U"),
  22: (0x0c, "I"),
  23: (0x12, "O"),
  24: (0x13, "P"),
  25: (0x2f, "["),
  26: (0x30, "]"),
  27: (0x28, "Enter"),
  28: (0x39, "Caps Lock"),
  29: (0x04, "A"),
  30: (0x16, "S"),
  31: (0x07, "D"),
  32: (0x09, "F"),
  33: (0x0a, "G"),
  34: (0x0b, "H"),
  35: (0x0d, "J"),
  36: (0x0e, "K"),
  37: (0x0f, "L"),
  38: (0x33, ";"),
  39: (0x34, "'"),
  40: (0x31, "\\"),
  41: (0xe1, "Left Shift"),
  43: (0x1d, "Z"),
  44: (0x1b, "X"),
  45: (0x06, "C"),
  46: (0x19, "V"),
  47: (0x05, "B"),
  48: (0x11, "N"),
  49: (0x10, "M"),
  50: (0x36, ","),
  51: (0x37, "."),
  52: (0x38, "/"),
  53: (0xe5, "Right Shift"),
  54: (0xe0, "Left Ctrl"),
  55: (0xe2, "Left Alt"),
  56: (0x2c, "Space"),
  57: (0xe6, "Right Alt"),
  58: (0xe4, "Right Ctrl"),
  59: (0x29, "Esc"),
  60: (0x3a, "F1"),
  61: (0x3b, "F2"),
  62: (0x3c, "F3"),
  63: (0x3d, "F4"),
  64: (0x3e, "F5"),
  65: (0x3f, "F6"),
  66: (0x40, "F7"),
  67: (0x41, "F8"),
  68: (0x42, "F9"),
  69: (0x43, "F10"),
  70: (0x44, "F11"),
  71: (0x45, "F12"),
  73: (0x47, "Scroll Lock"),
  75: (0x49, "Insert"),
  76: (0x4a, "Home"),
  77: (0x4b, "Page Up"),
  78: (0x4c, "Delete"),
  79: (0x4d, "End"),
  80: (0x4e, "Page Down"),
  81: (0x52, "Up"),
  82: (0x50, "Left"),
  83: (0x51, "Down"),
  84: (0x4f, "Right"),
  85: (0x53, "Num Lock"),
  86: (0x5f, "Keypad 7"),
  87: (0x60, "Keypad 8"),
  88: (0x61, "Keypad 9"),
  89: (0x57, "Keypad +"),
  90: (0x54, "Keypad /"),
  91: (0x5c, "Keypad 4"),
  92: (0x5d, "Keypad 5"),
  93: (0x5e, "Keypad 6"),
  94: (0x55, "Keypad *"),
  95: (0x59, "Keypad 1"),
  96: (0x5a, "Keypad 2"),
  97: (0x5b, "Keypad 3"),
  98: (0x58, "Keypad Enter"),
  99: (0x56, "Keypad -"),
  100: (0x62, "Keypad 0"),
  101: (0x63, "Keypad ."),
  105: (0xe3, "Left GUI"),
  106: (0x65, "Menu"),
  132: (0x67, "Keypad ="),
  134: (0x68, "F13"),
  135: (0x69, "F14"),
  136: (0x6a, "F15"),
  137: (0x6b, "F16"),
}
USAGES = {usage: number for number, (usage, _) in KEYS.items()}


class FormatError(ValueError):
  pass


def key_message(number, pressed):
  """The 4 bytes the client sends for one key going down or up."""
  if not 0 <= number <= 255:
    raise FormatError(f"key number out of range: {number}")
  return bytes([KEY, 0, PRESSED if pressed else 0, number])


def parse_key(msg):
  """(key number, pressed) from one key message."""
  if len(msg) != 4 or msg[0] != KEY or msg[1] != 0 or msg[2] & ~PRESSED:
    raise FormatError(f"not a key message: {msg.hex()}")
  return msg[3], bool(msg[2] & PRESSED)


def messages(stream):
  """Split a client-to-KVM stream into (type, bytes) messages."""
  i = 0
  while i < len(stream):
    n = LENGTHS.get(stream[i])
    if n is None:
      raise FormatError(f"unknown client message type {stream[i]:#04x} at offset {i}")
    yield stream[i], stream[i : i + n]
    i += n


def key_events(stream):
  """(key number, pressed) for every key message in a client stream."""
  return [parse_key(m) for kind, m in messages(stream) if kind == KEY]


def main(argv):
  if len(argv) != 1:
    sys.exit(__doc__)
  stream = bytes.fromhex("".join(open(argv[0]).read().split()))
  for number, pressed in key_events(stream):
    usage, name = KEYS.get(number, (None, "?"))
    usage = f"{usage:#04x}" if usage is not None else "unknown"
    print(f"{'down' if pressed else 'up  '} key {number:3d}  usage {usage}  {name}")


if __name__ == "__main__":
  main(sys.argv[1:])
