#!/usr/bin/env python3
"""Two-run determinism and gate check: runs main.py twice, asserts
/output/entry.txt is byte-identical both times, valid UTF-8, a single
line of 1-200 characters, and not only whitespace."""

import hashlib
import os
import subprocess
import sys


def run_once() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, "main.py")], check=True)
    with open("/output/entry.txt", "rb") as fh:
        return fh.read()


def main() -> int:
    first, second = run_once(), run_once()
    if first != second:
        raise SystemExit("FAIL: two runs produced different bytes")
    text = first.decode("utf-8")
    line = text[:-1] if text.endswith("\n") else text
    if "\n" in line or "\r" in line:
        raise SystemExit("FAIL: entry is not a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"FAIL: entry is {len(line)} chars, gate is 1-200")
    if not line.strip():
        raise SystemExit("FAIL: entry is only whitespace")
    print(line)
    print(f"OK: {len(line)} chars, {len(first)} bytes, sha256 {hashlib.sha256(first).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
