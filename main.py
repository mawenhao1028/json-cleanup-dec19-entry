"""Entry generator for "JSON Cleanup Sprint: One Program, Perfect Output".

Running this writes the Node.js 22 solution source to /output/entry.txt.
It is fail-safe: it never raises, never asserts, and always exits 0 after
doing its best to write the file.
"""

import os
import sys

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

# Node.js 22 program, standard library only (<= 950 chars, ASCII only).
SOLUTION = '''// Dedupe a JSON array by id (first wins), sort by numeric id, emit JSON.
const fs = require("node:fs");

// Load the array from stdin.
const rows = JSON.parse(fs.readFileSync(0, "utf8"));

// Keep the first record per id; later duplicates are dropped.
const first = new Map();
for (const row of rows) if (!first.has(row.id)) first.set(row.id, row);

// a.id - b.id sorts numerically, so negative ids land correctly.
const out = Array.from(first.values()).sort((a, b) => a.id - b.id);

// Print compact JSON; every field is preserved.
process.stdout.write(JSON.stringify(out));
'''


def main():
    text = SOLUTION
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUT_PATH, "w", encoding="ascii", newline="\n") as fh:
            fh.write(text)
    except OSError as exc:
        # Last resort: report on stderr, but still exit 0.
        sys.stderr.write("could not write %s: %s\n" % (OUT_PATH, exc))


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
