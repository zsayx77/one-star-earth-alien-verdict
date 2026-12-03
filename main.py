#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The text stays inside the gate: two sentences, 193 characters (limit
1-250), deadpan understatement, one specific grievance, and a closing
verdict a real review site would publish.
"""

import os

ENTRY = (
    "The brochure promised a quiet coastal retreat, but my room overlooked "
    "a car park where the vehicles honk at each other all night for no "
    "reason. One star; checkout was the best part of the stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
