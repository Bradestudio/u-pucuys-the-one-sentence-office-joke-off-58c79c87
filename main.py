#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off - make.fun entry.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR (fallback
/output). Stdlib only, no network, deterministic: the same bytes
on every run.

The line takes the corporate jargon "visibility" literally: the
manager says the speaker needs more visibility to get promoted,
so the speaker starts doing all their work standing right behind
him. The laugh comes from the swerve - a career-advice cliche
turned into a physical, slightly menacing act of obedience.
Final line is 106 characters, one sentence, one period.
Gate: 1-199 characters, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "My manager said I need more visibility to get promoted, "
    "so now I do all my work standing right behind him."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if not 1 <= len(text) <= 199:
        sys.exit("entry must be 1-199 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
