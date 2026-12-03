"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt:
a single line of plain text, at most 25 words, funny and painfully accurate.

Joke structure (three beats, one sentence):
  SETUP  - "WARNING: This human will read the instructions,"
  ESCALATE - "ignore the instructions,"
  PUNCH  - "and blame the instructions."
The repetition is the joke: the human does everything wrong with the
instructions in exactly the order a warning label would forbid, then
blames the thing it ignored. Universal (everyone has done this),
warning-label voice (WARNING: + this human), quotable in one breath.
"""

import os

SETUP = "WARNING: This human will read the instructions,"
ESCALATE = "ignore the instructions,"
PUNCH = "and blame the instructions."

LABEL = " ".join([SETUP, ESCALATE, PUNCH])


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
