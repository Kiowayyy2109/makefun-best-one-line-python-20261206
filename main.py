#!/usr/bin/env python3
"""Best One Line of Python - entry program.

Writes one line of Python to /output/entry.txt: a word-frequency
histogram that turns any piped text into a top-5 bar chart.
Feed it text on stdin, e.g. `cat essay.txt | python3 -c "<the line>"`,
and it prints the five most common words with # bars.
"""
import os

LINE = r"""print('\n'.join(f'{w}: {"#"*c}' for w,c in __import__('collections').Counter(open(0).read().split()).most_common(5)))"""

# Self-check before writing: the line must be valid Python that runs as
# written, and must fit the gate (1-500 chars of UTF-8 text).
compile(LINE, "<entry>", "exec")
assert 1 <= len(LINE.encode("utf-8")) <= 500, "entry line outside gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
