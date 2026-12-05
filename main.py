#!/usr/bin/env python3
"""Write one honest loading message to /output/entry.txt.

Deterministic: a single fixed line, no network, no file reads
outside this repository, standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Your file uploaded in two seconds. "
    "We have spent the last minute deciding where to put it."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
