#!/usr/bin/env python3
"""Append transparent per-job measurements; values are never inferred."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


FIELDS = ("fresh_input_tokens", "reused_input_tokens", "cached_input_tokens", "output_tokens", "model_calls", "retries", "human_repair_minutes")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("record", "summary"))
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--job-id")
    for field in FIELDS:
        parser.add_argument(f"--{field.replace('_', '-')}", type=float)
    args = parser.parse_args()
    log = args.state_dir / "job-measurements.jsonl"
    if args.command == "summary":
        records = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        totals = {field: sum(record.get(field) or 0 for record in records) for field in FIELDS}
        print(json.dumps({"jobs": len(records), "totals": totals}, indent=2))
        return 0
    if not args.job_id:
        parser.error("record requires --job-id")
    args.state_dir.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": datetime.now(timezone.utc).isoformat(), "job_id": args.job_id, **{field: getattr(args, field) for field in FIELDS}}
    with log.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record) + "\n")
    print(json.dumps(record, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
