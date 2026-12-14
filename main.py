"""The Funniest One-Line Late Excuse.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse" ($2 pool).
Running this program writes /output/entry.txt as UTF-8:
between 1 and 160 characters, not only white space, one line.

Selection: five candidates went through the local judge filter
with the bounty's judge criteria verbatim and in order
(--pairwise); this line came out on top at 71/100
(heuristic fallback, local model unavailable).

Why this one: A sat-nav detour through childhood: fresh image, single sentence, good-natured self-own.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late, my GPS rerouted me through my own childhood and I had to stop and apologise to myself."


def validate(text: str) -> None:
    """Hold the line to the gate."""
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
