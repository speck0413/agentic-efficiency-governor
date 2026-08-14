#!/usr/bin/env python3
"""Read-only inventory of portable code-navigation capabilities.

Requires Python 3.11+ and no third-party packages. Example:
    python detect_code_navigation.py /path/to/repository
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
from collections import Counter
from pathlib import Path

IGNORED = {".git", ".hg", ".svn", ".idea", ".vs", ".venv", "node_modules", "target", "dist", "build", "bin", "obj"}
LANGUAGES = {
    "csharp": {"extensions": {".cs"}, "tools": ["csharp-ls", "dotnet"], "metadata": {".sln", ".csproj"}},
    "cpp": {"extensions": {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx"}, "tools": ["clangd"], "metadata": {"compile_commands.json", "CMakeLists.txt"}},
    "rust": {"extensions": {".rs"}, "tools": ["rust-analyzer", "cargo"], "metadata": {"Cargo.toml", "Cargo.lock"}},
    "python": {"extensions": {".py", ".pyi"}, "tools": ["pyright-langserver", "basedpyright-langserver"], "metadata": {"pyproject.toml", "setup.py", "requirements.txt"}},
    "verilog": {"extensions": {".v", ".sv", ".vh", ".svh"}, "tools": ["verible-verilog-ls", "svls"], "metadata": {"verible.filelist", ".f"}},
    "vhdl": {"extensions": {".vhd", ".vhdl"}, "tools": ["vhdl_ls", "hdl_checker"], "metadata": {"vhdl_ls.toml", ".hdl_checker.config"}},
    "vba": {"extensions": {".bas", ".cls", ".frm"}, "tools": ["olevba"], "metadata": set()},
}


def walk(root: Path, limit: int):
    count = 0
    for directory, dirs, files in os.walk(root):
        dirs[:] = [item for item in dirs if item not in IGNORED]
        for filename in files:
            count += 1
            if count > limit:
                return
            yield Path(directory) / filename


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--max-files", type=int, default=20000, help="maximum files to inspect")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    files = list(walk(root, args.max_files))
    suffixes = Counter(path.suffix.lower() for path in files)
    names = {path.name for path in files}
    lanes = []
    for name, spec in LANGUAGES.items():
        source_count = sum(suffixes[extension] for extension in spec["extensions"])
        metadata = sorted(item for item in spec["metadata"] if item in names)
        if source_count or metadata:
            found_tools = [tool for tool in spec["tools"] if shutil.which(tool)]
            lanes.append({
                "language": name,
                "source_files": source_count,
                "project_metadata": metadata,
                "semantic_tools_on_path": found_tools,
                "status": "ready_or_partial" if found_tools else "needs_user_approved_setup",
            })

    result = {
        "root": str(root),
        "files_inspected": len(files),
        "truncated": len(files) >= args.max_files,
        "generic_tools_on_path": {tool: bool(shutil.which(tool)) for tool in ("tree-sitter", "ast-grep", "sg", "ctags", "rg")},
        "lanes": lanes,
        "next_step": "Use setup-code-navigation to present an installation plan before changing this machine." if any(item["status"] != "ready_or_partial" for item in lanes) else "Verify one semantic navigation query per enabled language lane.",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
