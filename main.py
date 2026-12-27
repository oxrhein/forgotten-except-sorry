"""Sorry I'm Late: one-line excuse for a late reply, 160 chars or fewer.

The joke: the reply was not ignored -- it was read at 9:12 and answered
perfectly in the shower, the one place nobody can type. By 9:20 every
word of that perfect reply had evaporated except the apology itself.
Specific times, a lightly plausible scene, no dead phone, and the
twist lands on the very last word.
"""

import os
from pathlib import Path

# The entry line, split at the beats of the joke: read it, answer it
# where answers are useless, then lose it all but one word.
SETUP = "Sorry, I read this at 9:12,"
SCENE = "composed a perfect reply in the shower,"  # where nobody can type
TWIST = "and by 9:20 I'd forgotten every word except 'sorry'."

ENTRY = f"{SETUP} {SCENE} {TWIST}"


def check(line: str) -> str:
    """Guard the gate rules: one line, non-empty, at most 160 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 160, f"entry is {len(line)} characters, cap is 160"
    assert "http" not in line and "@" not in line, "no links or handles"
    return line


def main() -> None:
    line = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
