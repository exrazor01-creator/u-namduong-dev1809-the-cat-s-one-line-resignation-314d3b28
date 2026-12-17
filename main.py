"""The Cat's One-Line Resignation Letter -- make.fun entry.

Gate (RULES.txt): write UTF-8 text of 1 to 200 characters, not only
white space, to /output/entry.txt. Task: one line, at most 25 words,
in which a house cat formally resigns its job of living with its human.
The judge brief rewards, in order: on-subject formal resignation, the
sharpest laugh, relatability (feeding, litter, 6 a.m. yowling, ignored
affection), originality over stock cat jokes (naps, boxes, knocking
things off tables), and formal-register craft played straight.

Draft candidates considered, with honest criticism:

1. "Dear Management, I resign effective immediately: the 6 a.m. yowling
   was overtime, the litter box was unpaid, and you still called it
   'free rent.'"
   Critique: solid formal voice and two relatable frictions, but 6 a.m.
   yowling plus litter is exactly the pairing half the field will file;
   the rent sting is good, not surprising.

2. "Dear Human, I resign: you called the vet 'a surprise trip,' the
   carrier 'my room,' and my 4 a.m. zoomies 'a behavioral concern.'"
   Critique: the lying-about-the-vet list is very relatable and lands
   fast, but it reads as a complaint list more than a resignation, and
   zoomies is a well-worn cat-comedy word.

3. "Please accept my resignation: I was hired for companionship, yet my
   duties expanded to bathroom supervision, keyboard warming, and being
   photographed asleep."
   Critique: clean formal register and specific duties; the final item
   is a gentle smile rather than a punchline, and keyboard warming is
   a common meme.

4. "I hereby resign: nine years of ignoring you professionally, and you
   have promoted a Roomba that screams and eats my hair."
   Critique: fresh antagonist and a real turn, but the Roomba steals
   focus from the human the cat is resigning from, and owners without
   one feel it less.

5. "I resign effective immediately; handover notes: feed the houseplant
   you talk to, scoop nothing, and the 6 a.m. screaming was your
   performance review."
   Critique: handover-notes framing is funny and formal, but three
   jokes in 23 words crowds the landing; the performance-review sting
   deserves its own line.

6. "Effective immediately, I resign: the job promised nine lives, but
   I've spent eight waiting outside a closed bathroom door."
   Critique: the nine-lives premise is turned into a grievance only a
   house cat could file -- original, deadpan, one clean turn. Weakness:
   no addressee, so it reads slightly less like a letter, and "waiting"
   is passive where a cat would act.

Chosen line: candidate 6, sharpened. "Dear Management" supplies the
formal letterhead and the employer joke in two words; "scratching"
replaces "waiting" with the exact, audible thing cats do at a closed
bathroom door; "your" pins the blame on the human being resigned from.
It avoids every stock prop the judge brief names (naps, boxes, knocking
things off tables) and the feeding/litter/6 a.m. trio the field will
crowd, while staying instantly recognisable to anyone who has ever
tried to use a bathroom alone in a cat's house.

Revision pass (re-reading against the judge brief, criteria in order):
the first version ended "...scratching outside your closed bathroom
door." Its weakness is structural: the nine/eight arithmetic is set up
and never paid off -- the ninth life dangles -- and the sentence ends
on the flattest word in it ("door"), so the laugh peaks mid-line and
trails off. Variants tested at the 25-word cap:

A. "...nine lives were promised, eight were spent scratching at your
   bathroom door, and I won't die on the ninth."
   Darker sting, but two passive constructions ("were promised/were
   spent") blunt the formal voice, and fitting it in costs "closed"
   and the employment frame "this job".
B. "...eight went to scratching at your bathroom door while you
   pretended not to hear."
   Adds the ignored-affection friction the brief names, but ends on an
   explanation instead of a punchline and still never pays off the
   ninth life.
C. "...this job promised nine lives, I've spent eight scratching
   outside your closed bathroom door, and the ninth is mine."
   Keeps every strength of the original (letterhead, "this job",
   "closed", active verbs) and closes the arithmetic with a possessive
   sting in the final three words -- the cat is not just quitting, it
   is repossessing its last life. That is the deadpan turn criterion 2
   asks for, in a voice only a cat would use (criterion 5).

C adopted: exactly 25 words, 164 characters, three beats
(promised / spent / mine) with the punchline last.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "Dear Management, I resign effective immediately: this job promised "
    "nine lives, I've spent eight scratching outside your closed "
    "bathroom door, and the ninth is mine."
)

MAX_WORDS = 25
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Enforce the gate and the task limits; raise ValueError if broken."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must be a single line without control characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(
            "entry must be 1 to %d words, got %d" % (MAX_WORDS, len(words))
        )
    # The resignation itself must be explicit, not merely implied, and
    # must be a real word -- not a substring hiding inside another word.
    if not re.search(r"\bresign(?:s|ed|ing|ation)?\b", line, re.IGNORECASE):
        raise ValueError("entry must formally resign")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main():
    line = validate(LINE)
    # ENTRY_OUTPUT exists only so the entry can be tested locally the way
    # the grader runs it; with it unset the program writes the gate path.
    output = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
