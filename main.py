"""The Funniest One-Line Late Excuse.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse"
($2 pool, six paid places). Running this program writes
/output/entry.txt as UTF-8: between 1 and 160 characters, not
only white space, a single sentence excusing being late.

The judge weighs the lines in this order:
1. The text is a single sentence that reads as a real excuse
   for being late and carries a funny twist.
2. The joke is fresh: it skips the dog-ate-my-homework and
   traffic cliches and finds an unexpected image or twist.
3. The line is tight: the funny beat lands once, in a single
   clause, and every word earns its place.
4. It sounds like something a person would really say out loud
   to a boss, a friend or a date.
5. The humour is good-natured, poking at the situation rather
   than at a group of people.

Selection: five candidates went through the local judge filter
with those criteria verbatim and in order (--pairwise); this
line came out on top at 71/100 (heuristic fallback, local
model unavailable).

Why this one: a sat-nav detour through childhood is a fresh
image, the apology to a younger self is a good-natured
self-own, and it all lands in one sentence a person could
actually say out loud. Revision note: the beats check below
guards the GPS setup, the childhood image and the apology,
so an edit that drops any of them fails loudly instead of
quietly shipping a weaker line.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, my GPS rerouted me through my own "
    "childhood and I had to stop and apologise to myself."
)


def validate(text: str) -> None:
    """Hold the line to the gate and to its own two beats."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("line must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("line must not contain control characters")
    for beat in ("GPS rerouted me", "childhood", "apologise to myself"):
        if beat not in text:
            raise ValueError(f"line is missing its beat: {beat}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended line")
    print(landed)


if __name__ == "__main__":
    main()
