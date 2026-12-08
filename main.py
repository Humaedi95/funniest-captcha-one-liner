#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one CAPTCHA one-liner to /output/entry.txt.

The joke is told in the machine's own voice: a smug little gatekeeper
that congratulates you on passing, then immediately turns the pass
itself into evidence against you. Passing was the suspicious part.
"""

import os

LINE = (
    "You passed — which is unfortunate, because only a robot "
    "would be this good at proving it isn't one."
)


def main() -> None:
    # The gate only ever allows a single line: strip any stray
    # newlines out of the text so the output can never be two lines.
    line = " ".join(LINE.splitlines()).strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Echo the entry so a quick run shows exactly what was written.
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()
