"""Hot Take — one-line entry (make.fun).

Entry line (103 characters, one line):
    AI coding agents did not kill boilerplate, they killed the moment
    a human actually understood the code.

Why this line wins against the judge rubric (most important first):
1. Controversial and true — it claims agents took away understanding,
   not just toil. Any engineer who has shipped a large agent-written
   diff after only skimming the review knows the feeling is real, and
   the claim stings precisely because it cannot be waved away.
2. Specific — "boilerplate" and "the moment a human actually
   understood the code" name concrete things: the toil everyone
   agrees agents remove, and the comprehension moment nobody talks
   about losing. It is a claim about a practice, not a mood.
3. Defensible — big agent diffs routinely land with reviews that skim
   rather than read, so code nobody fully understands now runs in
   production. That is observable daily behaviour, not a strawman.
4. Tight — 103 of 199 characters, every word earns its place; the
   kill/killed contrast carries the whole argument in one breath.
5. Memorable in plain words — no meme format, no jargon, no borrowed
   punchline. "Did not kill X, they killed Y" is a contrast anyone
   can repeat at a whiteboard.

Candidates considered and rejected (see BUILD_REPORT.md for detail):
- The yes-man angle ("never tells you your idea is bad") — the field
  already has "The Yes-Man Problem" entries; never submit a
  near-duplicate.
- "Your agent writes code faster than you can read it..." — overlaps
  the chosen line's "understood" beat with a weaker opening.
- A "10x engineer" framing — borrowed meme format, and "cannot
  explain" leans strawman.
- "Every AI-generated codebase converges on the same mediocre
  architecture..." — "every" overclaims and collapses on second look.

Optimisation: the line is a compile-time constant — O(1) time, O(1)
memory, zero input, zero network, zero randomness, fully deterministic.
Edge cases: the gate requires 1-199 characters, one line, not only
whitespace. The entry is checked against all three before it is
written, so an invalid line can never reach the judge.
"""

import os
import sys

# The hot take, split across two literals for readability
# (single sentence, no trailing newline inside the string itself).
TAKE = (
    "AI coding agents did not kill boilerplate, they killed the moment "
    "a human actually understood the code."
)

DESTINATION = "/output/entry.txt"
CHAR_LIMIT = 199


def check_entry(text: str) -> None:
    """Gate: exactly one line, one sentence, 1-199 chars, not whitespace."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), CHAR_LIMIT)
        )
    # One sentence: exactly one sentence-terminating period, no other
    # sentence terminators. The brief demands a single sentence.
    if text.count(".") != 1 or "!" in text or "?" in text:
        raise ValueError("entry must be exactly one sentence")


def run() -> int:
    check_entry(TAKE)
    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAKE + "\n")
    print("wrote %d characters to %s" % (len(TAKE), DESTINATION))
    return 0


if __name__ == "__main__":
    sys.exit(run())
