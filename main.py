#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - make.fun entry.

Writes one line to /output/entry.txt. The fridge writes the profile
the way a dating app would, except every claim is evidence from its
own shelves: the spinach that never lasts, the takeout that always
wins, and the old container that is treated like an ex.
"""
import os

LINE = (
    "Swipe right if you can outlast his spinach: I'm his fridge, and "
    "he ghosts groceries, dates takeout nightly, and keeps a 2023 "
    "mystery Tupperware like an ex he can't delete."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
