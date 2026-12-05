#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline to /output/entry.txt.

No network, no input files, no randomness: the program is fully
deterministic and writes the same line every run.
"""

import os

#: The final headline, verbatim. A mock obituary lead for Bitcoin on its
#: last day, Saturday 5 December 2026, built from verified facts:
#:  * Bitcoin fell to $41,541 — its lowest since January/February 2024,
#:    down about 17% in 24 hours and about 30% in 45 hours from its
#:    3 December high of $59,642.
#:  * About $3.79 billion of leveraged positions were liquidated in
#:    24 hours across roughly 520,000 traders (CoinGlass).
#:  * A 2 December joint US advisory warned that frontier AI discoveries
#:    could threaten some cryptography, sparking post-quantum fears —
#:    the "quantum fear" that killed it.
#:  * Bitcoin launched in January 2009, so it was 17 years old.
#: Do not edit this string: the headline text is the entry itself.
FINAL_HEADLINE = "BITCOIN, 17, DIES OF QUANTUM FEAR AT $41,541; 520,000 MOURNERS LIQUIDATED"

OUTPUT_PATH = "/output/entry.txt"

MAX_HEADLINE_CHARS = 200


def validate_headline(text: str) -> str:
    """Self-check: the entry must be one line of 1-200 characters.

    Fails loudly (ValueError) on any violation so a bad headline can
    never be written silently.
    """
    text = text.strip()
    if not 1 <= len(text) <= MAX_HEADLINE_CHARS:
        raise ValueError(
            "headline must be 1-%d characters, got %d"
            % (MAX_HEADLINE_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    return text


def main() -> None:
    text = validate_headline(FINAL_HEADLINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
