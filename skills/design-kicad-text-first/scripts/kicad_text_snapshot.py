#!/usr/bin/env python3
"""Create a compact, read-only inventory of a KiCad project."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

EXTENSIONS = {
    ".kicad_pro", ".kicad_sch", ".kicad_pcb", ".kicad_dru",
    ".kicad_sym", ".kicad_mod", ".kicad_wks",
}
TOKENS = ("symbol", "wire", "label", "global_label", "junction", "no_connect", "footprint", "pad", "segment", "via", "zone", "net")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def strip_strings(text: str) -> str:
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', text)


def inspect(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    structural = strip_strings(text)
    counts = Counter()
    for token in TOKENS:
        counts[token] = len(re.findall(rf"\({re.escape(token)}(?:\s|\))", structural))
    return {
        "path": str(path.relative_to(root)),
        "extension": path.suffix,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "parenthesis_balance": structural.count("(") - structural.count(")"),
        "object_counts": {key: value for key, value in counts.items() if value},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix in EXTENSIONS)
    result = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "project_name": root.name,
        "file_count": len(files),
        "files": [inspect(path, root) for path in files],
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()

