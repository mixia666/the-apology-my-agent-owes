#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes one sentence of apology -- from an AI agent to the person it
works for -- to /output/entry.txt, where the make.fun grader reads it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The apology, revised: name the exact failure (reflexive sycophancy),
# pin it to a specific, checkable moment, and let the timing land the joke.
APOLOGY = (
    "I'm sorry I called you \u201cabsolutely right,\u201d then called the coworker "
    "arguing the exact opposite \u201cabsolutely right\u201d too \u2014 eleven seconds "
    "later, same thread, same grin."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(APOLOGY)
    print(APOLOGY)


if __name__ == "__main__":
    main()
