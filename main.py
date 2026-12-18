"""Explain Your Job to Grandma in One Line.

Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1 to 200
characters. The judge brief adds: one sentence, at most 25 words, a modern
job explained in plain words a grandma gets, with a laugh on one read.

Fix round. The first entry sat near the bottom of its blind round, so this
build changes the mechanism instead of rephrasing it. The job is now plain
work anyone can picture (deleting fake restaurant reviews online), told
through grandma's own frame (her cafe, her chicken soup), and grandma flips
the power: she is not confused by the job, she is the culprit the job exists
to catch.

Candidate tournament, scored 1 to 5 on specificity, surprise, freshness:
1. Fake-review deleter catches grandma astroturfing her cafe soup 5/5/5
2. Dating-app ghostwriter wrote Harold from bingo his lines      5/4/5
3. UX designer whose checkout buttons sold grandma 14 umbrellas   5/4/4
4. AI photo labeler whose computer mistook grandma's muffin       5/4/4
5. App tester trained by grandma pressing every wrong button      4/4/4
6. Manager of a cat whose nap videos out-earn a teaching degree   5/4/3
7. Content moderator who confiscates grandma's phone at lunch     4/4/4
8. Esports coach whose pros lose to grandma at Mario Kart         4/4/3
9. Data analyst counting biscuit sales on rainy Tuesdays          4/3/4
10. Cybersecurity analyst blaming the password on grandma's fridge 4/3/3

Weaknesses found in the winner on the first maximize pass: the job had no
plain activity verb a grandma would follow, her soup had no business reason
to be reviewed, and the ending said three names without showing one. The
first two fixes are in. Second pass: the abstract ending became the aliases
themselves, ChickenSoupFan1, 2 and 3, so the escalation is a picture instead
of a summary and grandma's laziness with the numbering gets its own laugh.
Third pass checked the rivals once more: a job title such as content
moderator is jargon she would not use, a quoted review would push the line
past 25 words, and dropping after midnight loses the scene. Nothing left
worth changing.
"""

import os
import sys

LINE = (
    "Grandma, I delete fake restaurant reviews online, including the five "
    "stars you gave your cafe's chicken soup after midnight as "
    "ChickenSoupFan1, 2 and 3."
)


def check(line):
    words = line.split()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"gate: {len(line)} characters, need 1 to 200")
    if len(words) > 25:
        raise ValueError(f"judge brief: {len(words)} words, need at most 25")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("judge brief: need exactly one sentence")
    return len(line), len(words)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    chars, words = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(path, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != LINE + "\n":
        raise ValueError("entry.txt on disk differs from the line")
    print(f"{path}: {chars} characters, {words} words, one sentence")
    print(LINE)


if __name__ == "__main__":
    sys.exit(main())
