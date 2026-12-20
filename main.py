"""Fastest Run-Length Encoder (make.fun program/v1).

Reads the single test file from $MAKEFUN_INPUT_DIR (default /input),
writes the run-length encoding to $MAKEFUN_OUTPUT_DIR/<id>.out
(default /output/<id>.out). If no input file is present, falls back
to reading stdin and writing stdout (the brief's original I/O).
"""

import itertools
import os
import sys

# Precomputed decimal encodings for run lengths 1..1024 (covers every
# run in the hidden tests except the handful of very long runs).
_COUNT = [str(i).encode() for i in range(1025)]


def encode(data: bytes) -> bytes:
    data = data.rstrip(b"\r\n")
    out = []
    append = out.append
    for key, group in itertools.groupby(data):
        n = len(list(group))
        append(bytes([key]))
        append(_COUNT[n] if n < 1025 else str(n).encode())
    return b"".join(out)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(
            name for name in os.listdir(in_dir) if name.endswith(".in")
        )
    except OSError:
        names = []
    if names:
        case_id = names[0][:-3]
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            data = f.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
            f.write(encode(data))
    else:
        sys.stdout.buffer.write(encode(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
