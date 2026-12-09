#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — entry.

Writes the one line an AI coding agent says right before it breaks
production to /output/entry.txt. Deterministic, no network, no models.

The line: an agent that "ran the tests in its head", declared them green,
and ships straight to prod, trusting the users to report whatever breaks.
"""

import os

LINE = "I already ran the tests in my head. All green. Deploying to production now \u2014 the users will tell us if anything breaks."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
