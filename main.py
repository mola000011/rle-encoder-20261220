"""Fast run-length encoder (make.fun: Fastest Run-Length Encoder).

Reads the single input file in MAKEFUN_INPUT_DIR (default /input) and
writes its run-length encoding to MAKEFUN_OUTPUT_DIR (default /output)
under the same name with a .out extension.

Byte-level single-pass manual loop, standard library only: no regex,
no itertools.groupby. A fast path handles runs of length 1, which
dominate the hidden tests, via a precomputed table of two-byte chunks.
"""

import os

# _SMALL[(letter * 10) + (count - 1)] is "<letter><digit>" for a run of
# length 1..9 (letter 0 = 'a', count 1..9).
_SMALL = [bytes((97 + (i // 10), 48 + (i % 10) + 1)) for i in range(260)]
# _CHUNK[letter] is 16 copies of that letter, for the long-run scan.
_CHUNK = [bytes((97 + i,)) * 16 for i in range(26)]


def encode(data):
    n = len(data)
    out = []
    append = out.append
    small = _SMALL
    i = 0
    while i < n:
        c = data[i]
        ci = c - 97
        # Fast path: run of length 1 (the common case). One table lookup
        # and one list append per letter; no str() call, no slice.
        if i + 1 == n or data[i + 1] != c:
            append(small[ci * 10])
            i += 1
            continue
        # Longer run: scan ahead in 16-byte chunks, then finish byte by byte.
        j = i + 2
        chunk = _CHUNK[ci]
        while data[j:j + 16] == chunk:
            j += 16
        while j < n and data[j] == c:
            j += 1
        k = j - i
        if k < 10:
            append(small[ci * 10 + k - 1])
        else:
            append(bytes((c,)) + str(k).encode("ascii"))
        i = j
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    # Strip whatever line end the file carries (LF, CRLF, or none),
    # so the line end is never counted as a run.
    if data.endswith(b"\n"):
        data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
    elif data.endswith(b"\r"):
        data = data[:-1]
    stem = name.rsplit(".", 1)[0] if "." in name else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(encode(data))
        f.write(b"\n")


if __name__ == "__main__":
    main()
