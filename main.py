# SPDX-License-Identifier: MIT
"""Write the one-line entry for The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call to /output/entry.txt."""
import os

LINE = "Your call hit my 2.4GHz band, heard 'let's take this offline,' and took it literally."
LIMIT = 160

def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)

if __name__ == "__main__":
    main()
