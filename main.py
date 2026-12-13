"""Entry for 'One Line to Your Boss You'd Never Send'.

Writes the single entry line to /output/entry.txt, as the
judged-artifact harness requires. The line is 1-200 characters,
professionally worded on the surface, and names the exact moment
behind it: the Friday 6:47pm "quick question" that becomes an
unpaid weekend rebuilding a 14-slide deck, followed by Monday's
9am "quick sync" about why it wasn't done on Friday.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Happy to turn your Friday 6:47pm 'quick question' into an "
    "unpaid weekend rebuilding the 14-slide deck, then defend at "
    "Monday's 9am 'quick sync' why it wasn't done Friday."
)


def main() -> None:
    # Gate (RULES.txt): UTF-8 text, 1-200 characters, not only
    # whitespace, one line. Explicit raise, not assert (-O safe).
    if (
        not 1 <= len(LINE) <= 200
        or not LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
    ):
        raise ValueError("entry must be one non-whitespace line of 1-200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
