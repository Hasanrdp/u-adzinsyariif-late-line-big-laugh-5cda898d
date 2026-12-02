#!/usr/bin/env python3
"""Late Line, Big Laugh - entry program.

Writes one short excuse for being late to work to /output/entry.txt.

The entry is a single fixed line, chosen after pairwise pre-judging
against the other candidate lines with the brief from the kit's
competition.yaml. The program is fully deterministic: it writes the
same bytes on every run, and it checks those bytes against a pinned
SHA-256 digest and byte count before writing anything, so a changed
line can never slip through silently.
"""

import hashlib
import os
import sys

ENTRY = "Sorry I'm late \u2014 the bus came early, so I let it go and waited for the late one out of loyalty."

EXPECTED_CHARS = 95
EXPECTED_BYTES = 97
EXPECTED_SHA256 = "f9474631b76f8e8668f9c1c96159004c6fc5d5c8d9cadb1e47b099d4a73c7727"


def check(text):
    """Gate the line the way the sealed scorer does, then pin it."""
    if not 1 <= len(text) <= 140:
        return "entry is %d characters, must be 1-140" % len(text)
    if text.strip() == "":
        return "entry is only whitespace"
    data = text.encode("utf-8")
    if len(text) != EXPECTED_CHARS:
        return "entry is %d characters, expected %d" % (len(text), EXPECTED_CHARS)
    if len(data) != EXPECTED_BYTES:
        return "entry is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return "entry sha256 mismatch: got %s" % digest
    return None


def main():
    problem = check(ENTRY)
    if problem is not None:
        print("entry failed its checks: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    print("wrote %s: %d bytes, %d chars, sha256 %s"
          % (path, EXPECTED_BYTES, EXPECTED_CHARS, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
