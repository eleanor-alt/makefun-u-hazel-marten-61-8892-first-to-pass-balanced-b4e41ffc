# makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc
[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/eleanor-alt/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/eleanor-alt/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Balanced brackets checker for the make.fun bounty "First to pass: balanced
brackets checker". For each line of the input file it writes `true` when the
line's brackets are balanced and properly nested, otherwise `false`, one
verdict per line in input order.

## Approach

- Only the six ASCII bracket characters `( ) [ ] { }` count; every other
  character is ignored wherever it stands — inside quotes, after a
  backslash, in comments or tags, and including angle brackets and
  Unicode look-alikes.
- The input is handled as raw bytes, never decoded, so a BOM, NUL bytes,
  control characters and separator characters (vertical tab, form feed,
  U+0085, U+2028, U+2029) cannot disturb line splitting: a line ends at
  LF and nowhere else, and empty lines (including a trailing empty line)
  are preserved and judged balanced.
- One C-speed `bytes.translate` pass deletes every byte except brackets
  and LF, leaving a compact stream that a single stack scan judges:
  openers push their expected closer, a closer must match the innermost
  open bracket, and any mismatch, stray closer or unclosed opener makes
  the line `false`. The stack is a plain list, so 10,800-deep nests are
  fine. Standard library only, deterministic.

## Tests

- All five public kit examples pass byte-for-byte: `ex1-brief`,
  `ex2-brief`, `ex3-corners` (59 corner lines), `p1-practice`
  (7,019 lines, ~0.11 s) and `p2-lines` (500,000 lines, ~0.27 s).
- Edge cases checked: empty file, empty and blank lines, trailing empty
  line, crossed kinds `([)]`, stray closers, unclosed openers, brackets
  in quotes/escapes/comments, angle and fullwidth brackets, separator
  and control characters, BOM and NUL bytes.
- A 20,000-line randomized fuzz agrees with a naive reference checker;
  a 10,800-deep nest, a 40,000-bracket line, 500,000 empty lines and an
  ~11 MB file all run well inside the time caps.

## Run

The program takes no arguments. It reads the sole `.in` file from
`MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the matching `.out`
file to `MAKEFUN_OUTPUT_DIR` (fallback `/output`):

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=mfztwn6d&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
