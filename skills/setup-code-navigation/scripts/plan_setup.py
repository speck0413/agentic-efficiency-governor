#!/usr/bin/env python3
"""Produce a read-only, portable setup plan for language-aware navigation."""

from __future__ import annotations

import argparse
import json
import os
import shutil
from pathlib import Path

LANES = {
    "csharp": {"extensions": {".cs"}, "semantic": ["csharp-ls", "dotnet"], "metadata": [".sln", ".csproj"], "prerequisite": ".NET SDK and a C# language server"},
    "cpp": {"extensions": {".c", ".cc", ".cpp", ".h", ".hpp"}, "semantic": ["clangd"], "metadata": ["compile_commands.json"], "prerequisite": "LLVM clangd and a compilation database"},
    "rust": {"extensions": {".rs"}, "semantic": ["rust-analyzer", "cargo"], "metadata": ["Cargo.toml"], "prerequisite": "Rustup/Cargo and rust-analyzer"},
    "python": {"extensions": {".py", ".pyi"}, "semantic": ["pyright-langserver", "basedpyright-langserver"], "metadata": ["pyproject.toml"], "prerequisite": "selected Python environment and Pyright or Basedpyright"},
    "verilog": {"extensions": {".v", ".sv"}, "semantic": ["verible-verilog-ls", "svls"], "metadata": ["verible.filelist", ".f"], "prerequisite": "selected HDL language server and file-list/include configuration"},
    "vhdl": {"extensions": {".vhd", ".vhdl"}, "semantic": ["vhdl_ls", "hdl_checker"], "metadata": ["vhdl_ls.toml", ".hdl_checker.config"], "prerequisite": "selected VHDL language server and library configuration"},
    "vba": {"extensions": {".bas", ".cls", ".frm"}, "semantic": [], "metadata": [], "prerequisite": "exported VBA text modules; host-aware inspection if semantic navigation is required"},
}
IGNORE = {".git", ".venv", "node_modules", "target", "build", "bin", "obj"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    names, suffixes = set(), set()
    for directory, dirs, files in os.walk(root):
        dirs[:] = [item for item in dirs if item not in IGNORE]
        for item in files:
            names.add(item)
            suffixes.add(Path(item).suffix.lower())
    plan = []
    for language, lane in LANES.items():
        if suffixes & lane["extensions"] or names & set(lane["metadata"]):
            found = [tool for tool in lane["semantic"] if shutil.which(tool)]
            plan.append({"language": language, "available_executables": found, "metadata_found": sorted(names & set(lane["metadata"])), "minimum_user_approved_action": "verify" if found else "install_or_configure", "prerequisite": lane["prerequisite"]})
    print(json.dumps({"root": str(root), "plan": plan, "consent": "This script does not install software or modify configuration. Review each requested lane before taking action."}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
