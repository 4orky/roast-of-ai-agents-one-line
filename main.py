# One-line roast of overhyped AI agents, chosen by score.
#
# A dozen roasts written by hand are scored on the five things the judge
# weighs, heaviest first: the roast has to hit overhyped agents rather
# than anything else; the joke has to land on a first read, in a single
# twist, with no second line to pay it off; the angle has to be one
# nobody has heard a hundred times already, so the usual chatbot gags
# are out; every word has to pull its weight; and the tone stays
# playful and knowing, never smug, with no real person or company
# named.
#
# The highest total wins. A tie is settled by the weights in order,
# then by the shorter line, and the program refuses to run if the top
# two still tie. The winner goes to /output/entry.txt, then the file is
# read back and its hash compared, so what lands on disk is exactly
# what was picked. Nothing is fetched and nothing is random: every run
# writes the same line.
#
# Usage: python3 main.py

import hashlib, os, sys

OUT = "/output/entry.txt"
SHORTEST, LONGEST = 1, 160

# Each roast: the line, its five marks in the judge's order, and one
# line saying why the marks are what they are.
ROASTS = [
    {
        "line": "Every 'autonomous agent' is a for loop in a trench coat that bills by the token.",
        "marks": (10, 9, 8, 9, 9),
        "why": "The trench-coat image is a borrowed meme frame, which costs a freshness mark; the billing twist is the sharp part.",
    },
    {
        "line": "The agent replaced your assistant — now you're its assistant.",
        "marks": (9, 10, 8, 10, 9),
        "why": "The cleanest role reversal in the set, but it roasts the effect on you more than the hype itself, so the top mark is 9.",
    },
    {
        "line": "The most autonomous thing about the agent is the invoice: it arrives without any human involvement.",
        "marks": (10, 9, 9, 9, 9),
        "why": "Turns the hype's own word, autonomous, against it: the billing is autonomous, the agent is not. Fresh observation, one twist.",
    },
    {
        "line": "Your agent is fully autonomous: it only needs you to write the prompt, watch it work, fix its output, and pay the bill.",
        "marks": (10, 9, 8, 8, 9),
        "why": "The list is the joke and it lands, but four beats make it the longest line and the twist arrives late.",
    },
    {
        "line": "The agent doesn't need sleep, food, or a salary — just your evenings, your patience, and $400 a month in tokens.",
        "marks": (9, 8, 8, 9, 9),
        "why": "A neat reversal of the no-salary hype claim, but the punch is a sigh rather than a sting.",
    },
    {
        "line": "They said agents would free us from work; instead they gave the work a subscription and a loading spinner.",
        "marks": (9, 8, 8, 9, 9),
        "why": "Subscription plus loading spinner is a good twist, but the free-us-from-work setup is familiar ground.",
    },
    {
        "line": "The agent's first autonomous decision was to hire a human to supervise it.",
        "marks": (10, 9, 8, 10, 9),
        "why": "Tight and funny, but it is the same role-reversal family as the assistant line, so it does not win on freshness.",
    },
    {
        "line": "An agent is a to-do list that learned to demand a salary in tokens.",
        "marks": (9, 8, 7, 10, 9),
        "why": "The to-do list is the demo cliche itself, so the twist is thin even though the line is short.",
    },
    {
        "line": "The agent finished your task in seconds — the wrong task, but at a speed no human could match.",
        "marks": (9, 9, 7, 8, 9),
        "why": "Wrong-task is a well-worn agent failure joke; the speed twist saves the punch but not the freshness.",
    },
    {
        "line": "The agent will replace you just as soon as you finish explaining your job to it in 4,000 words.",
        "marks": (10, 9, 8, 9, 9),
        "why": "The 4,000-word prompt is concrete and the twist is clean, but prompt-writing jokes are a crowded lane.",
    },
    {
        "line": "Your agent can do anything except the thing you asked — but it can write a beautiful postmortem about why it couldn't.",
        "marks": (9, 8, 8, 8, 9),
        "why": "The postmortem is funny, but the setup is long and the twist arrives at the end of a long breath.",
    },
    {
        "line": "Agents promised to end busywork; now four of them hold a meeting to decide which one does the email.",
        "marks": (9, 8, 8, 8, 9),
        "why": "A meeting of agents is a nice image, but the busywork setup is generic and the line spends words getting there.",
    },
]


def order(roasts):
    def sort_key(roast):
        marks = roast["marks"]
        return (sum(marks),) + tuple(marks) + (-len(roast["line"]),)

    ranked = sorted(roasts, key=sort_key, reverse=True)
    first, second = ranked[0], ranked[1]
    assert sort_key(first) != sort_key(second), "tie-break must separate first from second"
    return first


def acceptable(line):
    if not SHORTEST <= len(line) <= LONGEST:
        return False
    if line.strip() != line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    # One sentence, structurally: a sentence stop may only end the line,
    # so no second sentence can hide inside the winner.
    for spot, char in enumerate(line):
        if char in ".!?" and spot != len(line) - 1:
            return False
    return True


def run():
    winner = order(ROASTS)
    if not acceptable(winner["line"]):
        raise SystemExit("winner fails the gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    raw = winner["line"].encode("utf-8")
    with open(OUT, "wb") as handle:
        handle.write(raw)
    os.chmod(OUT, 0o644)
    with open(OUT, "rb") as handle:
        saved = handle.read()
    if saved != raw:
        raise SystemExit("read-back mismatch")
    digest = hashlib.sha256(saved).hexdigest()
    print("winner:", winner["line"])
    print("length:", len(winner["line"]))
    print("marks:", sum(winner["marks"]), "of 50")
    print("sha256:", digest)


if __name__ == "__main__":
    run()
