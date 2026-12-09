#!/usr/bin/env python3
"""Madam Moiselle perfume: a short DIY 'inspired by' recipe.

Writes one recipe text to /output/entry.txt. Stdlib only, no network,
deterministic: the same text is written on every run.
"""

import os

# The numbers before each note group are ratios in drops of essential oil,
# listed in the same order as the note names in that group: e.g. top
# 5-4-4-3 means 5 drops orange, 4 drops mandarin, 4 drops bergamot and
# 3 drops orange blossom. Total 40 drops (~2 ml) in 15 ml alcohol.
RECIPE = (
    "Madam Moiselle: 15ml perfumer's alcohol. "
    "Top 5-4-4-3 orange, mandarin, bergamot, orange blossom; "
    "heart 4-3-2-2 Turkish rose, jasmine, ylang ylang, mimosa; "
    "base 3-2-2-2-1-1 patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Age 3wks dark, shake. Patch-test; avoid sun."
)


def main() -> None:
    # Gate: the entry must be 1-280 characters of valid UTF-8 text.
    assert 1 <= len(RECIPE) <= 280, f"recipe length {len(RECIPE)} out of range"
    payload = RECIPE.encode("utf-8")
    assert payload.decode("utf-8") == RECIPE
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # Guarantee mode 644 whatever the caller's umask is.
        os.fchmod(fd, 0o644)
        os.write(fd, payload)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
