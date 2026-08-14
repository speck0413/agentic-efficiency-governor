#!/usr/bin/env python3
"""Build a read-only, coarse source relationship map using the Python standard library.

The output is an orientation aid. Edges are intentionally labelled heuristic unless
a source relationship is directly represented in project metadata.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from pathlib import Path

IGNORED = {".git", ".hg", ".svn", ".idea", ".vs", ".venv", "node_modules", "target", "dist", "build", "bin", "obj"}
TEXT_EXTENSIONS = {".cs", ".csproj", ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".rs", ".py", ".pyi", ".v", ".sv", ".vh", ".svh", ".vhd", ".vhdl", ".bas", ".cls", ".frm"}


def source_files(root: Path, limit: int):
    seen = 0
    for directory, dirs, names in os.walk(root):
        dirs[:] = [name for name in dirs if name not in IGNORED]
        for name in names:
            path = Path(directory) / name
            if path.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            seen += 1
            if seen > limit:
                return
            yield path


def edge(edges, root, source, kind, target, confidence="heuristic"):
    edges.append({"source": str(source.relative_to(root)), "kind": kind, "target": target, "confidence": confidence})


def parse_file(root: Path, path: Path, edges: list[dict]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")[:2_000_000]
    suffix = path.suffix.lower()
    if suffix == ".csproj":
        for target in re.findall(r'<ProjectReference\s+Include="([^"]+)"', text, re.I):
            edge(edges, root, path, "project_reference", target, "declared")
        for target in re.findall(r'<PackageReference\s+Include="([^"]+)"', text, re.I):
            edge(edges, root, path, "package_reference", target, "declared")
    elif suffix == ".cs":
        for target in re.findall(r'^\s*using\s+([\w.]+)\s*;', text, re.M):
            edge(edges, root, path, "using_namespace", target)
    elif suffix in {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx"}:
        for target in re.findall(r'^\s*#\s*include\s*[<"]([^">]+)[">]', text, re.M):
            edge(edges, root, path, "include", target)
    elif suffix == ".rs":
        for target in re.findall(r'^\s*(?:use|mod)\s+([^;{]+)', text, re.M):
            edge(edges, root, path, "rust_use_or_mod", target.strip())
    elif suffix in {".py", ".pyi"}:
        for target in re.findall(r'^\s*from\s+([\w.]+)\s+import\s+', text, re.M):
            edge(edges, root, path, "python_import", target)
        for target in re.findall(r'^\s*import\s+([^#\n]+)', text, re.M):
            for module in target.split(","):
                edge(edges, root, path, "python_import", module.strip().split(" as ")[0])
    elif suffix in {".v", ".sv", ".vh", ".svh"}:
        for target in re.findall(r'^\s*`include\s+"([^"]+)"', text, re.M):
            edge(edges, root, path, "verilog_include", target)
        for target in re.findall(r'^\s*module\s+([A-Za-z_]\w*)', text, re.M):
            edge(edges, root, path, "declares_module", target, "structural")
    elif suffix in {".vhd", ".vhdl"}:
        for target in re.findall(r'^\s*use\s+([^;]+);', text, re.M | re.I):
            edge(edges, root, path, "vhdl_use", target.strip())
        for target in re.findall(r':\s*entity\s+\w+\.([A-Za-z_]\w*)', text, re.I):
            edge(edges, root, path, "vhdl_entity_instantiation", target, "structural")
    elif suffix in {".bas", ".cls", ".frm"}:
        for target in re.findall(r'^\s*Attribute\s+VB_Name\s*=\s*"([^"]+)"', text, re.M | re.I):
            edge(edges, root, path, "declares_vba_module", target, "declared")
        for target in re.findall(r'Application\.Run\s+"([^"]+)"', text, re.I):
            edge(edges, root, path, "vba_application_run", target)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--max-files", type=int, default=10000)
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    paths = list(source_files(root, args.max_files))
    edges: list[dict] = []
    for path in paths:
        parse_file(root, path, edges)
    result = {"root": str(root), "files_scanned": len(paths), "truncated": len(paths) >= args.max_files, "edge_counts": dict(sorted(Counter(item["kind"] for item in edges).items())), "relationships": edges, "limitations": "This map is declared, structural, or heuristic evidence only. Use a language server and active project configuration for resolved references and call graphs."}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
