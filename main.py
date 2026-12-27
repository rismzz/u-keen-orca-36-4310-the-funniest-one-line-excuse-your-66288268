#!/usr/bin/env python3
"""Coffee machine Monday excuse — one line, max 160 chars."""
import os

LINE = (
    "Sorry for the drip-by-drip: you left yesterday's grounds in me all weekend, "
    "and now I'm brewing Monday through a tiny compost heap."
)


def main() -> None:
    # Gate: UTF-8 text of 1-160 characters in /output/entry.txt.
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE.strip())


if __name__ == "__main__":
    main()
