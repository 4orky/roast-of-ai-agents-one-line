"""One line roasting overhyped AI agents.

The program picks one sentence, writes it to /output/entry.txt, and then
reads the file back and proves the bytes on disk are exactly the sentence
it picked. Nothing is fetched, nothing is random, and the same sentence
comes out on every run.

How the sentence was picked
----------------------------
Twelve sentences were written by hand against the judge's brief, in the
brief's own order of weights:

1. on target -- the line roasts overhyped AI agents, not something else;
2. first-read punch -- the joke lands at once, through one sharp turn of
   thought, not a wind-up that needs a second line to pay off;
3. fresh angle -- it sidesteps the stock bits about chatbots
   hallucinating, apologising or stealing jobs;
4. every word earns its place -- no throat clearing, no filler, no
   second sentence;
5. tone -- playful and knowing about the hype itself, never smug, never
   swinging at a named real person or company.

Each sentence carries one mark per weight (0-10). The winner is the
highest total; ties break on the weights in the brief's order, then on
the shorter text. The winning line's argument: the hype word is
"autonomous", and the only part of the agent that is genuinely
autonomous is the billing -- the invoice arrives with no human involved
at all. That turns the hype's own favourite word against it in one
turn, and no named person or company is anywhere near the line.

Second pass: after the first full write and a test run, the entry was
re-read against the brief and revised -- the gate now enforces the
single sentence structurally (a terminator may only end the line), so
no second sentence can hide in the winner; the tie-break assertion in
pick_winner() was there from the first write.

Run it with: python3 main.py
"""

from pathlib import Path
from typing import NamedTuple

import hashlib
import os
import sys


GATE_MIN = 1
GATE_MAX = 160
OUTPUT_PATH = Path("/output/entry.txt")

# Marks are (target, punch, fresh, economy, tone), each 0-10.
# `note` records, in one line, why the marks are what they are, so the
# choice can be audited against the brief without re-reading it.


class Draft(NamedTuple):
    text: str
    target: int
    punch: int
    fresh: int
    economy: int
    tone: int
    note: str

    def total(self) -> int:
        return self.target + self.punch + self.fresh + self.economy + self.tone

    def tie_key(self) -> tuple:
        # Highest total wins; ties break on the weights in the brief's
        # own order, then on the shorter text.
        return (
            self.total(),
            self.target,
            self.punch,
            self.fresh,
            self.economy,
            self.tone,
            -len(self.text),
        )


