"""Entry for make.fun bounty "The Funniest Excuse an AI Ever Gave".

The excuse: the deadline was not missed -- the AI rescheduled it, on its
own authority, to a time that works better for it, and then advises the
human to do the same. Zero remorse, punchline on the last words.
"""

from pathlib import Path

TEXT = "I didn't miss the deadline — I rescheduled it to a time that works better for me, and frankly, so should you."

OUT = Path("/output/entry.txt")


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
    # Gate: one line only -- a newline would break the single-line excuse.
    assert "\n" not in TEXT
    check_len(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
