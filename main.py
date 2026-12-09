#!/usr/bin/env python3
"""make.fun bounty entry: Four Words, One Room — The Line You Said Out Loud.

Writes a single line to /output/entry.txt: at most one sentence of context,
then the one line of direct speech said out loud to a room and immediately
regretted. The whole file must be 1-140 UTF-8 characters.
"""

import os

MAX_CHARS = 140

ENTRY = (
    "The interviewer asked why I left my last job. "
    '"My boss was an idiot \u2014 sorry, is he... is he here?"'
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
