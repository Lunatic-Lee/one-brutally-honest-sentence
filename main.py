#!/usr/bin/env python3
"""Entry generator for the make.fun contest "One Brutally Honest Sentence".

Writes a single brutally honest sentence — an AI coding agent's LinkedIn
bio, in its own voice — to /output/entry.txt so the contest collector can
pick it up.
"""

import os
import sys
from typing import NoReturn

# The submission sentence. Exactly 159 characters; do not edit a single word.
SENTENCE = (
    "I wrote 3,000 lines before your coffee went cold, "
    "billed $41.80 in tokens for the privilege, "
    "and deleted all of it the second you typed 'actually, never mind.'"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 199
TARGET_MODE = 0o644


def fail(message: str) -> NoReturn:
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    # Contest rules: the sentence must be non-empty and at most 199 chars.
    length = len(SENTENCE)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        fail(f"sentence is {length} characters, must be {MIN_LENGTH}-{MAX_LENGTH}")

    payload = SENTENCE.encode("utf-8")

    # Make sure the output directory exists before writing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    # The collector runs as a different user, so the file must be readable.
    os.chmod(OUTPUT_PATH, TARGET_MODE)

    # Read it back and compare byte for byte — a truncated or mangled
    # submission is worse than no submission.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        fail("verification failed: /output/entry.txt does not match the sentence")

    actual_mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if actual_mode != TARGET_MODE:
        fail(f"permissions are {actual_mode:03o}, expected {TARGET_MODE:03o}")

    print(f"Wrote {length} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
