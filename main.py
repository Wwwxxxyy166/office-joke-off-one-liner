"""Entry for the make.fun bounty "The One-Sentence Office Joke-Off".

A tiny program that writes one office joke to /output/entry.txt.
Standard library only — no network, no extra files, no surprises.
"""

import os

# The exact entry line for this bounty.
LINE = "My calendar is so full of meetings about meetings that I now need a meeting to plan my meetings."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Ensure the destination folder exists first.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Put the joke in the file exactly as written, with no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
