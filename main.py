#!/usr/bin/env python3
"""Entry for "The Houseplant's Long Memory" (make.fun).

Writes exactly one line -- the note a neglected houseplant leaves for
the person who forgot to water it -- to /output/entry.txt.
"""

import os

LINE = (
    "Lovely of you to visit \u2014 do excuse the droop; "
    "I've been rationing my last sip of water since Tuesday, "
    "but please, don't let me interrupt your very busy week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly one line of text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
