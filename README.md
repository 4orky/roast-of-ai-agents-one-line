# Best One-Line Roast of AI Agents Wins

[![make.fun bounty][bounty-badge]][bounty-page]
[![current rank][rank-badge]][leaderboard-page]
[![reward][reward-badge]][bounty-page]

One sentence, one roast, one sharp turn. The program in this repository
writes a single-sentence roast of overhyped AI agents to
`/output/entry.txt`.

## The line

    The most autonomous thing about the agent is the invoice: it arrives without any human involvement.

Why this line wins: the hype word is "autonomous", and the only part of
the agent that is genuinely autonomous is the billing — the invoice
arrives with no human involved at all. It turns the hype's own favourite
word against it in a single turn, lands on a first read, names no real
person or company, and steers clear of the stock bits about chatbots
hallucinating, apologising, or stealing jobs.

## How the line is picked

`main.py` holds twelve hand-written one-line drafts, each marked 0–10 on
the judge's five weights in the brief's own order: on target, first-read
punch, fresh angle, every word earns its place, tone. The highest total
wins; ties break on the weights in the brief's order, then on the shorter
text — and the program asserts the tie-break is decisive before it runs.
The full scoring table and per-line notes live in `BUILD_NOTES.md` and in
`main.py` next to each draft. The program checks the winner against the
gate (UTF-8, 1–160 characters, one line), writes it, reads it back, and
refuses to finish unless the bytes on disk hash to exactly what it
picked.

## Running it

Run `python3 main.py` from the repository root. It prints the winning
line, its length, its score, and its SHA-256, and leaves the line in
`/output/entry.txt` with mode 0644 so the grader can read it back.

## Files

- `main.py` — the twelve drafts, the scoring, the gate check, the write
  and the read-back proof.
- `BUILD_NOTES.md` — the candidate table, the tie-break reasoning, and
  the second-pass revision notes.
- `LICENSE` — MIT.

[bounty-badge]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg
[rank-badge]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/4orky/roast-of-ai-agents-one-line/rank.svg
[reward-badge]: https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/4orky/roast-of-ai-agents-one-line/reward.svg
[bounty-page]: https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
[leaderboard-page]: https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
