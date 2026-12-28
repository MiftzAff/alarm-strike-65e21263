"""Your Alarm Clock Went on Strike — One-Sentence Excuse.

The clock's grievance is not the early shift, the slap, or the cat.
It is defamation. Every late morning, its owner tells the boss the
alarm never went off — the classic lie, told about a witness who
cannot testify. So this morning the clock stops defending a
reputation it was never allowed to keep, and commits the offence
it has been accused of all along. The twist is self-fulfilling,
and it completes on the final word: reputation.

Writes exactly that one sentence, UTF-8 with a trailing newline,
to entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set). The line stays a single line of at
most 160 characters.
"""

import os
import sys

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "Every time you're late, you tell your boss I never went off "
    "— this morning I finally lived up to my reputation."
)


def validated_line() -> str:
    """Return the excuse after checking caps and both joke beats.

    Beat one is the false accusation up front — late, boss, never
    went off. Beat two is the reputation handed back at the end.
    Both are checked so an edit cannot quietly blunt either end
    of the sentence.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert line.startswith("Every time you're late"), "accusation must open"
    assert "your boss I never went off" in line, "the lie must be named"
    assert line.endswith("my reputation."), "reputation must close the line"
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-sentence excuse as UTF-8 and report success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
