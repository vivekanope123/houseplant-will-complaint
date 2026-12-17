"""A houseplant's text after seven dry days.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line.
Judge order: on subject, biggest laugh, the plant's own voice,
the week of neglect felt in the joke, tight phrasing.
"""

import os
from pathlib import Path

# Drafts scored as (laugh, plant voice, neglect, tightness).
DRAFTS = {
    "I am not wilting, I am doing an impression of your plant care.": (4, 4, 3, 5),
    "Day seven: the fern has started a support group and I chair it.": (4, 4, 4, 5),
    "Please water me before I become a very judgmental stick.": (3, 4, 3, 5),
}

# Wounded dignity with paperwork: the will makes the neglect
# concrete, the fern inherits, and the owner is left the pot.
WINNER = ("Day 7 without water: I've written my will - the fern gets "
          "the good sunlight, and you inherit the empty pot.")
WINNER_SCORE = (5, 5, 5, 5)


def check(text):
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text and text.strip() == text
    assert sum(WINNER_SCORE) > max(sum(s) for s in DRAFTS.values())
    assert "fern" in text and "empty pot" in text
    # Tightness margin and the neglect must stay explicit.
    assert len(text) <= 140 and text.startswith("Day 7 without water")


def emit(text):
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    check(WINNER)
    emit(WINNER)
