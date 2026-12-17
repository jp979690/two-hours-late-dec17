#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Two Hours Late, One Perfect Excuse."""
import os

TEXT = "Morning — my alarm and I had a two-hour disagreement and it won. I'm dressed, coffee in hand, arriving in 20 minutes, sorry."

assert len(TEXT) + 1 <= 170
assert len(TEXT.split()) <= 24


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
