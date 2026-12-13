"""One-line product review of being human, for make.fun.

Writes the single entry line to /output/entry.txt.
Gate: /output/entry.txt, UTF-8, 1-180 chars, one line.
Brief: one sentence, 25 words or fewer, closing with a star rating.
"""

import os

LINE = (
    "Stunning graphics, awful controls: I bite my own cheek monthly, "
    "and support calls it user error ★★☆☆☆"
)


def main() -> None:
    # Gate guard: one line, 1-180 characters, no newline.
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    # Brief guard: 25 words or fewer, rating token included.
    assert len(LINE.split()) <= 25, f"entry must be <=25 words, got {len(LINE.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
