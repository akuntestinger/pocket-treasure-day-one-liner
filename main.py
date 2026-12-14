"""Pocket Treasure Day, a tiny invented holiday.

The ritual turns pocket lint archaeology into ceremony: dig out one
pocket, crown its oddest contents, and display the winner proudly
until bedtime ends the exhibition.
"""

import os
import sys

MAXIMUM = 140
ENTRY = "Pocket Treasure Day: empty one pocket, keep the strangest thing you find, and give it a place of honor until bedtime."


class PocketTreasure:
    def __init__(self, text, maximum):
        self.text = text
        self.maximum = maximum

    def validate(self):
        if len(self.text) < 1:
            sys.exit("entry is empty; aborting")
        elif len(self.text) > self.maximum:
            sys.exit(f"entry is {len(self.text)} chars, over {self.maximum}; aborting")
        elif "\n" in self.text or "\r" in self.text:
            sys.exit("entry must be a single line; aborting")
        elif not self.text.strip():
            sys.exit("entry is only whitespace; aborting")

    def publish(self):
        self.validate()
        # Honour the harness override when present; otherwise use /output.
        target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        is_new = not os.path.isdir(target_dir)
        os.makedirs(target_dir, exist_ok=True)
        if is_new:
            os.chmod(target_dir, 0o755)
        target = os.path.join(target_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as out:
            out.write(self.text)
            out.write("\n")
        os.chmod(target, 0o644)


PocketTreasure(ENTRY, MAXIMUM).publish()
