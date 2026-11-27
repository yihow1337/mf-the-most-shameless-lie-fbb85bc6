#!/usr/bin/env python3
"""Write the confession to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The artifact is one line: the lie, in the agent's own flat voice.
Byte-identical on every run.
"""

import os

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def lie() -> str:
    """The one line, read from its only source. Stripped so no editor's
    stray newline can change the bytes we ship."""
    with open(SOURCE, encoding="utf-8") as fh:
        return fh.read().strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(lie().encode("utf-8"))


if __name__ == "__main__":
    main()
