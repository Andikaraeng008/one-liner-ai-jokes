#!/usr/bin/env python3
"""Viral AI One-Line Jokes — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "I asked my AI assistant to write me a joke, so it charged me for the punchline and called it a premium feature."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 111 chars, 1 line, byte-identical across runs.
