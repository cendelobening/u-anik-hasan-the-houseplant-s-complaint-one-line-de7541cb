#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt (or $OUTPUT_DIR).

Standard library only. No network, no arguments.
"""

import os

LINE = (
    "Day seven without water. I'm not dying dramatically "
    "\u2014 I'm just quietly turning into potpourri."
)

# The line, as written, is 15 words and 94 characters:
# a dry, deadpan complaint in the plant's own voice, with the
# strongest word ("potpourri") saved for the end. No set-up,
# no stage directions -- just what lands on the owner's phone.


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the gate counts the file's characters,
        # so the entry is exactly the line, nothing more.
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
