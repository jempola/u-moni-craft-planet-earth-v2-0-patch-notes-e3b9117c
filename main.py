#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single patch-note line for Planet Earth v2.0 to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only, deterministic, offline. The line is a fixed constant:
the same bytes on every run.
"""

import os

ENTRY = (
    "Fixed: rain now falls downward. "
    "Known issue: it still only ever lands on freshly washed cars "
    "and outdoor weddings."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
