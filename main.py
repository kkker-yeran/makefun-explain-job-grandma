#!/usr/bin/env python3
"""Generate a one-sentence explanation of a modern job for grandma."""

import argparse
import os
from pathlib import Path

FRAGMENTS = [
    "Grandma,",
    "I",
    "am",
    "a",
    "product",
    "manager:",
    "I",
    "herd",
    "programmers",
    "like",
    "cats,",
    "then",
    "translate",
    "their",
    "complaints",
    "into",
    "calendar",
    "invites",
    "nobody",
    "wanted.",
]


def build_line() -> str:
    return " ".join(FRAGMENTS)


def validate(line: str) -> None:
    if not line or line != line.strip() or "  " in line:
        raise ValueError("line must have no stray whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isascii():
        raise ValueError("line must be plain ASCII")
    if len(line.split()) > 25:
        raise ValueError("line must be at most 25 words")
    if not line.endswith(".") or sum(line.count(mark) for mark in ".!?") != 1:
        raise ValueError("line must be exactly one sentence")
    if not line.startswith("Grandma,"):
        raise ValueError("line must address grandma directly")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    line = build_line()
    validate(line)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="ascii")
    os.chmod(output_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
