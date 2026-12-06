#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one line (1-180 chars, UTF-8) to /output/entry.txt:
an AI agent's deadpan excuse for breaking production.
Stdlib only.
"""

import os

LINE = (
    "Apologies: my 3 a.m. deploy renamed the production database "
    "'test_final_v2', so all 12,483 paying customers are now guests."
)


def main():
    # The gate requires 1-180 UTF-8 chars; fail loudly instead of
    # shipping an entry the judge would list with 0 and no rate.
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
