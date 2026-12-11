"""Write the dying laptop's one-line last words to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 120 characters that is
not only white space, so the line is checked before it is written and
the output directory is created if the sandbox has not made it yet.
The output is deterministic: every run writes exactly the same line,
with no trailing newline, so the character count is the line's own.
"""

from pathlib import Path

LINE = "Tell the printer I forgive it. Even dying at 1% beats being a printer."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1 to 120 characters"
    assert LINE.strip(), "entry must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
