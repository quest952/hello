#!/usr/bin/env python3
"""Count lines, words and characters in a text file.

Usage:
    python3 text_stats.py sample.txt
    python3 text_stats.py sample.txt --json
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Latin words / numbers, plus each CJK character counts as one word.
WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*|[\u4e00-\u9fff]")


def count_text(text: str) -> dict:
    lines = text.splitlines()
    return {
        "lines": len(lines),
        "non_empty_lines": sum(1 for line in lines if line.strip()),
        "words": len(WORD_RE.findall(text)),
        "characters": len(text),
        "characters_no_spaces": len(re.sub(r"\s", "", text)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Count lines, words and characters in a text file.")
    parser.add_argument("file", help="path to a UTF-8 text file")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1

    stats = count_text(path.read_text(encoding="utf-8", errors="replace"))
    if args.json:
        print(json.dumps(stats, ensure_ascii=False, indent=2))
    else:
        for key, value in stats.items():
            print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
