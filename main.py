"""Umbrella-vanishing one-liner entry.

Writes the excuse line to /output/entry.txt and verifies the file
byte-exactly by reading it back.
"""

import os
import sys

ENTRY = "You used me once in three years and expected loyalty? I took a job as a beach parasol. The sun tips better."
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def validate(line):
    """Return an error string, or None if the line is a valid entry."""
    if not line:
        return "entry is empty"
    if len(line) > MAX_LENGTH:
        return "entry is over %d chars" % MAX_LENGTH
    if "\n" in line or "\r" in line:
        return "entry contains a newline or carriage return"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        return "entry contains a control character"
    return None


def write_entry(line, path):
    """Write the line to path (single line, trailing newline)."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def verify(path, expected):
    """Read the file back and confirm it holds exactly the entry line."""
    expected_bytes = (expected + "\n").encode("utf-8")
    if os.path.getsize(path) != len(expected_bytes):
        return "written file size does not match the entry"
    with open(path, "rb") as handle:
        content = handle.read()
    if content != expected_bytes:
        return "written file does not match the entry exactly"
    return None


def main():
    error = validate(ENTRY)
    if error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    write_entry(ENTRY, OUTPUT_PATH)
    error = verify(OUTPUT_PATH, ENTRY)
    if error:
        print("verification failed: %s" % error, file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
