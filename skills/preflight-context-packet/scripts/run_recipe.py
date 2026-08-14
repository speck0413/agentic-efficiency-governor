#!/usr/bin/env python3
"""Run limited, deterministic JSON recipes without executing shell commands."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def get_path(data, dotted: str):
    value = data
    for part in dotted.split("."):
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("recipe", type=Path)
    args = parser.parse_args()
    recipe = json.loads(args.recipe.read_text(encoding="utf-8"))
    results = []
    for step in recipe.get("steps", []):
        kind = step["kind"]
        source = Path(step["source"])
        if kind == "json_fields":
            data = json.loads(source.read_text(encoding="utf-8"))
            results.append({"kind": kind, "source": str(source), "values": {field: get_path(data, field) for field in step["fields"]}})
        elif kind == "literal_lines":
            lines = source.read_text(encoding="utf-8", errors="replace").splitlines()
            query = step["query"].casefold()
            results.append({"kind": kind, "source": str(source), "matches": [{"line": index + 1, "text": line} for index, line in enumerate(lines) if query in line.casefold()]})
        else:
            raise ValueError(f"unsupported recipe step: {kind}")
    print(json.dumps({"results": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
