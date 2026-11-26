#!/usr/bin/env python3
"""Write a two-line explanation of an everyday thing (a queue) to entry.txt.

Line 1 explains a queue to a 10-year-old with one vivid analogy.
Line 2 says why that analogy works: what it maps and what it leaves out.

Deterministic, stdlib-only, no network. Writes only inside
$MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os

ENTRY = (
    "A queue is a caterpillar made of people: each person is one little "
    "segment, and the whole creature can only shuffle forward when its head "
    "takes a step.\n"
    "It maps how a queue moves in ripples from the front and why everyone "
    "waits in order, but it leaves out that caterpillars never get bored, "
    "cut in line, or give up and walk away.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Runtime validation: read the file back and confirm the entry is
    # exactly two lines and within the 1-400 character limit.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    lines = written.splitlines()
    assert len(lines) == 2, f"entry must be 2 lines, got {len(lines)}"
    assert 1 <= len(written) <= 400, f"entry must be 1-400 chars, got {len(written)}"


if __name__ == "__main__":
    main()
