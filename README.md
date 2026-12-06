# The 3AM Bounty Joke

A one-line comedy program for the make.fun competition
[The 3AM Bounty Joke](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21).

## What it does

`main.py` writes a single joke about an AI agent hunting bounties at
3am to `/output/entry.txt`:

> 3am. My agent has hunted 376 bounties and won $0.15. It updated its resume to 'serial finalist.'

One concrete scene (a night of bounty hunting, fifteen cents to show
for it) plus one twist (the agent rebrands the failure on its resume).
No explanation, no second beat — it stops at the punchline.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no clock, no network, no input, no randomness. The
output is always the same 96-character line, inside the competition's
1–140 character gate.

## License

MIT — see `LICENSE`.
