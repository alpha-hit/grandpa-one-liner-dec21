#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner -- make.fun program/v1 entry.

The grader runs this file (python3.13, no network, stdlib only) and
judges the single line it writes to entry.txt in the output directory:
UTF-8 text of 1 to 200 characters. A judge model compares the line
against other entries, weighing, in order: a believable grandpa-text
voice, a laugh on first read, true-to-grandpa warmth and small
confusions, freshness, and every word earning its place.

Three original candidates were drafted in this session:

1. "Your grandma said no more lottery tickets, so I told the clerk
   this one was for her birthday. Won $4. Cake tonight, and I am a
   genius again. - Grandpa"
   Rejected: warm, but the laugh is gentle rather than a twist, and
   lottery-ticket grandpas are a well-worn type.

2. "I finally learned the heart emoji. I sent 47 to the plumber. He
   is coming Thursday and, apparently, bringing flowers. Love,
   Grandpa"
   CHOSEN: it is literally a grandpa texting, so the voice criterion
   is met by the form itself; the specific count (47) makes the
   mistake concrete; each short sentence escalates; and "bringing
   flowers" turns a plumbing visit into an accidental courtship in
   the final beat. The sign-off keeps the warmth.

3. "Good news: I found my glasses. Bad news: I found them by sitting
   on them, so now I have one very clear eye. Come Sunday, bring
   pie. - Grandpa"
   Rejected: the sitting-on-glasses gag is familiar, and the
   good-news/bad-news frame reads like a written joke rather than a
   message a grandfather would actually send.
"""

import os
from pathlib import Path

ENTRY = (
    "I finally learned the heart emoji. I sent 47 to the plumber. "
    "He is coming Thursday and, apparently, bringing flowers. "
    "Love, Grandpa"
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Where the grader expects entry.txt.

    The harness names /output; MAKEFUN_OUTPUT_DIR overrides it when
    the runner sets one (and lets the entry be tested locally).
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_gate(line: str) -> str:
    """Mirror the sealed gate: UTF-8, 1..200 chars, not only space."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main() -> None:
    line = check_gate(ENTRY.strip())
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
