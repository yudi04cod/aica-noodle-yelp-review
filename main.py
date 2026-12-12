#!/usr/bin/env python3
"""One-line Yelp review, spoken by a pack of instant noodles."""

from pathlib import Path

LINE = (
    "★★☆☆☆ At 2am she pinned her hair up with my chopsticks, took a steam "
    "facial off my broth, ate me over the sink in yesterday's jeans — and "
    "I'm the one they call instant."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> str:
    """Return the line unchanged if it obeys the one-line, 199-char rules."""
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 0 < len(line) <= 199, (
        f"entry is {len(line)} characters, outside the 1-199 limit"
    )
    return line


def main() -> None:
    line = validate_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
