#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe."""
import os
from pathlib import Path

LINE = (
    "Toasted bun, smashed beef, American cheese, diced onion, pickles, "
    "ketchup, mustard: wrap it, wait two minutes, eat like it's 1975."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
