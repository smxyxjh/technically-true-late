"""Technically True: The Late Excuse Open entry.

Writes a one-line late excuse to /output/entry.txt. The excuse rests on
Newton's first law: a body at rest tends to stay at rest.
"""

import os

ENTRY = (
    "Sorry I'm late: a body at rest tends to stay at rest, "
    "and mine treated Newton's first law as a doctor's note."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
