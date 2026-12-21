#!/usr/bin/env python3
"""Write one line from a houseplant that has given up to /output/entry.txt."""

import sys
from pathlib import Path

LINE = (
    "The new plant got a name and a watering schedule; "
    "I get 'oh, you're still alive?' So no, I'm done leaning toward the light."
)


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
