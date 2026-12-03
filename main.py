#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes a single brutally honest line to /output/entry.txt (or the
directory named by the MAKEFUN_OUTPUT environment variable).
Deterministic: the same bytes on every run.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space, and a single sentence.
"""

import os
import sys

ENTRY = (
    "People don't check their phone because something happened; "
    "they check it because nothing did."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Guard: the entry must pass the competition gate and be one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminal period, no other sentence-enders.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if any(ch in text for ch in "!?"):
        raise ValueError("entry must contain no '!' or '?' (one sentence only)")
    if text.count(";") > 1:
        raise ValueError("entry must contain at most one semicolon")
    if "\t" in text or "  " in text:
        raise ValueError("entry must contain no tabs or double spaces")
    if "..." in text:
        raise ValueError("entry must contain no ellipsis (one sentence only)")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
