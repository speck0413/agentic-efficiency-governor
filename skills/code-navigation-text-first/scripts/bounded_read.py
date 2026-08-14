#!/usr/bin/env python3
"""Return a small, line-numbered source window without reading it into agent context.

Example: python bounded_read.py . src/main.py --start 40 --end 90
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="repository root used as a safety boundary")
    parser.add_argument("path", help="file path, relative to root or absolute")
    parser.add_argument("--start", type=int, default=1, help="first 1-based line")
    parser.add_argument("--end", type=int, required=True, help="last 1-based line")
    parser.add_argument("--max-lines", type=int, default=160, help="maximum returned lines")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    path = Path(args.path).expanduser()
    path = (root / path).resolve() if not path.is_absolute() else path.resolve()
    if not root.is_dir() or not path.is_file() or not path.is_relative_to(root):
        parser.error("path must be a file beneath root")
    if args.start < 1 or args.end < args.start or args.end - args.start + 1 > args.max_lines:
        parser.error("requested range is invalid or exceeds --max-lines")
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    start = min(args.start, len(lines) + 1)
    end = min(args.end, len(lines))
    output = {"path": str(path.relative_to(root)), "start": start, "end": end, "total_lines": len(lines), "lines": [{"number": number, "text": lines[number - 1]} for number in range(start, end + 1)]}
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
