#!/usr/bin/env python3
"""Write entry.txt: a Node.js program that cleans a JSON record list.

The program keeps the first record for each id, sorts the survivors by
numeric id ascending, and prints the resulting JSON array.
"""

import os

ENTRY_TEXT = '''const fs = require("fs");

// Read the whole input: a JSON array of record objects.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// Keep the first record seen for each id; later duplicates are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically by id, so negatives and large safe integers
// order by value rather than by their text form. Comparing with
// < and > avoids subtraction, which can lose precision near
// Number.MAX_SAFE_INTEGER.
function compareById(left, right) {
  if (left.id < right.id) return -1;
  if (left.id > right.id) return 1;
  return 0;
}
const survivors = Array.from(firstById.values());
survivors.sort(compareById);

// Write exactly the JSON array; every field is preserved as parsed.
process.stdout.write(JSON.stringify(survivors) + "\\n");
'''


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
