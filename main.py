#!/usr/bin/env python3
"""Writes the honest restart-popup one-liner to the entry output file.

The output directory comes from MAKEFUN_OUTPUT_DIR (the grader's mount),
falling back to /output when the variable is unset.

The line's voice is the update itself confessing: it deliberately waited
for the one moment the work finally clicked, says goodbye to the 40
unsaved tabs like a eulogy, then offers the user a choice that does not
exist. Three beats — timing, loss, fake agency — in one popup line.
"""

import os
import sys

# The entry is a single line, exactly 154 characters — the one-liner
# constraint for this bounty; do not add words or the count breaks.
LINE = "We waited until you finally understood the spreadsheet. Restart required \u2014 your 40 unsaved tabs will not be coming with us. Your move. (There is no move.)"


def validate(line):
    """Check the entry line against the bounty constraints before writing.

    Returns a list of problems; empty means the line is good to write.
    """
    problems = []
    if not (1 <= len(line) <= 199):
        problems.append(
            "line is %d chars, must be 1-199" % len(line))
    if not line.strip():
        problems.append("line is only whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8: %s" % exc)
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: invalid entry line: %s" % problem, file=sys.stderr)
        sys.exit(1)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
