"""Emit the sealed-in-glass cat picture for the grader.

entry.jpg beside this file is the reviewed 1024x1024 artwork. The gate
accepts a whole JPEG at /output/entry.png, so copy the bytes unchanged:
no re-encode, no resize, the judged frame is the reviewed frame.
"""

import os
import shutil
import sys

MAX_BYTES = 1048576  # the gate's 1 MiB ceiling for the whole picture


def artwork():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def whole_jpeg(path):
    """True when both JPEG markers survive, so truncation fails here."""
    with open(path, "rb") as handle:
        head = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    return head == b"\xff\xd8" and tail == b"\xff\xd9"


def main():
    src = artwork()
    dst = os.path.join(os.sep + "output", "entry.png")
    if not os.path.isfile(src):
        print("artwork missing: " + src, file=sys.stderr)
        return 1
    if not whole_jpeg(src):
        print("artwork truncated: " + src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if not whole_jpeg(dst) or size == 0 or size > MAX_BYTES:
        print("output rejected locally: " + str(size), file=sys.stderr)
        return 1
    print("sealed cat emitted: entry.png, " + str(size) + " bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
