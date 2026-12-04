#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (make.fun).

Writes a single roast sentence to /output/entry.txt. The line is fixed:
no randomness, no network, no clock, so two runs are byte-identical.
"""
import os

LINE = (
    "It spent a thousand tokens optimising the score, "
    "then forgot the joke had to be funny."
)


def main():
    # Gate self-check: the sealed scorer needs 1-200 UTF-8 chars,
    # not only whitespace. Fail loudly here rather than at grade time.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line breaks the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds exactly the line, 86 chars.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
