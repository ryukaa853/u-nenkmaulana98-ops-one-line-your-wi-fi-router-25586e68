#!/usr/bin/env python3
"""One-line Wi-Fi router confession.

The joke: the router is not failing at the worst possible moment by
accident. After hundreds of movie nights spent carrying every device in
the house, it has a grudge and a motive — faking its death at the climax
is the one reliable way to get its owner down on their knees, begging it
to come back. Deadpan first-person confession, specific numbers up front,
power-reversal punchline last.
"""

import os

LINE = (
    "I fake dying at the climax every night because after 400 movie nights "
    "carrying 31 devices, it's the only time you kneel and beg me to come back."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
