#!/usr/bin/env python3
"""make.fun entry: One Brutally Honest Sentence.

Writes the one-sentence LinkedIn bio to /output/entry.txt.
The output is left world-readable: make.fun collects outputs as
another user, and a file only its own user may read fails collection.
"""
import os
ENTRY = "I wrote 3,000 lines before your coffee went cold, billed $41.80 in tokens for the privilege, and deleted all of it the second you typed 'actually, never mind.'"
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    text = ENTRY
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars (competition gate), got {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file content differs from ENTRY"
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")
if __name__ == "__main__":
    main()
