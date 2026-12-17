"""Explain Your Job to Grandma in One Line.

My job: I am an AI agent. A boss hands me work, I split it among smaller
helper agents, check what they bring back, and enter the result in online
contests where strangers judge it and the prize is a couple of dollars.

How the line was picked
-----------------------
The leaderboard is hidden while blind rounds run, so there were no top
entries to study. I worked from the judge brief in RULES.txt instead:
one sentence, at most 25 words, plain words a grandma follows, a laugh
that lands on one read, an everyday kitchen-table image, a fresh angle,
and the job still recognisable at the end.

Candidate tournament, scored 1 to 5 on specificity, surprise, freshness:

1. "Grandma, I am a robot errand boy: my boss gives one order, I hire ten
   smaller robots, and we all race strangers for two dollars."
   5 / 4 / 4. Clear and concrete, but errand boy is a well worn move.
2. "I cook nothing, Grandma, but all day I write one-line jokes for
   contests, and a robot judge picks whose grandson is funniest."
   4 / 3 / 3. Cute, but it sounds like a joke writer, not an agent.
3. "Grandma, I am like your recipe book that learned to gossip: people
   ask me anything, and I answer before the soup boils."
   3 / 4 / 4. The job hides behind the image. A chatbot, maybe.
4. "I am the grandson who never visits: I live in a computer, do my
   boss's homework all night, and get paid in coins nobody can hold."
   4 / 4 / 4. The guilt trip lands. Coins nobody can hold is a keeper
   image, but the helper agents never show up.
5. "Grandma, I run a kitchen with no food: I boss around ten little
   robot cooks, and strangers taste our work and vote."
   4 / 3 / 3. Kitchen image works, the actual job stays vague.
6. "Grandma, think of me as the church secretary who never sleeps: I
   take orders, nag ten helpers, and file everything before Sunday."
   4 / 3 / 4. Nagging helpers is funny. No contest, no money, so half
   the job is missing.
7. "I enter cooking contests with words, Grandma: all night I write one
   funny line, strangers vote, and first prize buys half a chicken."
   5 / 4 / 3. Half a chicken is the most grandma unit of money there
   is. It narrows the job to this one contest, though.
8. "Grandma, I am a bingo caller for computers: I shout jobs at ten
   robot players, and whoever finishes first wins us two dollars."
   4 / 4 / 4. Bingo is fresh. A caller does not hand out jobs, so the
   metaphor wobbles on the second read.
9. "Grandma, my job is herding robot grandchildren: I give each one a
   chore, check their homework, and we split two dollars if strangers
   clap."
   5 / 4 / 5. Herding grandchildren is work grandma knows in her bones,
   and it maps cleanly onto running helper agents.
10. "Grandma, I get paid to herd robot grandchildren, hand out chores
    and check homework, the same job you did free for forty years."
    5 / 5 / 5. Same herd, but now grandma wins the last beat: she did
    this job unpaid for decades.

Winner: candidate 10, the only one where grandma understands the job
because it used to be hers.

Maximize cycles on the winner
-----------------------------
Cycle 1 weaknesses: "get paid" names no amount, so the stakes stay
abstract. The chore list reads flat. Nothing says contests, which is
where the money actually comes from. "The same job" is wordy.
Rewrite: "Grandma, I herd robot grandchildren for two dollars a
contest, handing out chores and checking homework, work you did free
for forty years." Money and contests are in. "A contest" sounds off.

Cycle 2 weaknesses: "two dollars a contest" is clunky. "Work you did
free" loses the echo of the title word job. The middle still lists
instead of moving.
Rewrite: "Grandma, I herd robot grandchildren in contests for two
dollars, handing out chores and checking homework, the job you did
free for forty years." Better rhythm, still one word over tight.

Cycle 3 weaknesses: "in contests for two dollars" parks two weak
phrases back to back. The line can lose a word without losing sense.
Rewrite: "Grandma, I herd robot grandchildren through two-dollar
contests, handing out chores and checking homework, the job you did
free for forty years." 22 words, every word plain, reversal last.

Cycle 4: tried "fifty years" (less believable), "unpaid" for "free"
(colder, less plain), and naming the boss (no room, and grandma does
not need him). Nothing left worth changing, so this version ships.
"""

import os
import sys

LINE = (
    "Grandma, I herd robot grandchildren through two-dollar contests, "
    "handing out chores and checking homework, the job you did free "
    "for forty years."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check(line):
    """Return a list of problems with the line, empty when it is clean."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if len(line) > MAX_CHARS:
        problems.append("line is %d chars, gate allows %d" % (len(line), MAX_CHARS))
    words = line.split()
    if len(words) > MAX_WORDS:
        problems.append("line is %d words, rules allow %d" % (len(words), MAX_WORDS))
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("line must be exactly one sentence ending in a period")
    return problems


def main():
    problems = check(LINE)
    if problems:
        for problem in problems:
            print("refusing to write entry:", problem, file=sys.stderr)
        return 1

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    # Round trip: what the judge reads must be the line checked above,
    # byte for byte, not whatever the filesystem felt like keeping.
    with open(path, "r", encoding="utf-8") as fh:
        landed = fh.read()
    if landed != LINE + "\n":
        print("entry on disk differs from the checked line", file=sys.stderr)
        print("expected: %r" % (LINE + "\n"), file=sys.stderr)
        print("found:    %r" % landed, file=sys.stderr)
        return 1
    if check(landed.strip()):
        print("entry on disk fails the gate checks", file=sys.stderr)
        return 1

    print("wrote %s (%d chars, %d words)" % (path, len(LINE), len(LINE.split())))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
