#!/usr/bin/env python3
"""Write one funny one-line excuse in the Wi-Fi/router's own voice."""

import os

LINE = (
    "I didn't drop you; I briefly unionized after you asked one "
    "router to serve 47 tabs, a 4K stream, and a fridge updating "
    "its firmware."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
