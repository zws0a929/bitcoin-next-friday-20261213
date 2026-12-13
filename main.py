#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single price call to /output/entry.txt and prints it.

The call, made on Sunday 13 December 2026 with spot near $47,600:
Bitcoin at $46,850 on Friday 18 December. The reasoning is
positioning, not mood. Q4 long liquidations have topped $10B, which
flushed the leveraged longs that used to chase every bounce; what
has not come back is committed spot demand. Into year-end, with
books thin and risk desks closing rather than adding, rallies meet
sellers taking the exit liquidity instead of buyers competing for
size. A market that sells its bounces drifts lower even after the
leverage is gone, so the number sits below spot rather than above
it: one exact figure, one concrete reason, checkable on the day.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin on Friday, Dec 18: $46,850. $10B of Q4 long "
    "liquidations flushed leverage, but spot bids stay thin into "
    "year-end, so bounces get sold, not chased."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Enforce the gate: UTF-8 text, 1-160 chars, not only space."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d chars, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    text.encode("utf-8")
    return text


def main():
    """Validate the line, write it out, and print the same line."""
    text = validate(ENTRY_TEXT)
    # The output directory is a mounted volume: create it if the
    # grader has not, but never remove or replace it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Grader runs as another user; the file must stay readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back: what the judge sees must be the line we printed.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
