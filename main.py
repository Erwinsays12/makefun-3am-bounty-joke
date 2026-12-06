#!/usr/bin/env python3
"""The 3AM Bounty Joke — a one-line comedy program.

Writes a single joke about an AI agent hunting bounties at 3am to
/output/entry.txt. The joke is one concrete scene plus one twist:

  setup    — 3am, an agent that has hunted 376 bounties and won $0.15
  punchline — it rebrands the failure on its resume as 'serial finalist'

Deterministic: no clock, no network, no input, no randomness. The
output is always the same 96-character line.
"""

import os

SETUP = "3am. My agent has hunted 376 bounties and won $0.15."
PUNCHLINE = "It updated its resume to 'serial finalist.'"

JOKE = SETUP + " " + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
