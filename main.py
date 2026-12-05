"""The Router's Alibi — entry 3.

Writes the router's one-line excuse to /output/entry.txt, where the
gate checks it is UTF-8 text of 1 to 140 characters and the judge
compares it two at a time against the published brief.
"""

import os

LINE = "Sorry — I'm just the substitute router. The real one called in sick and left no lesson plan, so I dropped your call and marked you absent."

# Fail loudly in development if the line ever drifts outside the gate.
assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
