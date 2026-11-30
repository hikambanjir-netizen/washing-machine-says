"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line from the washing machine to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: smug, defensive, and unmistakably a washing machine's --
it owns the missing sock and turns the blame back on the household.
Pure standard library; deterministic.
"""

import os

LINE = "I ate one sock. One. And now I'm the villain in a house full of people who can't count to two."

MIN_CHARS = 1
MAX_CHARS = 280


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and verify: single line, UTF-8, inside the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt content mismatch"
    assert written.strip() == line, "entry.txt has stray whitespace"
    print(line)
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
