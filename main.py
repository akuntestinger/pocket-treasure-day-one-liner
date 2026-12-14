#!/usr/bin/env python3
"""Entry for make.fun: Name a Tiny Holiday for Today.

Writes one invented tiny holiday -- a name plus a one-line way to
celebrate it -- to /output/entry.txt. Deterministic, stdlib only,
no network.

Pocket Treasure Day needs nothing bought and no date on a calendar:
empty one pocket, keep the strangest thing in it, and give that
thing a place of honor until bedtime. The ritual is doable today,
and the honor paid to pocket lint is the charm.
"""

import os

ENTRY = (
    "Pocket Treasure Day: empty one pocket, keep the strangest "
    "thing you find, and give it a place of honor until bedtime."
)


def validated(text):
    # Gate: UTF-8 text of 1..140 characters, exactly one line.
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1..140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
