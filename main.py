#!/usr/bin/env python3
"""The Solana One-Liner Open (make.fun).

Writes a single line of copy pitching Solana to /output/entry.txt.

Gate (from competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space, on a single line.
"""

import os

# One line, pitched at someone who has never used Solana: it names what
# the network itself does well (sub-second, sub-cent transfers of money,
# art, or a game move to anyone on Earth) -- no coin, no price, no return.
# The judge weighs on-subject concreteness first, then surprise, rhythm,
# and plain reading, so the line leads with a concrete everyday image
# (an express lane) and ends on the two numbers a newcomer can feel:
# under a second, less than a cent.
LINE = (
    "Solana is the internet's express lane: send money, art, or a game "
    "move to anyone on Earth in under a second, for less than a cent."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
