"""Standup Alibi Sprint — write the one-line excuse to /output/entry.txt."""

import os

LINE = "I missed standup because my smart lock recognised my face but not my 9 a.m. face."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-180 chars,
# a single sentence, no trailing newline.
assert 1 <= len(LINE) <= 180
assert LINE.endswith(".")  # single sentence; the only dots are in "9 a.m."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline

if __name__ == "__main__":
    main()
