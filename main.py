#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry.

Writes the houseplant's one-line text message to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

TEXT = (
    "Seven days dry. I've dropped two leaves; you've refilled your bottle "
    "34 times and called yourself a plant person. Liar."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only whitespace, one line.
    assert 1 <= len(TEXT) <= 140, f"character count out of gate: {len(TEXT)}"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    # Judge brief: the text message is at most 20 words.
    assert len(TEXT.split()) <= 20, f"word count over brief: {len(TEXT.split())}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
