"""Write the JSON cleanup program (Node.js 22, stdlib only) to /output/entry.txt."""

import os

ENTRY = r'''// Keep first record per id, sort by numeric id, preserve all fields.
// Node.js 22, standard library only.
import { readFileSync } from "node:fs";

const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: Map keeps the first record seen for each id; later
// duplicates are dropped untouched. SameValueZero keys also make
// -0 and 0 the same id, as numeric equality requires.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort survivors numerically (negatives before positives). Compare
// with </> rather than subtraction so ids near the safe-integer
// limit can never round to a wrong sign. Original objects are
// passed through, so every field is preserved exactly.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(sorted) + "\n");
'''


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
