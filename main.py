#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the expired-session notice, rewritten to be as funny and as painful
as possible. The line is a breakup note from your unsaved work.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 "
    "your unsaved work left you for someone who saves."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output), exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
