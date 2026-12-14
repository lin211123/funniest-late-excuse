"""One Line: The Funniest Excuse for Being Late.

Writes one funny excuse line, at most 200 characters,
to /output/entry.txt.
"""

import os

# Most late excuses blame traffic, alarms or trains.
# This one blames the mirror in the elevator, which
# showed a face so tired that going back to bed
# felt like the only polite response available.
# The apology is delivered in person, to oneself,
# which makes the lateness sound almost courteous.
# Specific, absurd, and over in two seconds flat.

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
