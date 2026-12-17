#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = "I ate it so you'd all keep believing you're people who leave the last Christmas cookie."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
