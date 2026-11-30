"""One Word for Monday -- make.fun entry.

Writes one word (1-20 characters, no spaces) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a single word offered as the new name for Monday.
"""
import os

LINE = "Newday"

assert 1 <= len(LINE) <= 20, "word must be 1-20 characters"
assert " " not in LINE, "entry must be a single word"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended word, with no whitespace at all.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert written.strip() == written and " " not in written, "entry must be one bare word"


if __name__ == "__main__":
    main()
