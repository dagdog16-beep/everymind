#!/usr/bin/env python3
"""Count characters before/after, honestly. Local only, standard library only.

Usage:
    python3 count_chars.py "before text" "after text"
    python3 count_chars.py --before-file a.txt --after-file b.txt

Character count = Python len(text) on the exact string.
If either side is missing, prints "not measured". Never invents a percentage:
a percentage is printed only when both sides were actually counted.
No network, no API key, no server.
"""

import argparse
import sys


def read_side(text, path):
    if text is not None:
        return text
    if path is not None:
        with open(path, encoding="utf-8") as f:
            return f.read()
    return None


def main():
    p = argparse.ArgumentParser(description="Honest before/after character counter.")
    p.add_argument("before", nargs="?", help="before text")
    p.add_argument("after", nargs="?", help="after text")
    p.add_argument("--before-file", help="file containing the before text")
    p.add_argument("--after-file", help="file containing the after text")
    args = p.parse_args()

    before = read_side(args.before, args.before_file)
    after = read_side(args.after, args.after_file)

    if before is None or after is None:
        print("not measured")
        return 0

    b = len(before)
    a = len(after)
    print(f"before: {b} characters")
    print(f"after: {a} characters")
    if b > 0:
        saved = b - a
        print(f"difference: {saved} characters ({saved * 100 / b:.1f}% of before)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
