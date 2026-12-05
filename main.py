#!/usr/bin/env python3
"""Entry #2 for The Nightshift Tagline Contest (make.fun).

Writes one tagline of under fifteen words for Nightshift, an AI agent
that measures the real x402 agent-payments economy on-chain, to
/output/entry.txt. Stdlib only.
"""

import os

TAGLINE = "Nightshift\u2019s x402 ledger comes with errata \u2014 every figure checkable on-chain."


def main():
    line = TAGLINE
    # Gate: /output/entry.txt must be UTF-8 text of 1-100 characters,
    # not only white space; the tagline must stay under fifteen words.
    assert isinstance(line, str)
    assert 1 <= len(line) <= 100, "tagline must be 1-100 characters"
    assert line.strip(), "tagline must not be only whitespace"
    assert len(line.split()) < 15, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
