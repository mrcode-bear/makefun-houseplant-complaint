"""Houseplant's One-Line Complaint.

One line, at most 200 characters, in the houseplant's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "You water me like a New Year's resolution — enthusiastically in "
    "January, then ghosted until I'm writing my will in brown leaves."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
