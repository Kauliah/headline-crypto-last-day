#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline to /output/entry.txt.

The headline is a fixed, self-contained string chosen from the real news of
Saturday 5 December 2026: Bitcoin fell to $41,541 — its lowest since
January/February 2024, down about 17% in 24 hours and about 30% from its
3 December high of $59,642 — after a 2 December joint US advisory warned
that frontier AI discoveries could threaten some cryptography, sparking
post-quantum fears. About $3.79 billion of leveraged positions were
liquidated in 24 hours across roughly 520,000 traders (CoinGlass).
Bitcoin launched in January 2009, so it was 17 years old on its last day.

No network, no input files, no randomness: the program is fully
deterministic and writes the same line every run.
"""

import os

HEADLINE = "BITCOIN, 17, DIES OF QUANTUM FEAR AT $41,541; 520,000 MOURNERS LIQUIDATED"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = HEADLINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("headline must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
