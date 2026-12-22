"""Golden Hour: an inspired-by kitchen perfume recipe in one line.

The program writes exactly one line to entry.txt inside the output
directory: MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
Every public note is weighed in grams for one small 30 g bottle.
"""

import os

LINE = (
    "Golden Hour, an original inspired-by kitchen perfume (not the "
    "proprietary formula), 30.00 g total, all notes as 10% dilutions "
    "weighed on a scale: perfumer's alcohol 22.35 g. Base: musk 0.60 g, "
    "vanilla 0.90 g, cedar 0.45 g, blackberry 0.30 g. Heart: jasmine "
    "0.90 g, lily-of-the-valley 0.60 g, tuberose 0.45 g, freesia 0.45 g, "
    "rose 0.60 g, orchid 0.30 g, plum 0.30 g, violet 0.30 g. Top: pear "
    "0.30 g, melon 0.15 g, magnolia 0.30 g, peach 0.15 g, mandarin "
    "0.30 g, bergamot 0.30 g. Beginner mixing: put the alcohol in a "
    "clean amber bottle, stir in the base notes, then the heart notes, "
    "swirling gently after each. Add the top notes last, cap, label "
    "with the date, and shake once. Macerate 14 days cool and dark, "
    "swirling daily, then rest 3 more days before wearing. Patch test "
    "first: one spray on the inner elbow, wait 24 hours, stop if red "
    "or itchy; flammable, keep from flame, eyes and children."
)

# Competition gate: entry.txt must hold 1 to 900 characters.
MAX_CHARS = 900


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
