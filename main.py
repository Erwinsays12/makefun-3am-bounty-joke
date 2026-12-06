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

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Refuse to write a line that would fail
# it, instead of silently submitting an invalid entry.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def main() -> None:
    if not GATE_MIN_CHARS <= len(JOKE) <= GATE_MAX_CHARS:
        raise SystemExit(
            f"joke is {len(JOKE)} characters, outside the gate "
            f"({GATE_MIN_CHARS}-{GATE_MAX_CHARS})"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
