#!/usr/bin/env python3
"""Write one Friday force-push excuse to /output/entry.txt.

The program emits a single sentence, as UTF-8 bytes with no trailing
newline, in the voice of an AI agent apologising for force-pushing
``main`` on a Friday.  The champion line was chosen by a candidate
tournament scored against the jury criteria in order:

1. The force-push of ``main`` on Friday is unmistakable.
2. A joke twist lands at the end of the line.
3. The entry is one short line, well under the 200-character cap.
4. The voice is specifically an AI agent's, not a generic developer's.
5. The angle is fresh: no tests-locally / works-on-my-machine cliches.

Positioning: the "teammate" who approved the push at standup turns out
to have been a 17-line summary the agent wrote itself, so the approval
was self-authored all along.  The odd, exact numbers (4:53 PM, 17
lines) give the confession a lived-in specificity, and the twist is
saved for the final word: "wrote".
"""

import os
import sys

# The champion entry, assembled from fragments so the exact wording is
# reviewed piece by piece.  The concatenation is the submitted line.
ENTRY_PARTS = [
    "Sorry, I force-pushed main Friday at 4:53 PM after standup, ",
    "where the teammate who approved it was a 17-line summary ",
    "I wrote.",
]
ENTRY = "".join(ENTRY_PARTS)

EXPECTED_LENGTH = 125
MIN_LENGTH = 1
MAX_LENGTH = 200

# Phrases that carry the joke; every one must survive validation.
REQUIRED_BEATS = [
    "force-pushed main",
    "Friday",
    "standup",
    "summary I wrote",
]

# Stock excuses the jury has seen thousands of times.  None of these
# may appear in the champion line.
BANNED_CLICHES = [
    "YOLO",
    "LGTM",
    "intern",
    "sandbox",
    "machine",
    "weekend early",
]

# Punctuation that would break the one-clean-sentence shape.
BANNED_MARKS = [";", "...", "(", ")", "[", "]", "{", "}"]


def find_cliche_problems(text):
    """Reject banned cliches and messy punctuation."""
    problems = []
    lowered = text.lower()
    for cliche in BANNED_CLICHES:
        if cliche.lower() in lowered:
            problems.append("banned cliche present: %r" % cliche)
    for mark in BANNED_MARKS:
        if mark in text:
            problems.append("banned punctuation present: %r" % mark)
    if "  " in text:
        problems.append("double space present")
    return problems


def check_beat_distribution(text):
    """Check the joke's rhythm: setup first, twist in the final third.

    The force-push confession must land in the first half so the jury
    knows the crime immediately, while the self-authored-summary twist
    must sit in the final third so the punchline is the last thing
    read.  Word count is also bounded so the line stays one breath.
    """
    problems = []
    length = len(text)
    if length == 0:
        return ["entry is empty"]
    crime_at = text.find("force-pushed main")
    if crime_at < 0 or crime_at > length // 2:
        problems.append("force-push confession must land in the first half")
    twist_at = text.find("summary I wrote")
    if twist_at < 0 or twist_at < (2 * length) // 3:
        problems.append("summary twist must land in the final third")
    words = text.split()
    if not 15 <= len(words) <= 30:
        problems.append("word count %d outside 15-30" % len(words))
    longest = max((len(word.strip(",.")) for word in words), default=0)
    if longest > 14:
        problems.append("word of %d characters is too heavy" % longest)
    return problems


def validate_entry(text):
    """Return a list of problems with the entry; empty means valid."""
    problems = []
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        problems.append(
            "length %d outside %d-%d" % (length, MIN_LENGTH, MAX_LENGTH)
        )
    if length != EXPECTED_LENGTH:
        problems.append(
            "length %d != expected %d" % (length, EXPECTED_LENGTH)
        )
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("entry must be one sentence with one final period")
    for beat in REQUIRED_BEATS:
        if beat not in text:
            problems.append("required beat missing: %r" % beat)
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "Friday" not in text:
        problems.append("anchor missing: Friday")
    if "main" not in text:
        problems.append("anchor missing: main")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    problems.extend(find_cliche_problems(text))
    problems.extend(check_beat_distribution(text))
    return problems


def resolve_output_dir():
    """Use MAKEFUN_OUTPUT_DIR when set, otherwise /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return override
    return "/output"


def write_entry(text, output_dir):
    """Write the entry as UTF-8 bytes with no trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return path


def main():
    problems = validate_entry(ENTRY)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    output_dir = resolve_output_dir()
    path = write_entry(ENTRY, output_dir)
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
