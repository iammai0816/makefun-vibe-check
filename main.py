"""Vibe Check entry: a one-line read of this codebase's vibe.

The program writes exactly one sentence to /output/entry.txt.
No network, no randomness, no arguments: the same input (none) always
produces the same single line, byte for byte.
"""

import os

ENTRY = (
    "My codebase is a Python file that prints one sentence, "
    "a README full of badges for a $2 bounty, "
    "and a commit history of me rewording that sentence."
)


def main() -> None:
    # The gate counts characters, not bytes: one sentence, 147 chars,
    # no trailing newline, so the file the judge reads is exactly ENTRY.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text and not text.isspace()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
