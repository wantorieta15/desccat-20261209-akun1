#!/usr/bin/env python3
"""Describe Your Cat in One Line (Make Fun, Akun 1).

Writes a single line describing one unmistakable cat to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, a single line.
"""

import os

ENTRY = (
    "Milo, 14, orange, deaf in his left ear, sits on my face at "
    "4:07 every morning. I pay the rent. He owns the chair, "
    "the bed, and the schedule."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
