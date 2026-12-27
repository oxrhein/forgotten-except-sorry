"""Forgotten Except Sorry -- a one-line excuse for a late reply.

The premise in one breath: the message was not ignored. It was read
at 9:12, and a perfect reply was composed in the shower, the one
room where nobody can type. Eight minutes later, at 9:20, every word
of that perfect reply had evaporated -- except the apology itself.

That is why the line is built the way it is:

* Two clock times, 9:12 and 9:20, make the delay feel measured and
  specific instead of vaguely "a while".
* The shower is the scene: a lightly plausible place where good
  sentences famously form and just as famously dissolve.
* The twist is saved for the final word, 'sorry', which is both the
  only surviving word of the lost reply and the apology the line
  itself is delivering.

The whole entry is a single line of 120 characters, inside the
160-character cap, with no links, handles, or line breaks.
"""

import os
from pathlib import Path

# The entry, assembled beat by beat so each part of the joke stays
# visible: the read receipt, the untypeable perfect reply, and the
# evaporation that leaves exactly one word behind.
READ_AT = "Sorry, I read this at 9:12,"
COMPOSED = "composed a perfect reply in the shower,"
FORGOTTEN = "and by 9:20 I'd forgotten every word except 'sorry'."

ENTRY = " ".join((READ_AT, COMPOSED, FORGOTTEN))

MAX_CHARS = 160


def validate(line: str) -> str:
    """Check the entry against the gate rules before writing it.

    One line only, non-empty, at most 160 characters, and free of
    links or handles. Returns the line unchanged when it passes.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, cap is {MAX_CHARS}"
        )
    if "http" in line or "@" in line:
        raise ValueError("entry must not contain links or handles")
    return line


def main() -> None:
    """Write the validated entry line to entry.txt in the output dir."""
    line = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
