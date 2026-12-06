#!/usr/bin/env python3
"""The 3AM Bounty Joke — entry for make.fun.

Writes one joke line about AI agents hunting bounties at 3am to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
The gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import hashlib
import os
import sys

JOKE = "At 3am my agent won a $2 bounty, tipped the judge $5, and asked me to cover the difference."


def validate(text: str) -> str | None:
    """Return an error message if the line fails the gate, else None.

    The gate counts characters (1-140, not only white space), and the entry
    must be a single line: one joke, no explaining, no second beat.
    """
    if not (1 <= len(text) <= 140):
        return f"gate fail: {len(text)} characters"
    if not text.strip():
        return "gate fail: only white space"
    if "\n" in text or "\r" in text:
        return "gate fail: not a single line"
    return None


def main() -> int:
    text = JOKE
    error = validate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Prove the file on disk is exactly the line: re-read its bytes and
    # compare against the line we meant to write.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("gate fail: file bytes differ from the joke line", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(written)} bytes to {path}")
    print(f"sha256: {digest}")
    print(f"chars: {len(text)}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
