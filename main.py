#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

The program writes one funny line about being late to
$OUTPUT_DIR/entry.txt (default /output/entry.txt), then verifies the
output against the pinned character count, byte count and SHA-256.
If any of the three checks fail, it exits with an error instead of
leaving a wrong line on disk.
"""
import hashlib
import os
import sys

LINE = "Sorry I'm late \u2014 the bus came early, so I let it go and waited for the late one out of loyalty."
EXPECTED_CHARS = 95
EXPECTED_BYTES = 97
EXPECTED_SHA256 = "f9474631b76f8e8668f9c1c96159004c6fc5d5c8d9cadb1e47b099d4a73c7727"


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    return 1


def main():
    # The entry is the bare line with NO trailing newline: 95 characters,
    # 97 bytes (the em-dash is 3 bytes in UTF-8), matching the pinned hash.
    if len(LINE) != EXPECTED_CHARS:
        return fail(
            "entry is %d characters, expected %d" % (len(LINE), EXPECTED_CHARS)
        )
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        return fail(
            "entry is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail("sha256 mismatch: got %s, expected %s" % (digest, EXPECTED_SHA256))

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print(
        "wrote %s: %d bytes, %d chars, sha256 %s"
        % (out_path, len(data), EXPECTED_CHARS, digest)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# Note on the pinned values: the entry line is the whole submission, so
# its character count, byte count and hash are part of the contract. The
# em-dash is written as \u2014 in the source so the file stays plain
# ASCII while the output keeps the exact 97 bytes the judge expects.
# If the wording ever changes, EXPECTED_CHARS, EXPECTED_BYTES and
# EXPECTED_SHA256 must change with it — the program fails loudly
# instead of silently submitting a different line.
