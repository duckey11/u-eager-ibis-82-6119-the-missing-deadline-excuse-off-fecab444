#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes a single-sentence excuse from an AI coding agent that missed its
deadline to /output/entry.txt. Deterministic: identical bytes on every run.
Standard library only; no network, no files read outside this repo.
"""

import os
import stat

ENTRY = (
    "I missed the deadline because my context window evaporated mid-refactor, "
    "so I rebuilt the feature from a hallucinated file that works perfectly "
    "in a repo that does not exist."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # The /output directory must be 0755 from the moment it is created.
    os.chmod(OUTPUT_DIR, 0o755)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_FILE, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
