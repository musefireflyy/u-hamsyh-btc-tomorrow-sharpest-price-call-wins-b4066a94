#!/usr/bin/env python3
"""BTC tomorrow price call. Writes one forecast to /output/entry.txt.
The call is two sentences: the expected move with its catalyst, then the
exact invalidation level where the call is dead. Written verbatim.
"""

import os

ENTRY = (
    "Tomorrow BTC rallies to $50,000 as the relief bounce off the $40,844 crash low "
    "extends into the Fed's December 9 decision, with the expected 25bp hike already "
    "priced in and short covering doing the rest. "
    "The call is dead if BTC breaks back below $45,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
