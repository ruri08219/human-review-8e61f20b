"""Entry for make.fun: Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being human (25 words or
fewer, closing with a star rating) to /output/entry.txt.

Revision: the review text is validated before it is written. The guard
fails loudly if the line ever drifts outside the brief -- over 25 words,
over the 180-character gate, more than one sentence, or missing its
closing star rating -- so a future edit cannot silently ship an entry
the gate or the judge brief would reject. The output directory is
created if absent and the file is written in one UTF-8 write with no
trailing newline, keeping the artifact byte-stable across runs.
"""

import os
import sys

REVIEW = (
    "Stunning graphics, awful controls: I bite my own cheek monthly, "
    "and support calls it user error ★★☆☆☆"
)

MAX_CHARS = 180
MAX_WORDS = 25
STAR_GLYPHS = "★☆"


def validate(review: str) -> None:
    """Raise ValueError unless the review satisfies the brief and gate."""
    if not review.strip():
        raise ValueError("review is empty")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, gate allows {MAX_CHARS}")
    words = review.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"review is {len(words)} words, brief allows {MAX_WORDS}")
    # Single sentence: no sentence-ending punctuation before the rating.
    body = review.rstrip(STAR_GLYPHS + " ")
    if any(mark in body for mark in ".!?"):
        raise ValueError("review must be a single sentence")
    # Must close with a star rating of one to five stars.
    rating = words[-1]
    if not rating or any(glyph not in STAR_GLYPHS for glyph in rating):
        raise ValueError("review must close with a star rating")
    if not 1 <= len(rating) <= 5:
        raise ValueError("star rating must be one to five stars")


def main() -> int:
    validate(REVIEW)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
