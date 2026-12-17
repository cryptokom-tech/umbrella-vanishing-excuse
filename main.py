"""Umbrella Vanishing Excuse — make.fun entry.

The program holds one funny line — the excuse an umbrella gives
for vanishing in the rain, in the umbrella's own voice — checks
that it fits the competition gate, writes it to /output/entry.txt,
and reads the file back to confirm the write landed exactly.

Gate: UTF-8 text, a single line, 1 to 280 characters.
"""

import os
import sys

ENTRY = "You used me once in three years and expected loyalty? I took a job as a beach parasol. The sun tips better."
TARGET = "/output/entry.txt"
MAX_CHARS = 280


def line_is_valid(line):
    """One line, within the character limit, valid UTF-8, no trailing space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    if line != line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def save_entry(line):
    directory = os.path.dirname(TARGET)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def saved_entry_matches(line):
    with open(TARGET, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line + "\n":
        return False
    if saved.count("\n") != 1:
        return False
    return saved.rstrip("\n") == line


def main():
    if not line_is_valid(ENTRY):
        print("entry failed validation", file=sys.stderr)
        return 1
    save_entry(ENTRY)
    if not saved_entry_matches(ENTRY):
        print("written entry did not verify", file=sys.stderr)
        return 1
    print("entry written to " + TARGET)
    return 0


if __name__ == "__main__":
    sys.exit(main())
