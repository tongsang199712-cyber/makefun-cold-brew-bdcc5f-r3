"""The 3-Minute Barista Cold Brew Concentrate Formula (round 3 revision).

Writes one short cold brew concentrate recipe for a home brewer with
a kitchen scale, a jar and a filter: exact grams of coffee and water,
a grind cue, a steep time, a dilution ratio and one pro secret that
keeps the cup free of bitterness. The gate wants UTF-8 text of 1 to
180 characters in /output/entry.txt.

Revision notes vs the round 1 entry (ranked 5064/5745): the roast is
now specified (medium-roast, for balance over sour or burnt), the
grind cue is unambiguous (coarse like kosher salt flakes), the water
is cold and filtered, the concentrate is stronger (1:6) and diluted
1:1 so the served cup lands near 1:12 instead of a watery 1:21, the
grounds are wetted fully before steeping, and the filter step says
to let it drip, with the secret naming why: pressing = bitterness.
"""

import os
import sys

LINE = (
    "120g medium-roast, coarse (kosher salt), + 720g cold filtered "
    "water (1:6): wet all grounds. Fridge-steep 16h. Paper-filter; "
    "drip. Dilute 1:1 on ice. Secret: pressing = bitterness."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 180 characters, one line."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-180")
    text.encode("utf-8")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
