#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to /output/entry.txt."""
import os

ENTRY = (
    "Formula: [Name], [trigger]: how [peer] got [result] in [time]?\n"
    "Example: Maya, Northwind's Berlin warehouse opening: how Atlas got "
    "38% fewer late dispatches in 6 weeks?"
)


def main():
    # Gate: 1-280 characters; brief: under 40 words total.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
