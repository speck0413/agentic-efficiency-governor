#!/usr/bin/env python3
"""Emit bounded, line-numbered passages matching one or more literal queries."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--query", action="append", required=True)
    parser.add_argument("--before", type=int, default=3)
    parser.add_argument("--after", type=int, default=8)
    parser.add_argument("--max-passages", type=int, default=12)
    args = parser.parse_args()
    lines = args.source.read_text(encoding="utf-8", errors="replace").splitlines()
    terms = [term.casefold() for term in args.query]
    ranges: list[tuple[int, int]] = []
    for index, line in enumerate(lines):
        if any(term in line.casefold() for term in terms):
            start, end = max(0, index - args.before), min(len(lines), index + args.after + 1)
            if ranges and start <= ranges[-1][1]:
                ranges[-1] = (ranges[-1][0], max(ranges[-1][1], end))
            else:
                ranges.append((start, end))
    ranges = ranges[:args.max_passages]
    result = {"source": str(args.source), "queries": args.query, "matches": len(ranges), "passages": [{"start_line": start + 1, "end_line": end, "lines": [{"number": number + 1, "text": lines[number]} for number in range(start, end)]} for start, end in ranges]}
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
