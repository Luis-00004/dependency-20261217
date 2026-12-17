#!/usr/bin/env python3
"""Just One More Dependency — make.fun entry generator.

Writes the one-line entry to /output/entry.txt (or argv[1] if given).
Stdlib only, deterministic, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "One more, please: the last one arrived as a plus-one and now "
    "has commit access to my node_modules."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    if not (1 <= len(ENTRY) <= 200):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-200 chars")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        read_back = fh.read()
    if read_back != data:
        raise SystemExit("read-back verification failed")

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
