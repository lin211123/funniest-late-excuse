"""One Line: The Funniest Excuse for Being Late.

Writes one funny excuse line, at most 200 characters,
to /output/entry.txt.
"""

import os

LINE = (
    "I left on time, but my reflection in the elevator looked so "
    "tired I went back to bed to apologise to it in person."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
