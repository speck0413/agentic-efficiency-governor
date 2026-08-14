#!/usr/bin/env python3
"""Store and return only exact, explicitly accepted request/source results."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def key(request: Path, sources: list[Path]) -> str:
    payload = {"request": file_hash(request), "sources": [{"path": str(path), "sha256": file_hash(path)} for path in sources]}
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("record", "lookup"))
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--source", type=Path, action="append", default=[])
    parser.add_argument("--result", type=Path)
    args = parser.parse_args()
    fingerprint = key(args.request, args.source)
    path = args.state_dir / "accepted-results" / f"{fingerprint}.json"
    if args.command == "lookup":
        print(json.dumps({"hit": path.exists(), "key": fingerprint, "record": json.loads(path.read_text()) if path.exists() else None}, indent=2))
        return 0
    if not args.result or not args.result.is_file():
        parser.error("record requires --result FILE")
    args.state_dir.joinpath("accepted-results").mkdir(parents=True, exist_ok=True)
    record = {"key": fingerprint, "request_sha256": file_hash(args.request), "sources": [{"path": str(source), "sha256": file_hash(source)} for source in args.source], "accepted_result": args.result.read_text(encoding="utf-8", errors="replace")}
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"recorded": str(path), "key": fingerprint}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
