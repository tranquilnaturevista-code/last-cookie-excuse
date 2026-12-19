"""Last Cookie Excuse: write one funny excuse line to entry.txt.

The bounty asks for a single line of at most 120 characters: the
funniest excuse for eating the last Christmas cookie. The line below
leans on a noble motive with a twist -- eating it was not greed, it
was covering for Santa, because a leftover cookie would be evidence
he never showed up. Short, plain English, no pun.
"""

import os
import sys

LINE = (
    "I ate the last one to protect Santa: "
    "a leftover cookie proves he never showed."
)


def main() -> int:
    # Gate checks mirroring the bounty rules: 1-120 characters,
    # not whitespace-only, single line.
    if not 1 <= len(LINE) <= 120:
        print(f"line length {len(LINE)} outside 1-120", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is whitespace only", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # UTF-8, exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
