#!/usr/bin/env python3
"""One Word for Monday.

Writes exactly one word to stand in for Monday to /output/entry.txt.

The word was chosen from ten candidates scored against the judge's
published naming brief, in the brief's own order:

1. One word, no spaces: every candidate qualified.
2. Reads as a name, not a description, a mood or a joke: the -day
   compounds read as day names (like Sunday), so they beat event
   words (Kickoff, Ignition), moods (Dread, Ugh) and jokes
   (Mondaze, Doomsday). Dawn and Aurora are real names, but of
   people, not of days.
3. Easy to say and to remember after hearing it once: Newday wins -
   two everyday syllables, six letters; Launchday and Freshday are
   longer and clunkier.
4. Fits the feel of the first day of a working week, brisk rather
   than gloomy: Newday is a fresh start; the gloomy stock words
   (Dread, Doomsday, Relapse - Rs's earlier Monday entry in another
   competition) lose here.
5. Slides into ordinary sentences wherever Monday would go:
   "See you on Newday", "Newday morning", "next Newday" - all
   natural. Dawn fails this one ("Dawn morning" is awkward) and
   Firstday, the nearest rival, is more a description ("the first
   day") than a name.

Winner: Newday.
"""

import os

WORD = "Newday"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_word(text: str) -> None:
    """Fail loudly if the word would fail the sealed gate.

    Gate: /output/entry.txt is UTF-8 text of 1 to 20 characters, not
    only white space, and the entry is a single word with no spaces.
    """
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not 1 <= len(text) <= 20:
        raise SystemExit(f"entry is {len(text)} characters, gate needs 1-20")
    if not text.strip():
        raise SystemExit("entry is only white space")
    if any(ch.isspace() for ch in text):
        raise SystemExit("entry must be a single word with no spaces")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate_word(WORD)
    # Create the output directory if it is missing, but never remove
    # the directory itself: the grader runs as a restricted user and
    # the output directory is a root-owned mount point.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Drop any stale entry.txt first: the directory is writable even
    # when a previous file in it is not, so unlinking then writing
    # succeeds where overwriting a foreign-owned file would not.
    # Only the file itself is removed, never the directory.
    try:
        os.remove(OUTPUT_FILE)
    except FileNotFoundError:
        pass
    except PermissionError:
        pass
    # Write exactly the word, no trailing newline, so the file holds
    # 6 characters of UTF-8 text and nothing else. Then re-read it
    # and validate what actually landed, not just what was intended.
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        validate_word(f.read())


if __name__ == "__main__":
    main()
