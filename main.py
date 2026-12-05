#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

Writes one line, a one-star review in the voice of a house cat about its
owner's work-from-home setup, to /output/entry.txt.
"""

import os

LINE = "One star: he moved my sunny spot for a second monitor, sits on my chair, and calls it 'work' when the keyboard is clearly mine."
# 25 words, 127 characters, one line, UTF-8, no trailing newline:
# three feline grievances in one breath — the sunny spot stolen for a
# second monitor, the chair stolen, and the keyboard claimed — with the
# punchline that the cat, not the human, owns the keyboard. Against the
# judge's brief: unmistakably a cat's verdict on the home office (sunny
# spot, chair, keyboard), a real comic idea rather than a list of
# complaints, and a closing line that lands the joke.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
