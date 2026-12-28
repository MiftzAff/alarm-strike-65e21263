"""Your Alarm Clock Went on Strike — One-Sentence Excuse.

The excuse is built from three beats, in the order a blind judge
reads them. First, the strike act itself, confessed up front so
there is no doubt what happened this morning: the clock did not
go off, and it meant not to. Second, the grievance that justifies it — not the
early shift, not the slap, not the cat, but defamation. Every
late morning, its owner tells the boss the alarm never went off:
the classic lie, told about a witness who cannot testify, by the
one person who slept through the ringing and knows it. Third, the verdict, withheld until
the final word. A reputation the clock was never allowed to keep
is finally, bitterly, lived up to — the offence it was accused
of all along, committed at last for real. The twist is
self-fulfilling, and it completes exactly on "reputation."

That structure is why the line carries no snooze button, no slap,
no cat, and no dead battery: those are the premises the rest of
the field stands on, while a clock striking over its good name
needs only one concrete detail — the boss, and being late.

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
    "I didn't go off because every late morning you tell your boss "
    "I never do — so today I finally lived up to my reputation."
)


def validated_line() -> str:
    """Return the excuse after checking caps and all three beats.

    Beat one is the strike act up front — the clock did not go
    off, and says so. Beat two is the false accusation in the
    middle — late mornings, the boss, the lie that it never
    does. Beat three is the reputation handed back at the end.
    All three are checked so an edit cannot quietly blunt any
    end of the sentence or drop the grievance that earns it.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert line.startswith("I didn't go off because"), "the strike act must open the excuse"
    assert "you tell your boss I never do" in line, "the lie must be named"
    assert line.endswith("my reputation."), "the reputation verdict must close the line"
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
