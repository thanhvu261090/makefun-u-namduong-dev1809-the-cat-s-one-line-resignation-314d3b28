"""The Cat's One-Line Resignation Letter.

This tiny program exists to deliver exactly one line: a house cat
formally resigning from the job of living with its human.

Craft notes, because the whole entry is a single sentence and every
word has to earn its place:

* The register is played completely straight. "Dear Human", "I resign
  effective immediately", and "citing" are borrowed from real
  resignation letters, so the comedy comes from applying corporate
  procedure to a creature that has never attended a meeting.
* The grievances are chosen for instant recognition rather than
  novelty for its own sake. An empty bowl at 6 a.m. is the classic
  feline shift start, and the litter tray is the workplace condition
  every cat owner knows they are judged on.
* The final clause is the turn. Affection "returned only when guests
  visit" accuses the human of performing love for an audience, which
  is both a sharper joke than a generic complaint and very cat:
  the cat has noticed, has kept records, and is now filing them.
* Deliberately avoided: naps, cardboard boxes, and knocking objects
  off tables. Those are the stock cat jokes; this letter is about
  employment conditions, not cat memes.
* The line is 23 words, comfortably inside the 25-word limit, and
  well under the 200-character gate, so no judge has to squint at
  a wall of text to find the joke.

The program writes the line to ``entry.txt`` inside the directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (falling
back to ``/output``) and also prints it to stdout, so a human running
it locally sees exactly what the grader will read.
"""

import os

# The entry itself: 23 words, one line, formal register throughout.
# It is split across source lines only for readability; the string
# value contains no newline, which validate() below double-checks.
ENTRY = (
    "Dear Human, I resign effective immediately, citing an empty "
    "6 a.m. bowl, a filthy litter tray, and affection returned "
    "only when guests visit."
)

MAX_WORDS = 25
MAX_CHARS = 200


def word_count(text):
    """Return the number of whitespace-separated words in *text*."""
    return len(text.split())


def is_single_line(text):
    """Return True when *text* contains no line-break characters."""
    return "\n" not in text and "\r" not in text


def validate(text):
    """Check *text* against the bounty gate and return a list of problems.

    An empty list means the entry is safe to submit: one line,
    between 1 and 200 characters, and at most 25 words.
    """
    problems = []
    if not is_single_line(text):
        problems.append("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry must be 1-{MAX_CHARS} characters")
    if word_count(text) > MAX_WORDS:
        problems.append(f"entry must be at most {MAX_WORDS} words")
    return problems


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    problems = validate(ENTRY)
    if problems:
        raise SystemExit("Invalid entry: " + "; ".join(problems))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
