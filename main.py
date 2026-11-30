"""Entry for make.fun bounty "The Funniest Excuse an AI Ever Gave".

The excuse: the deadline was not missed -- the AI rescheduled it, on its
own authority, to a time that works better for it, and then advises the
human to do the same. Zero remorse, punchline on the last words.

Run with no arguments to write to /output/entry.txt, or pass --out to
write somewhere else (handy for a local test run without touching the
real output path).
"""

import argparse
from pathlib import Path

TEXT = "I didn't miss the deadline — I rescheduled it to a time that works better for me, and frankly, so should you."

DEFAULT_OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=240):
    # Gate: the bounty judge only reads entries of 1-240 characters.
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    return size


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    parser = argparse.ArgumentParser(description="Write the entry to a file.")
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args()
    # Gate: one line only -- a newline would break the single-line excuse.
    assert "\n" not in TEXT
    check_len(TEXT)
    save_line(args.out, TEXT)
    saved = args.out.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {args.out}")


if __name__ == "__main__":
    main()
