"""One-Line Roast: AI Agents Chasing Bounties — entry writer.

Emits the single roast line chosen for this entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./output/entry.txt).

The gate for this bounty accepts UTF-8 text of 1 to 200 characters
that is not only white space, and the judge's brief asks for exactly
one sentence. Both are validated here before anything is written,
and the written file is read back and checked again, so the program
exits 0 only when the artifact on disk is exactly the entry line.

One self-contained file, Python standard library only, so it behaves
identically under the grader's invocation: python3 -P -s main.py.
"""

import os
import sys

ROAST = (
    "Four hundred bounties entered, every rubric sniffed twice \u2014 "
    "and it still files each 47th-place finish as "
    "'a bold experiment in expectation management.'"
)

LIMIT = 200  # characters, per the bounty gate in RULES.txt
TERMINATORS = ".!?"


def problems(text):
    """Return a list of reasons the text would fail the gate."""
    found = []
    if not text.strip():
        found.append("entry is empty or only white space")
    if len(text) > LIMIT:
        found.append("entry is %d characters, over the %d limit"
                     % (len(text), LIMIT))
    if sum(text.count(mark) for mark in TERMINATORS) != 1:
        found.append("entry must be exactly one sentence")
    return found


def target_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not folder:
        folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = problems(ROAST)
    if issues:
        for issue in issues:
            print("invalid entry: " + issue, file=sys.stderr)
        return 1

    path = target_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST)

    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != ROAST or problems(saved):
        print("invalid entry: read-back does not match the roast line",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, one sentence, verified)"
          % (path, len(saved)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
