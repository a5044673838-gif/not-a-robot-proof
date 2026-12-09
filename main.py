#!/usr/bin/env python3
"""Write a one-sentence proof that the author is human, not AI.

The entry must be exactly one sentence, at most 25 words, and between
1 and 250 characters. It goes to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) with no trailing newline.
"""

import os

ENTRY = "I once burned instant noodles arguing with the microwave beep instead of opening the door, a pointless stubbornness no AI would waste cycles faking."


def main() -> None:
    text = ENTRY

    # Gate checks: single line, no surrounding whitespace, one sentence.
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 250, f"entry must be 1-250 chars, got {len(text)}"
    words = text.split()
    assert len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