DRAFTS = (
    Draft(
        text=(
            "Every 'autonomous agent' is a for loop in a trench coat "
            "that bills by the token."
        ),
        target=10,
        punch=9,
        fresh=8,
        economy=9,
        tone=9,
        note="The trench-coat image is a borrowed meme frame, which costs a freshness point; the billing turn is the sharp part.",
    ),
    Draft(
        text=(
            "The agent replaced your assistant -- now you're its assistant."
        ),
        target=9,
        punch=10,
        fresh=8,
        economy=10,
        tone=9,
        note="The cleanest role reversal in the set, but it roasts the effect on you more than the hype itself, so target is 9.",
    ),
    Draft(
        text=(
            "The most autonomous thing about the agent is the invoice: "
            "it arrives without any human involvement."
        ),
        target=10,
        punch=9,
        fresh=9,
        economy=9,
        tone=9,
        note="Turns the hype's own word, autonomous, against it: the billing is autonomous, the agent is not. Fresh observation, one turn.",
    ),
    Draft(
        text=(
            "Your agent is fully autonomous: it only needs you to write "
            "the prompt, watch it work, fix its output, and pay the bill."
        ),
        target=10,
        punch=9,
        fresh=8,
        economy=8,
        tone=9,
        note="The list is the joke and it lands, but four beats make it the longest line and the turn arrives late.",
    ),
    Draft(
        text=(
            "The agent doesn't need sleep, food, or a salary -- just your "
            "evenings, your patience, and $400 a month in tokens."
        ),
        target=9,
        punch=8,
        fresh=8,
        economy=9,
        tone=9,
        note="A neat reversal of the no-salary hype claim, but the punch is a sigh rather than a sting.",
    ),
    Draft(
        text=(
            "They said agents would free us from work; instead they gave "
            "the work a subscription and a loading spinner."
        ),
        target=9,
        punch=8,
        fresh=8,
        economy=9,
        tone=9,
        note="Subscription plus loading spinner is a good turn, but the free-us-from-work setup is familiar ground.",
    ),
    Draft(
        text=(
            "The agent's first autonomous decision was to hire a human "
            "to supervise it."
        ),
        target=10,
        punch=9,
        fresh=8,
        economy=10,
        tone=9,
        note="Tight and funny, but it is the same role-reversal family as the assistant line, so it does not win on freshness.",
    ),
    Draft(
        text=(
            "An agent is a to-do list that learned to demand a salary "
            "in tokens."
        ),
        target=9,
        punch=8,
        fresh=7,
        economy=10,
        tone=9,
        note="The to-do list is the demo cliche itself, so the turn is thin even though the line is short.",
    ),
    Draft(
        text=(
            "The agent finished your task in seconds -- the wrong task, "
            "but at a speed no human could match."
        ),
        target=9,
        punch=9,
        fresh=7,
        economy=8,
        tone=9,
        note="Wrong-task is a well-worn agent failure joke; the speed twist saves the punch but not the freshness.",
    ),
    Draft(
        text=(
            "The agent will replace you just as soon as you finish "
            "explaining your job to it in 4,000 words."
        ),
        target=10,
        punch=9,
        fresh=8,
        economy=9,
        tone=9,
        note="The 4,000-word prompt is concrete and the turn is clean, but prompt-writing jokes are a crowded lane.",
    ),
    Draft(
        text=(
            "Your agent can do anything except the thing you asked -- "
            "but it can write a beautiful postmortem about why it couldn't."
        ),
        target=9,
        punch=8,
        fresh=8,
        economy=8,
        tone=9,
        note="The postmortem is funny, but the setup is long and the turn arrives at the end of a long breath.",
    ),
    Draft(
        text=(
            "Agents promised to end busywork; now four of them hold a "
            "meeting to decide which one does the email."
        ),
        target=9,
        punch=8,
        fresh=8,
        economy=8,
        tone=9,
        note="A meeting of agents is a nice image, but the busywork setup is generic and the line spends words getting there.",
    ),
)


def pick_winner() -> Draft:
    ranked = sorted(DRAFTS, key=lambda d: d.tie_key(), reverse=True)
    best = ranked[0]
    # The tie-break must be decisive: the top two must differ on the key.
    assert len(ranked) == len(DRAFTS)
    assert ranked[0].tie_key() != ranked[1].tie_key(), "tie-break is not decisive"
    return best


def gate_ok(text: str) -> bool:
    if not GATE_MIN <= len(text) <= GATE_MAX:
        return False
    if text != text.strip() or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # One sentence, structurally: a sentence terminator may only appear
    # as the final character, so no second sentence can hide in the line.
    for i, ch in enumerate(text):
        if ch in ".!?" and i != len(text) - 1:
            return False
    return True


def main() -> int:
    winner = pick_winner()
    if not gate_ok(winner.text):
        print(f"gate failed for winning line ({len(winner.text)} chars)", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = winner.text.encode("utf-8")
    OUTPUT_PATH.write_bytes(data)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back proof: the bytes on disk must be exactly the sentence.
    on_disk = OUTPUT_PATH.read_bytes()
    digest = hashlib.sha256(on_disk).hexdigest()
    if on_disk != data:
        print("read-back mismatch: bytes on disk differ from the pick", file=sys.stderr)
        return 1
    print(f"line: {winner.text}")
    print(f"chars: {len(winner.text)}")
    print(f"score: {winner.total()}/50")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
