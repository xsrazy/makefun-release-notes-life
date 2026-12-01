"""Release Notes From Real Life - make.fun bounty
u-mgwals-release-notes-from-real-life-d5b2f040.

Writes a single brutally honest changelog line, 160 characters at most,
for an everyday habit / minor life bug to /output/entry.txt.

The line was chosen after a head-to-head comparison of six original
candidates against the judge's brief (changelog/release-note format,
plainly about one concrete habit, wit, specificity, punch). The winner
takes the 3 a.m. wake-up and "fixes" it by moving it 17 minutes later,
then closes the ticket as working as intended.

Candidates (all 160 characters or fewer):

1. "v0.0.1: Gym membership auto-renewed for year three. Zero workouts
   logged. No fix planned." (89 chars)
2. "Fixed: the 3 a.m. wake-up now arrives at 3:17 a.m. instead.
   Closed as working as intended." (90 chars) -- WINNER
3. "Known issue: I tell the alarm 'five more minutes', then
   renegotiate a second mortgage on sleep." (95 chars)
4. "v2.0: Started meal-prepping on Sundays. By Wednesday the fridge
   is a museum of good intentions." (95 chars)
5. "Deprecated: 'I'll reply later.' Every message now auto-expires
   unread after 48 hours." (85 chars)
6. "Patch notes: the chair officially retired as furniture. It now
   holds clothes and one (1) dream." (95 chars)

Why the winner wins the comparison:

* Changelog-native voice: it opens with "Fixed:" and closes with
  "Closed as working as intended." -- the exact vocabulary of a real
  release note, so the format itself is part of the joke.
* Specificity: the exact time 3:17 a.m. is a concrete detail no other
  candidate has; the "fix" is measurable and absurdly small.
* Punch: the reversal lands in one breath -- the bug was not fixed,
  it was rescheduled by 17 minutes, and the ticket is closed anyway.
  That is the brutally honest shape the brief rewards.
* Plainly about the habit: the whole line is the wake-up, nothing
  drifts off it.

Why the others lose head-to-head:

* (1) Gym membership and (6) the chair are both habits the brief
  itself names as examples, so a judge has already seen their shape;
  they lose on freshness even though both are clean lines.
* (3) "Second mortgage on sleep" is a good metaphor, but the payoff
  is a metaphor rather than a reversal, and the line is wordier for
  the same laugh.
* (4) "Museum of good intentions" is the prettiest image of the six,
  but its punch is descriptive, not a twist; it tells you the habit
  failed without the changelog sting of closing the ticket anyway.
* (5) "Deprecated: 'I'll reply later.'" is the closest runner-up --
  a great changelog verb and a specific 48-hour detail -- but
  "auto-expires unread" is a muddier image than a wake-up moved to
  3:17, and its payoff needs a beat longer to land.

Usage: python3 main.py

Revision (coordinator, 1 Des 22:3x WIB): the first draft's validator
accepted a line with an embedded newline, which would break the
bounty's "single line" gate even while passing the length check.
validate_line now rejects any "\n" or "\r" anywhere in the line, not
just at the end, so only a true one-liner can reach /output/entry.txt.
The entry line itself is unchanged.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Fixed: the 3 a.m. wake-up now arrives at 3:17 a.m. instead. "
    "Closed as working as intended."
)

# Default is the bounty gate path; ENTRY_OUTPUT_PATH only exists so the
# entry can be run and checked locally without touching /output.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_line(line: str) -> str:
    """Check one candidate line against the bounty gate and return it.

    Raises ValueError when the line is empty, only whitespace, longer
    than 160 characters, contains an embedded newline (the entry must
    be a single line), or ends with a newline (the entry must have
    no trailing newline).
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.endswith("\n") or line.endswith("\r"):
        raise ValueError("entry must not end with a newline")
    return line


def main() -> None:
    line = validate_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated line (no trailing newline, no encoding surprise).
    if OUTPUT_PATH.read_text(encoding="utf-8") != line:
        raise ValueError("written entry does not match the validated line")


if __name__ == "__main__":
    main()
