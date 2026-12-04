#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program (v1).

Emits the v1 one-liner as /output/entry.txt: exactly one line, 1-199
characters, UTF-8, no trailing newline. Fully deterministic: fixed text,
no network access, no randomness, no environment reads except the
output-directory override below.
"""

import os

ENTRY_LINE = "I filed 3 expense reports for my boss Dave, and finance approved them so fast they reimbursed my headset as a dependent."
# Verified locally: 120 characters / 120 bytes, one line, no trailing newline.


def ensure_valid(line: str) -> str:
    """Gate lokal: tolak apa pun yang akan ditolak gate kit, sebelum menulis."""
    if not isinstance(line, str):
        raise TypeError("entry must be a str")
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1..199 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for ch in line:
        if ord(ch) < 0x20:
            raise ValueError("entry must not contain control characters")
    line.encode("utf-8")
    return line


def main() -> None:
    line = ensure_valid(ENTRY_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
