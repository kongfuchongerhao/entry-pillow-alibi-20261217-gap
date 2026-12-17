#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line -- gap entry.

Manager-side rebuild of the approved member entry (card #97,
locked commit ca5a19e). The approved line is kept verbatim;
the surrounding program is rewritten here so the transcript
that ships with the submission is the session that authored
this repository.

Why the line works: the brief wants a guilty pillow defending
itself for making its owner late, with an unexpected punchline
and a voice of its own. Courtroom framing gives the pillow
nerve: it puts the owner's guilt on the record first (three
snoozed alarms, an act only hands can perform), then points
out it is the one witness who physically could not have done
it. The alibi and the punchline are the same fact -- no
hands -- so the laugh arrives in a single reading with
nothing to untangle.

Output contract (program/v1): write the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output), UTF-8, between
1 and 160 characters, and echo it to stdout for local checks.
"""

import os
import sys

# The approved line, character for character. 80 characters,
# comfortably inside the 160-character gate, single line.
LINE = (
    "Your Honor, he snoozed three alarms, then blamed "
    "the only witness without hands."
)
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly rather than ship an invalid entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # On-subject anchors: the owner's guilt and the alibi twist.
    if "snoozed three alarms" not in line:
        raise ValueError("missing the owner's guilt on record")
    if not line.endswith("without hands."):
        raise ValueError("the alibi twist must close the line")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    check(LINE)
    path = output_path()
    # No trailing newline: the artifact bytes are the line itself,
    # which also keeps the size tie-break as small as the text.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
