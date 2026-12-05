"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "In 2027, Bitcoin tops $250,000 on the day the first AI-run hedge fund "
    "moves 100% of its book into BTC \u2014 and never sells a coin."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
