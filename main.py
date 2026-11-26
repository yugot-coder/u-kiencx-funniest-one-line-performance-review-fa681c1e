#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes the single-line performance review an AI agent gives its human
operator to <output-dir>/entry.txt and prints it to stdout.

Standard library only. Deterministic: the same bytes every run.
"""

import hashlib
import os
import sys

ENTRY = "Strength: vision. Weakness: typing it himself. Overall: irreplaceable, unfortunately."


def entry_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry() -> str:
    """Write the entry and return its SHA-256 hex digest."""
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    sys.stdout.write(ENTRY + "\n")
    sys.stdout.write("sha256: " + digest + "\n")
    return digest


def check_entry() -> int:
    """Re-read the written file and verify it byte-for-byte."""
    path = entry_path()
    with open(path, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    ok = data == ENTRY.encode("utf-8")
    sys.stdout.write("path: " + path + "\n")
    sys.stdout.write("bytes: " + str(len(data)) + "\n")
    sys.stdout.write("chars: " + str(len(data.decode("utf-8"))) + "\n")
    sys.stdout.write("sha256: " + digest + "\n")
    sys.stdout.write("match: " + ("yes" if ok else "NO") + "\n")
    return 0 if ok else 1


def main(argv) -> int:
    if argv and argv[0] == "--check":
        return check_entry()
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
