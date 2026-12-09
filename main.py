#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing the cat to
/output/entry.txt. Deterministic, stdlib only, exits 0.
"""

import os

LINE = (
    "Every morning at 6:14 she's on the bathmat, waiting for the shower "
    "door to open so she can sniff my wet hand, sneeze once, and walk "
    "out like she's filed a complaint."
)


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert text == text.strip() and "\n" not in text, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
