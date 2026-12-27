#!/usr/bin/env python3
"""Balanced brackets checker.

Reads the sole .in file from MAKEFUN_INPUT_DIR (fallback /input) and
writes the matching .out file to MAKEFUN_OUTPUT_DIR (fallback /output).
One lowercase true/false line per input line, LF-terminated.

Only the six ASCII bracket bytes count; every other byte is ignored,
wherever it stands (quotes, escapes, comments, Unicode look-alikes,
BOM, NUL, control characters). A line ends at LF and nowhere else, so
the input is handled as raw bytes and never decoded or split with
splitlines(). Empty lines are balanced.
"""

import os
import sys

# Byte values of the six bracket characters and LF.
LF = 10
# Expected closer for each opener byte, 0 for every other byte:
# ( -> ), [ -> ], { -> }. A flat table keeps the inner loop to one
# index instead of a dict lookup.
_EXPECTED = [0] * 128
_EXPECTED[40] = 41
_EXPECTED[91] = 93
_EXPECTED[123] = 125

# Every byte except the six brackets and LF is deleted in one C-speed
# pass, leaving a compact stream of just brackets and line breaks.
_KEEP = frozenset((LF, 40, 41, 91, 93, 123, 125))
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

TRUE = b"true\n"
FALSE = b"false\n"


def verdicts(data):
    """Return the output bytes for the raw input bytes."""
    if not data:
        return b""
    stream = data.translate(None, _DELETE)
    out = []
    append = out.append
    stack = []  # expected closing bytes, innermost last
    push = stack.append
    pop = stack.pop
    expected = _EXPECTED
    bad = False
    for byte in stream:
        if byte == LF:
            append(FALSE if (bad or stack) else TRUE)
            stack.clear()
            bad = False
        elif bad:
            continue
        elif expected[byte]:
            push(expected[byte])
        elif stack and stack[-1] == byte:
            pop()
        else:
            # A closer with nothing matching open: crossing kinds or
            # a closer with nothing open at all.
            bad = True
    # Per the brief every line ends with LF, so nothing is pending.
    # If a final line somehow lacks its LF, still judge it rather
    # than dropping it.
    if not data.endswith(b"\n"):
        append(FALSE if (bad or stack) else TRUE)
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    name = sorted(names)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    result = verdicts(data)
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
