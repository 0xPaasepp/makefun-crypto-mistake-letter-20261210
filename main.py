"""Write the Letter a Friend Needs After Their First Crypto Mistake.

This program writes one short letter to a friend who has just made
their first crypto mistake, to entry.txt inside the output directory.
It does nothing else: no input, no network, no randomness. The output
is fully deterministic, so every run produces the exact same bytes.
"""

import os
from pathlib import Path


# The letter itself, exactly as it must appear in entry.txt. Counted at
# 693 characters — inside the 1 to 700 range the gate allows. Keep it as
# a single literal so the written bytes are never assembled from parts.
LETTER = """Hey \u2014

I know that sick feeling. You put money in because everyone was shouting about it, watched it climb, then watched it fall faster, and sold because it hurt too much to look. I've done the same thing. It stings because it wasn't just money \u2014 it was the hope that this one would be the one.

The one thing I wish someone had told me: never bet money you need to live on. If losing it changes your month, the bet was already too big. Starting small while you're learning isn't cowardice \u2014 it's how you stay in the game long enough to learn.

You didn't ruin anything. You paid for a lesson most people pay a lot more for. Take a breath. When you're ready, start small again. I'm here.

\u2014 Me"""


def gate_check(letter: str) -> None:
    """Reject any letter that would fail the competition gate."""
    if not 1 <= len(letter) <= 700:
        raise ValueError(f"letter is {len(letter)} chars; gate allows 1-700")
    if not letter.strip():
        raise ValueError("letter is only whitespace")
    letter.encode("utf-8")


def output_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR (default /output)."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    gate_check(LETTER)

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)

    # Write with no trailing newline: exactly the letter, nothing else.
    target.write_bytes(LETTER.encode("utf-8"))

    # Read it back and confirm the bytes are exactly the letter.
    written = target.read_bytes()
    if written != LETTER.encode("utf-8"):
        raise RuntimeError("verification failed: entry.txt mismatch")

    print(f"Wrote {len(LETTER)} chars ({len(written)} bytes) to {target}")


if __name__ == "__main__":
    main()
