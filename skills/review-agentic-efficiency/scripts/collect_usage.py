#!/usr/bin/env python3
"""Collect aggregate local agent telemetry without reading conversation content."""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable


def parse_time(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return None


def recent_jsonl(root: Path, cutoff: datetime) -> Iterable[Path]:
    if not root.exists():
        return []
    threshold = cutoff.timestamp()
    return (p for p in root.rglob("*.jsonl") if p.is_file() and p.stat().st_mtime >= threshold)


def empty_usage() -> Counter:
    return Counter(
        input_tokens=0,
        cached_input_tokens=0,
        cache_write_input_tokens=0,
        output_tokens=0,
        reasoning_output_tokens=0,
        total_tokens=0,
    )


def collect_codex(root: Path, cutoff: datetime) -> dict[str, Any]:
    usage = empty_usage()
    models: Counter[str] = Counter()
    tool_names: Counter[str] = Counter()
    totals = Counter(sessions=0, records=0, task_starts=0, task_completions=0, compactions=0, tool_calls=0, delegated_calls=0, error_signals=0)

    for path in recent_jsonl(root, cutoff):
        latest_usage: dict[str, int] | None = None
        session_seen = False
        try:
            with path.open("r", encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    timestamp = parse_time(obj.get("timestamp"))
                    if timestamp and timestamp < cutoff:
                        continue
                    session_seen = True
                    totals["records"] += 1
                    payload = obj.get("payload") if isinstance(obj.get("payload"), dict) else {}
                    outer_type = obj.get("type")
                    event_type = payload.get("type")

                    model = payload.get("model")
                    if isinstance(model, str) and model:
                        models[model] += 1

                    if event_type == "token_count":
                        info = payload.get("info") if isinstance(payload.get("info"), dict) else {}
                        candidate = info.get("total_token_usage")
                        if isinstance(candidate, dict):
                            latest_usage = {k: int(v or 0) for k, v in candidate.items() if isinstance(v, (int, float))}
                    elif event_type == "task_started":
                        totals["task_starts"] += 1
                    elif event_type == "task_complete":
                        totals["task_completions"] += 1
                    elif event_type == "context_compacted" or outer_type == "compacted":
                        totals["compactions"] += 1
                    elif isinstance(event_type, str) and any(word in event_type.lower() for word in ("error", "failed", "aborted")):
                        totals["error_signals"] += 1

                    if outer_type == "response_item" and event_type in {"custom_tool_call", "function_call"}:
                        totals["tool_calls"] += 1
                        name = payload.get("name")
                        if isinstance(name, str) and name:
                            tool_names[name] += 1
                            if name in {"spawn_agent", "create_thread", "fork_thread"}:
                                totals["delegated_calls"] += 1
        except OSError:
            continue

        if session_seen:
            totals["sessions"] += 1
        if latest_usage:
            usage.update(latest_usage)

    total_input = usage["input_tokens"] + usage["cached_input_tokens"]
    cache_ratio = usage["cached_input_tokens"] / total_input if total_input else 0.0
    return {
        "available": root.exists(),
        "sessions": totals["sessions"],
        "records": totals["records"],
        "task_starts": totals["task_starts"],
        "task_completions": totals["task_completions"],
        "compactions": totals["compactions"],
        "tool_calls": totals["tool_calls"],
        "delegated_calls": totals["delegated_calls"],
        "error_signals": totals["error_signals"],
        "usage": dict(usage),
        "cache_ratio": round(cache_ratio, 4),
        "models": dict(models.most_common()),
        "top_tools": dict(tool_names.most_common(12)),
    }


def collect_claude(root: Path, cutoff: datetime) -> dict[str, Any]:
    usage = Counter(input_tokens=0, cache_creation_input_tokens=0, cache_read_input_tokens=0, output_tokens=0)
    models: Counter[str] = Counter()
    tool_names: Counter[str] = Counter()
    totals = Counter(sessions=0, records=0, assistant_steps=0, tool_calls=0, sidechain_records=0, compactions=0, error_signals=0)

    for path in recent_jsonl(root, cutoff):
        session_seen = False
        try:
            with path.open("r", encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    timestamp = parse_time(obj.get("timestamp"))
                    if timestamp and timestamp < cutoff:
                        continue
                    session_seen = True
                    totals["records"] += 1
                    record_type = str(obj.get("type", ""))
                    subtype = str(obj.get("subtype", ""))
                    if obj.get("isSidechain") is True:
                        totals["sidechain_records"] += 1
                    if "compact" in record_type.lower() or "compact" in subtype.lower():
                        totals["compactions"] += 1
                    if any(word in record_type.lower() or word in subtype.lower() for word in ("error", "failed", "aborted")):
                        totals["error_signals"] += 1
                    if record_type != "assistant":
                        continue
                    totals["assistant_steps"] += 1
                    message = obj.get("message") if isinstance(obj.get("message"), dict) else {}
                    model = message.get("model")
                    if isinstance(model, str) and model:
                        models[model] += 1
                    message_usage = message.get("usage") if isinstance(message.get("usage"), dict) else {}
                    for key in usage:
                        value = message_usage.get(key)
                        if isinstance(value, (int, float)):
                            usage[key] += int(value)
                    content = message.get("content")
                    if isinstance(content, list):
                        for block in content:
                            if isinstance(block, dict) and block.get("type") == "tool_use":
                                totals["tool_calls"] += 1
                                name = block.get("name")
                                if isinstance(name, str) and name:
                                    tool_names[name] += 1
        except OSError:
            continue
        if session_seen:
            totals["sessions"] += 1

    total_input = usage["input_tokens"] + usage["cache_creation_input_tokens"] + usage["cache_read_input_tokens"]
    cache_ratio = usage["cache_read_input_tokens"] / total_input if total_input else 0.0
    return {
        "available": root.exists(),
        "sessions": totals["sessions"],
        "records": totals["records"],
        "assistant_steps": totals["assistant_steps"],
        "tool_calls": totals["tool_calls"],
        "sidechain_records": totals["sidechain_records"],
        "compactions": totals["compactions"],
        "error_signals": totals["error_signals"],
        "usage": dict(usage),
        "cache_ratio": round(cache_ratio, 4),
        "models": dict(models.most_common()),
        "top_tools": dict(tool_names.most_common(12)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=7, help="Lookback window in days")
    parser.add_argument("--codex-root", type=Path, default=Path.home() / ".codex" / "sessions")
    parser.add_argument("--claude-root", type=Path, default=Path.home() / ".claude" / "projects")
    parser.add_argument("--snapshot-dir", type=Path, default=Path.home() / ".local" / "share" / "agentic-efficiency" / "snapshots")
    parser.add_argument("--write-snapshot", action="store_true")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    if args.days < 1:
        parser.error("--days must be at least 1")

    observed = datetime.now(timezone.utc)
    cutoff = observed - timedelta(days=args.days)
    result = {
        "schema_version": 1,
        "privacy_mode": "metadata-only",
        "observed_at": observed.isoformat().replace("+00:00", "Z"),
        "period_start": cutoff.isoformat().replace("+00:00", "Z"),
        "period_days": args.days,
        "codex": collect_codex(args.codex_root, cutoff),
        "claude": collect_claude(args.claude_root, cutoff),
    }
    rendered = json.dumps(result, indent=2 if args.pretty else None, sort_keys=True)
    if args.write_snapshot:
        args.snapshot_dir.mkdir(parents=True, exist_ok=True)
        stamp = observed.strftime("%Y-%m-%dT%H%M%SZ")
        path = args.snapshot_dir / f"usage-{stamp}.json"
        path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(path)
    else:
        print(rendered)


if __name__ == "__main__":
    main()

