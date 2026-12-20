# Fastest Run-Length Encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for the [Fastest Run-Length Encoder bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) on make.fun ($2, 1 paid place, deadline 24 Dec 2026).

## What it does

`main.py` encodes one line of lowercase letters `a`–`z` as run-length
pairs: every maximal run becomes the letter followed by its length in
decimal, with no separators. A run of length one is written with a
count of `1`.

- `aaabbc` → `a3b2c1`
- `abcd` → `a1b1c1d1`
- `zzzzzzzzzz` → `z10`
- `abba` → `a1b2a1` (a letter coming back after another one starts a new run)
- 900,000 `f`s → `f900000`

## How it runs

Python 3.13, standard library only, no network:

```
python3 -P -s main.py
```

Each run handles one test: it reads the only file in the input
directory (`MAKEFUN_INPUT_DIR`, default `/input`) and writes the
encoding to the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`) under the same name with a `.out` extension. Any line end
(LF, CRLF, or none) is stripped before encoding, so it is never
counted as a run.

## How it is fast

Byte-level manual loop, single pass, no regex and no
`itertools.groupby` (both cost more than they save here):

- Runs of length 1 — the dominant case in the hidden tests — take a
  fast path: one precomputed-table lookup and one list append per
  letter, no `str()` call, no slice.
- Longer runs are scanned ahead in 16-byte chunks, then finished byte
  by byte; counts 1–9 come from the same precomputed table, larger
  counts are rendered with `str()` only when they occur.
- Output parts are collected in a list and joined once.

Local clean-test timings (Python 3.13, whole process including
interpreter start, two runs from scratch, byte-identical outputs):
205,000 alternating letters ≈ 76–86 ms, 200,000 alphabet letters ≈
75–94 ms, 378,000 random two-letter input ≈ 106–109 ms, a single run
of 900,000 letters ≈ 26 ms — all far below the 0.75–1.3 s caps.

## License

MIT — see [LICENSE](LICENSE).
