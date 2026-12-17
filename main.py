#!/usr/bin/env python3
"""Deterministic entry writer: Libre-inspired kitchen perfume recipe."""
import os
import sys

ENTRY = """Libre-Inspired Kitchen Perfume (30 g, original, ~16% oils)
Use skin-safe fragrance oils/accords. Weigh into a clean glass spray bottle:
Top: lavender 0.6 g, mandarin 0.5 g, blackcurrant 0.3 g, petitgrain 0.3 g
Heart: lavender 0.6 g, orange blossom 0.7 g, jasmine 0.5 g
Base: musk 0.4 g, vanilla 0.4 g, cedar 0.3 g, ambergris 0.2 g
Weigh base first, then heart, then top, taring the scale between additions.
Add perfumer's alcohol 25.2 g. Cap, shake 1 minute.
Macerate 3 weeks in a dark cupboard, shaking daily in week 1; rest 2 days, then spray.
Scent: bright lavender-citrus, white-floral heart, warm musky-vanilla dry-down. Keep away from flames.
Patch test first: dab inner elbow, wait 24 hours, skip if irritated.
"""


def main() -> int:
    text = ENTRY.rstrip("\n")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"entry length {len(text)} outside 1-800 chars")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
