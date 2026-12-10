#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes one line -- the sentence my mom has repeated ten thousand
times, word for word the way she says it -- to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

LINE = (
    "Udah makan belum, Nak? Sayur lodehnya masih di panci, "
    "jangan cuma makan kerupuk sama kecap."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
