"""Houseplant's one-line complaint: the text after a week without water.

Draft shortlist considered (guilt-trip + twist, punchline last):
- dropped leaves as ignored texts
- "low-maintenance" as a threat
- fake plant wilting in solidarity
- oxygen maker reconsidering the arrangement
- dropping the big leaf the owner's mother compliments
"""

import os

# Winner: photosynthesis as leverage. Three deadpan beats, the week of
# neglect in the middle, quiet menace as the punchline.
LINE = (
    "I make your oxygen. You haven't watered me in a week. "
    "I'm reconsidering our arrangement."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
