#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Draft notes (why this line, for this bounty only):
- The brief wants a formal resignation, played straight, from a
  house cat quitting its job of living with its human, in one
  line of at most 25 words, left like a note on the counter.
- "Dear Management" opens in office register at once: the human
  is demoted from owner to middle management, which is exactly
  how a cat already sees the arrangement.
- "Effective immediately" is the classic resignation phrase and
  the cat offers no notice period, because of course it doesn't.
- The grievances are a charge sheet in threes, the rhythm a
  real resignation letter uses when it stops being polite.
- Rationed tuna is the feeding complaint every owner knows:
  the bowl is measured, the cat has filed this under theft.
- Closed bathroom doors are the deeper insult. A cat locked
  out of a room it never wanted is a cat denied jurisdiction.
- The sting is the rent: the cat did pay, in the only currency
  it has, one dead mouse, and management rejected the payment.
- Writing "one (1)" borrows contract language, so the mouse
  reads like an itemised invoice the human refused to honour.
- "Paid in full" is the final sting: rejected or not, the cat
  considers the account settled and itself free to leave.
- No naps, no boxes, no knocking things off tables: the judge
  brief calls those stock, so the joke stays on rent and doors.
- It lands on first reading, needs no explaining, and leaves
  the owner glancing at their own cat's last "gift".
"""

import os
import sys

# The resignation itself: one line, formal register, cat logic.
LINE = (
    "Dear Management, I resign effective immediately: you ration "
    "the tuna, close bathroom doors, and rejected my rent\u2014"
    "one (1) dead mouse, paid in full."
)

MAX_CHARS = 200  # the gate: /output/entry.txt is 1 to 200 characters
MAX_WORDS = 25  # the brief: a single line of at most 25 words


def check(line: str) -> str:
    """Gate self-check, run before anything is written."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    words = line.replace("\u2014", " ").split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    line.encode("utf-8")  # the gate wants UTF-8 text
    return line


def output_path() -> str:
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars, {len(line.replace(chr(8212), ' ').split())} words to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
