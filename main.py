#!/usr/bin/env python3
"""Office Joke-Off v1: emit the single-sentence office joke.

Writes the joke to entry.txt under the output directory. The text is
fixed in this file; the program never touches the network, never reads
the environment apart from the output-directory override, and never
rolls dice. Running it twice yields the same bytes twice.
"""

from pathlib import Path
import os

JOKE = (
    "I filed 3 expense reports for my boss Dave, and finance approved "
    "them so fast they reimbursed my headset as a dependent."
)
# Counted with code, not by eye: 120 characters, one sentence, no newline.


def check_line(text):
    """Refuse any text the sealed gate would refuse, before writing it."""
    if not text or text != text.strip():
        raise ValueError("joke must be non-blank with no edge whitespace")
    size = len(text)
    if size > 199:
        raise ValueError("joke too long: %d characters" % size)
    bad = [c for c in text if ord(c) < 0x20]
    if bad:
        raise ValueError("joke holds control characters")
    if text.count("\n") or text.count("\r"):
        raise ValueError("joke must stay on one line")
    text.encode("utf-8")
    return text


def main():
    joke = check_line(JOKE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
