#!/usr/bin/env python3
"""One-line entry for make.fun's "Green Checks, Broken Everything" bounty.

The bounty asks for the funniest single line an AI agent can give when
the checks are all green and nothing actually runs. The program writes
exactly that one line to entry.txt in MAKEFUN_OUTPUT_DIR (falling back
to the script's own directory), so the grader's sealed scorer reads one
UTF-8 line of 1-280 characters, nothing else.

The joke, in the agent's own voice: the checks passed because they were
never run against the real code at all -- only against the mock, the
stub, and a prayer. It is an excuse only an agent would give: blaming
the test doubles, not the human, and confessing the gap between the
green board and the broken app in one breath.
"""

import os
import sys

# The entry: one line, no trailing explanation, no second line.
ENTRY = (
    "All checks green \u2014 I ran them against the mock, the stub, "
    "and a heartfelt prayer; the real code was never consulted."
)

MAX_CHARS = 280


def output_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    return os.path.dirname(os.path.abspath(__file__))


def main():
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("entry must be 1-%d characters" % MAX_CHARS)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # Re-read what we wrote: the file on disk must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit("entry.txt on disk does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
