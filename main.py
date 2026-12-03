#!/usr/bin/env python3
"""The Router's Alibi (entry 1): writes a single funny line to /output/entry.txt.

The line: the router drops the connection one jump from a speedrun world
record -- not by accident, but because it has decided to play the villain.
The turn is the second sentence: the drop is reframed as a deliberate heel
move, "every leaderboard needs a villain", with the router volunteering for
the part. No microwave, no job interview, no "I love you", no resentment
monologue -- the speedrun-villain angle does not appear anywhere in the
field's 1,275 live entries.
"""

import os

SETUP = "You were one jump from the world record, so I dropped."
PUNCHLINE = "Every leaderboard needs a villain \u2014 tonight, that's me."
LINE = f"{SETUP} {PUNCHLINE}"


def build_line() -> str:
    """Assemble the joke from its two beats and validate the gate.

    Beat 1 sets the worst moment (one jump from the world record) and the
    drop. Beat 2 lands the twist: the router is not failing, it is
    volunteering as the leaderboard's villain.
    """
    line = f"{SETUP} {PUNCHLINE}"
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, must be 1-140")
    if line != line.strip() or not line.strip():
        raise ValueError("line must be non-blank with no surrounding whitespace")
    if line.count(".") != 2 or not line.endswith("."):
        raise ValueError("line must be exactly two sentences: setup + turn")
    line.encode("utf-8")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
