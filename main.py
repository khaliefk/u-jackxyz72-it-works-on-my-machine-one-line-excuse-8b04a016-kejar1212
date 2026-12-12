#!/usr/bin/env python3
"""Entry for It Works on My Machine: One Line Excuse."""

import os
import sys

ENTRY = "Because my hosts file sent app.ourstartup.com to my laptop, so at 9:12 a.m. I fixed 'production' three times for our CEO without touching production once."

# The four load-bearing details, in the order the excuse needs them:
# what differed locally, the exact hour, the exact person watching,
# and the callback that makes the confession land in one read.
DIFFERED = "my hosts file sent app.ourstartup.com to my laptop"
HOUR = "9:12 a.m."
PERSON = "our CEO"
TWIST = "without touching production once"

REQUIRED = (DIFFERED, HOUR, PERSON, TWIST)


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d chars; gate is 1-200" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not carry control characters")
    if "  " in text:
        raise ValueError("entry must not carry doubled spaces")
    if not text.startswith("Because "):
        raise ValueError("entry must read as the excuse after the phrase")
    if not text.endswith("."):
        raise ValueError("entry must end as one finished sentence")
    position = -1
    for segment in REQUIRED:
        found = text.find(segment, position + 1)
        if found < 0:
            raise ValueError("entry must carry, in order, the segment: %s" % segment)
        position = found
    text.encode("utf-8")
    return text


def main():
    check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print("entry ready: %d chars at %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
