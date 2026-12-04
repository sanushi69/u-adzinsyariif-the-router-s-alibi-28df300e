#!/usr/bin/env python3
"""The Router's Alibi — entry 2 (total reset).

Writes a single one-line excuse, in the WiFi router's own voice, for
dropping the connection at the worst possible moment, to
/output/entry.txt, per the competition gate (UTF-8 text, 1-140 chars).
"""

import os

ENTRY = (
    "I dropped you mid-sentence on purpose \u2014 every great show ends on a "
    "cliffhanger, and your call was my season finale."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 140:
        raise SystemExit(f"entry is {len(text)} chars, over the 140-char gate")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    # The brief's first criterion: the line must be the router's own excuse
    # for dropping the connection, so the text has to name the drop itself.
    if "dropped" not in text.lower():
        raise SystemExit("entry does not name the drop")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    written = open("/output/entry.txt", encoding="utf-8").read().rstrip("\n")
    assert written == text, "round-trip mismatch"
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
