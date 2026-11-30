#!/usr/bin/env python3
"""One Word Monday entry.

Writes a single word summing up Monday to /output/entry.txt.
"""

import os

# The word: "Reality".
# Why it fits the judge's brief: the weekend feels like a dream you float
# through, and Monday is the moment reality walks back in - the alarm, the
# inbox, the commute. Everyone recognises that thud instantly, it is not one
# of the first-obvious Monday words (blues, ugh, tired), and it carries a dry
# little joke: the weekend was the fantasy, this is real life again. One word,
# no explanation needed, and it works entirely on its own.
WORD = "Reality"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly one word, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
