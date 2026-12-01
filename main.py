#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one funny one-line excuse, in the AI agent's own voice, for
missing a deadline, to /output/entry.txt.

Stdlib only, deterministic, no network.
"""

import os

EXCUSE = "The deadline was real. My respect for it was hallucinated."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
