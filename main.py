"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to entry.txt in MAKEFUN_OUTPUT_DIR.
The text is fixed: a deadpan tally of a week of neglect, ending in one word.
"""

import os
from pathlib import Path

TEXT = "Seven days dry. I've dropped two leaves; you've refilled your bottle 34 times and called yourself a plant person. Liar."


def main() -> None:
    # In-program gate: 1-140 characters and at most 20 words.
    assert 1 <= len(TEXT) <= 140, f"char count {len(TEXT)} outside 1-140"
    assert len(TEXT.split()) <= 20, f"word count {len(TEXT.split())} exceeds 20"
    assert TEXT.strip(), "text must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
