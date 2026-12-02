"""Adulthood, Reviewed in One Sentence.

Writes a single original one-line review of adulthood to entry.txt.
Pure standard library, fully deterministic: the same sentence every run.
"""

import os
import stat

SENTENCE = (
    "Adulthood is paying full price for the toys you once begged for, "
    "then selling them to pay the bills."
)


def validate(line: str) -> None:
    """Enforce the one-line review constraints."""
    if not line:
        raise ValueError("review must not be empty")
    if len(line) > 140:
        raise ValueError("review exceeds 140 characters")
    if line != line.strip():
        raise ValueError("review has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("review contains control characters")
    if "  " in line:
        raise ValueError("review contains double spaces")


def main() -> None:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(SENTENCE)


if __name__ == "__main__":
    main()
