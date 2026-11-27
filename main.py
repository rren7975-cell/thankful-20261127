"""Deliver entry.txt for the make.fun 'Make the AI judge feel thankful' bounty.

Reads entry.txt next to this file and writes it unchanged to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Standard library only,
no network, deterministic: the same bytes every run.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    # Gate self-check (the sealed scorer requires 1-1000 code points,
    # not only white space). Fail loudly instead of shipping a bad file.
    if not (1 <= len(text) <= 1000):
        print(f"entry.txt has {len(text)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
