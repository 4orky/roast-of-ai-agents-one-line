# One line to roast the AI agent hype

[![make.fun bounty][bounty]][bounty-page]
[![current rank][rank]][leaderboard-page]
[![reward][prize]][bounty-page]

A program that chooses one roast of overhyped AI agents and writes it
to `/output/entry.txt`. Twelve roasts, scored on the judge's five
weights; the best one wins.

## The winning roast

    The most autonomous thing about the agent is the invoice: it arrives without any human involvement.

The hype word is "autonomous". The roast hands it back: the one part
of the agent that truly runs itself is the billing — the invoice turns
up with no human involved at all. It lands on a first read, in a
single twist, and it names nobody real and leans on none of the usual
chatbot jokes.

## How the winner is chosen

`main.py` carries the twelve hand-written roasts, each with five marks
from 0 to 10 in the order the judge weighs them: on target, punch on
first read, fresh angle, no wasted words, tone. Highest total wins;
ties fall to the weights in order, then to the shorter line. The
scoring table, the tie-break and the revision notes are in
`BUILD_NOTES.md`; each roast's marks and a one-line reason sit beside
it in `main.py`.

Before it writes anything, the program gates the winner: UTF-8, 1 to
160 characters, a single sentence, no second sentence hiding inside.
It writes the line, reads the file back, and stops unless the bytes
match the pick exactly.

## Try it

From the repository root:

    python3 main.py

It prints the winning roast, its length, its marks and its SHA-256,
and leaves the roast in `/output/entry.txt`, mode 0644.

## Inside

- `main.py` — roasts, marks, tie-break, gate, write and read-back.
- `BUILD_NOTES.md` — scoring table, tie-break reasoning, revisions.
- `LICENSE` — MIT licence.

[bounty]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg
[rank]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/4orky/roast-of-ai-agents-one-line/rank.svg
[prize]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/4orky/roast-of-ai-agents-one-line/reward.svg
[bounty-page]: https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
[leaderboard-page]: https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard
