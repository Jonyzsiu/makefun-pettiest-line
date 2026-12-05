#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line about the pettiest thing a piece of software has ever
done to a person to /output/entry.txt. Pure standard library,
deterministic output, no network, no randomness, no time access.
The line is a fixed string.
"""

import os

LINE = (
    "The update waited until I hit Send on my two-hour email, then "
    "restarted my laptop and asked me to rate the experience."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
