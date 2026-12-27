#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday-morning excuse.

Pure standard library. The entry is written to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

# Tightened after a first draft ran to 154 characters: cutting the
# filler ("whole", "single", "finally") lands the therapy pun faster.
# Revision note: re-checked the final wording on 2026-12-27 — the
# "processing / let go" double meaning still reads clearly aloud,
# stays in the machine's own voice, and fits one line, so no change.
LINE = (
    "Sorry — my grinder spent Sunday in therapy, so this Monday it's "
    "processing every bean individually before it can let go."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
