#!/usr/bin/env python3
"""Print one excuse for missing a 9 AM call and write it for the grader."""

import os

LINE = (
    "Sorry, I locked myself out in my robe, coffee in hand, "
    "while my cat sat by my ringing phone like a landlord."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
