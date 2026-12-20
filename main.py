"""A tiny negotiation, toddler style.

The joke leans on the way small children argue from what things
look like rather than what grown-ups say they are for. If the
vegetable on the plate resembles a miniature tree, then surely
eating it is a job for an animal tall enough to browse treetops,
and a toddler can reasonably decline on those grounds.
"""

import os

MAX_CHARACTERS = 120
OUTPUT_PATH = "/output/entry.txt"

# The whole entry: one breath, one excuse, no grown-up logic allowed.
ENTRY = "Mommy, broccoli is little trees and I'm not a giraffe."


def check_entry(text):
    """Make sure the line stays a single, brief, printable line."""
    if not text.strip():
        raise ValueError("The toddler has gone mysteriously silent.")
    if "\n" in text or "\r" in text:
        raise ValueError("One line only; no sneaking in a second one.")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"Too long for one toddler breath: {len(text)} characters."
        )
    return text


def save_entry(text, path=OUTPUT_PATH):
    """Write the entry where the judge expects it, if that place exists."""
    folder = os.path.dirname(path)
    try:
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        # No writable output folder here, so the line goes to stdout.
        print(text)
    else:
        print(text)


def main():
    line = check_entry(ENTRY)
    save_entry(line)


if __name__ == "__main__":
    main()
