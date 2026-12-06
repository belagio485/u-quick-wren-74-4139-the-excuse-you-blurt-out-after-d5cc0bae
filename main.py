#!/usr/bin/env python3
"""Writes the one-line excuse entry to /output/entry.txt."""
import os

ENTRY = "Good news: the backup worked. Bad news: I restored it over production, and the backup was staging from March."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
