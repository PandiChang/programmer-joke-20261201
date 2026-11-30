#!/usr/bin/env python3
"""Copy entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt, with gate pre-checks.

Standard library only. Reads the entry shipped in this repo, checks the
competition gate (UTF-8, 1..140 characters, not only whitespace),
writes it byte-for-byte to the output directory, then reads it back and
re-checks the gate. Any failure exits 1 with an error on stderr.
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 140


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    src = Path(__file__).resolve().parent / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        data = src.read_bytes()
    except OSError as exc:
        return fail(f"cannot read entry.txt: {exc}")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return fail(f"entry is {len(text)} characters, outside {MIN_CHARS}..{MAX_CHARS}")
    if not text.strip():
        return fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        return fail("entry spans more than one line")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_bytes(data)
    back = out.read_bytes()
    if back != data:
        return fail("verification read-back differs from entry.txt")
    text2 = back.decode("utf-8")
    if not MIN_CHARS <= len(text2) <= MAX_CHARS or not text2.strip():
        return fail("written entry fails the gate on re-check")
    print(f"wrote {out} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
