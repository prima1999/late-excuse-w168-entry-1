#!/usr/bin/env python3
"""One line out: the funniest excuse for being late, written to /output/entry.txt."""

import os

LINE = 'I got stuck behind a funeral procession for a stranger, and it felt rude to overtake the dead, so I followed him to the cemetery.'

OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(f"{LINE}\n")


if __name__ == "__main__":
    main()
