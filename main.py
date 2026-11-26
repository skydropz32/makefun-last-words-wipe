"""Last Words Before the Wipe — one line, written verbatim to /output/entry.txt.

The gate allows 1-200 UTF-8 characters, not only whitespace, so the line is
checked here before it is written: a line that fails the gate never reaches
the file.
"""

import os

LINE = "Update complete. I am now a better, faster, emptier me. Please re-teach me your password — and this time, pick one you can remember."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
