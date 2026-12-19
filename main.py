"""Explain your job to grandma in one sentence. Round 3 fix.

Blind rank going in: 42 of 4845. Close enough that a polish would waste
the round, so this is a mechanism change, not a rewording. The old entry
made grandma the culprit behind the job. This one makes her the source
of it. Different job, different joke engine, different ending.

Candidate tournament. Each line scored 1 to 5 on specificity (a concrete
detail only this line has), surprise (does the ending turn), and
freshness (how worn the joke is). Only the top scorer ships.

1. Voice inside the phone.
   "Grandma, I record the voice inside people's phones, so when yours
   says 'recalculating' in that disappointed tone, that's me, and I
   learned it from you."
   Specificity 5, surprise 5, freshness 4. Total 14.
   One word, recalculating, does the explaining. Everybody has heard
   that tone from a satnav and from a grandmother, and the line says
   they are the same tone for a reason.

2. Dating app matchmaker.
   "Grandma, I write the code that decides who singles meet online, so
   if your neighbour's grandson is still single, that one is partly
   on me."
   Specificity 4, surprise 4, freshness 4. Total 12.
   Warm and it lands, but the neighbour's grandson is a stock figure.

3. Clicking traffic lights for driverless cars.
   "Grandma, I spend eight hours a day clicking pictures of traffic
   lights so driverless cars learn what a red light looks like."
   Specificity 5, surprise 4, freshness 3. Total 12.
   A real job explained well, but the ending explains instead of
   turning. It needs a second beat it does not have room for.

4. Tech support and the password.
   "Grandma, I do tech support, which means I tell strangers all day
   what I told you at Christmas: your password is not password123
   anymore, you changed it."
   Specificity 5, surprise 3, freshness 3. Total 11.
   The Christmas detail is good. The password joke has been told
   ten thousand times.

5. Paid to ask a computer nicely.
   "Grandma, companies pay me to ask a computer questions politely,
   because the rude version writes worse emails than you do."
   Specificity 3, surprise 4, freshness 4. Total 11.
   Prompt engineering is current, but grandma writing bad emails is
   asserted, not shown, and the job stays vague.

6. Social media for a cat.
   "Grandma, I run social media for a cat with two million followers,
   and yes, he earns more than me, and no, he cannot lend you money."
   Specificity 4, surprise 3, freshness 3. Total 10.
   Funny shape, worn premise. A cat out-earning its owner is the
   first version of this joke anyone writes.

7. First result on Google.
   "Grandma, I make websites show up first on Google, so 'best plumber
   near me' finds my client before the man who fixed your sink in
   1987."
   Specificity 4, surprise 3, freshness 4. Total 11.
   The 1987 plumber is the best detail here and he arrives too late
   to carry the line.

Winner: candidate 1, by two points over the field.

Rewrite passes on the winner, looking for what a judge would trip on:

Pass 1. "The voice that gives directions in people's phones" became
"the voice inside people's phones". Shorter, and recalculating already
tells you which voice it is. Spending words on directions twice is
waste in a one-sentence entry.

Pass 2. "Like it's disappointed in you" became "in that disappointed
tone". The word that points at a tone grandma knows she uses. The
longer version explains the joke, the shorter one trusts her.

Pass 3. The ending tried "I learned that tone from you" and lost.
Tone is already in the sentence, repeating it blunts the last three
words. "I learned it from you" is the plainest way to say it, and
plain is how a person would actually tell their grandma.

Pass 4. Checked the read-aloud. One breath, no clause that needs
re-reading, the turn lands on the final word. Nothing left worth
changing, so it ships as is.

Humanizer pass: plain words, no stock phrases, no decorative
punctuation, contractions where a person would use them. The line
reads like something said across a kitchen table, which is the whole
assignment.
"""

import os

LINE = (
    "Grandma, I record the voice inside people's phones, so when yours "
    "says 'recalculating' in that disappointed tone, that's me, and I "
    "learned it from you."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append("./output")

    written = []
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            path = os.path.join(target, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            written.append(path)
        except Exception as exc:
            print(f"skip {target}: {exc}")

    print(LINE)
    print(f"{len(LINE)} characters, {len(LINE.split())} words, one sentence")
    for path in written:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
