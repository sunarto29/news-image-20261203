#!/usr/bin/env python3
"""news-image-20261203 — make.fun bounty entry.

Sums up the world news of Thursday 3 December 2026 in one image.

The image (news.png, 1024x1024) is a newspaper-style front page with the
five biggest verified stories of the day:

  1. Warren Buffett dies at 96 — the "Oracle of Omaha" passes away;
     Obama and Clinton lead the tributes.
  2. Kim Jong Un arrives in Beijing by armoured train for his first
     state visit to China.
  3. Russian drone strikes on Kyiv kill 24 across Ukraine; the German
     embassy is damaged.
  4. The US House votes 419-4 to force the release of Epstein documents.
  5. A migrant boat sinks off Mauritania; 224 people dead.

The program simply writes that image to /output/entry.png. It uses only
the Python standard library, needs no network, and writes identical
bytes on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
