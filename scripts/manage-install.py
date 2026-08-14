#!/usr/bin/env python3
"""Preview-first public skill installer and uninstaller (Python 3.11+)."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import shutil
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


def stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_hashes(path: Path) -> dict[str, str]:
    return {str(file.relative_to(path)): file_hash(file) for file in sorted(path.rglob("*")) if file.is_file()}


def confirm(message: str) -> bool:
    answer = input(f"{message} [Y/n] ").strip().lower()
    return not answer or answer in {"y", "yes"}


def choose_scope() -> str:
    while True:
        answer = input("Install scope: [G]lobal or [W]orkspace? [G] ").strip().lower()
        if answer in {"", "g", "global"}:
            return "global"
        if answer in {"w", "workspace"}:
            return "workspace"
        print("Enter G or W.")


def choose_conflict(target: Path) -> str:
    while True:
        answer = input(f"Conflict at {target}: [M]erge, [R]eplace, or [C]ancel? [C] ").strip().lower()
        if answer in {"", "c", "cancel"}:
            return "cancel"
        if answer in {"m", "merge"}:
            return "merge"
        if answer in {"r", "replace"}:
            return "replace"
        print("Enter M, R, or C.")


def unified(before: str, after: str, label: str) -> str:
    return "".join(difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True), fromfile=f"{label} (installed)", tofile=f"{label} (repository)"))


@dataclass
class Entry:
    source: str
    target: str
    action: str
    backup: str | None = None
    managed: dict[str, str] = field(default_factory=dict)


class Manager:
    def __init__(self, root: Path, scope: str, workspace: Path | None, conflict: str | None):
        self.root, self.scope, self.workspace, self.conflict = root, scope, workspace, conflict
        key = "global" if scope == "global" else hashlib.sha256(str(workspace).encode()).hexdigest()[:16]
        self.state_path = Path.home() / ".local" / "share" / "agentic-efficiency-governor" / "install-state" / f"{key}.json"
        self.entries: list[Entry] = []
        self.cancelled = False

    def state(self) -> dict:
        return json.loads(self.state_path.read_text()) if self.state_path.exists() else {}

    def targets(self):
        roots = [Path.home() / ".agents" / "skills", Path.home() / ".claude" / "skills"] if self.scope == "global" else [self.workspace / ".agents" / "skills", self.workspace / ".claude" / "skills"]
        for skill in sorted((self.root / "skills").iterdir()):
            if skill.is_dir():
                for target_root in roots:
                    yield skill, target_root / skill.name

    def plan(self) -> None:
        known = {entry["target"]: entry for entry in self.state().get("entries", [])}
        for source, target in self.targets():
            if not target.exists():
                self.entries.append(Entry(str(source), str(target), "create"))
            elif str(target) in known:
                self.entries.append(Entry(str(source), str(target), "update_merged", managed=known[str(target)].get("managed", {})))
            else:
                choice = self.conflict or choose_conflict(target)
                self.entries.append(Entry(str(source), str(target), choice))
                self.cancelled |= choice == "cancel"

    def render_tree_change(self, entry: Entry) -> None:
        source, target = Path(entry.source), Path(entry.target)
        source_files = tree_hashes(source)
        target_files = tree_hashes(target) if target.exists() else {}
        for relative in sorted(source_files):
            source_file, target_file = source / relative, target / relative
            if relative not in target_files:
                print(f"  + {relative}")
            elif target_files[relative] != source_files[relative]:
                if entry.action == "merge" or entry.managed.get(relative) != target_files[relative]:
                    print(f"  preserve local change {relative}")
                else:
                    print(unified(target_file.read_text(encoding="utf-8", errors="replace"), source_file.read_text(encoding="utf-8", errors="replace"), f"{target}/{relative}"), end="")
        for relative in sorted(target_files):
            if relative not in source_files:
                print(f"  preserve local-only {relative}")

    def render(self) -> None:
        print("\nResolved change preview:")
        for entry in self.entries:
            print(f"- {entry.action}: {entry.target} <- {entry.source}")
            if entry.action in {"merge", "replace", "update_merged"}:
                self.render_tree_change(entry)
        if self.cancelled:
            print("\nPlan cancelled: no files will be changed.")

    def copy_all(self, source: Path, target: Path) -> dict[str, str]:
        target.mkdir(parents=True, exist_ok=True)
        for file in source.rglob("*"):
            if file.is_file():
                destination = target / file.relative_to(source)
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(file, destination)
        return tree_hashes(target)

    def apply(self) -> None:
        if self.cancelled:
            return
        records = []
        now = stamp()
        for entry in self.entries:
            source, target = Path(entry.source), Path(entry.target)
            record = {"source": entry.source, "target": entry.target, "action": entry.action, "backup": None, "managed": {}}
            if entry.action == "replace":
                backup = target.with_name(f"{target.name}.agentic-efficiency-governor-backup-{now}")
                shutil.move(str(target), str(backup))
                record["backup"] = str(backup)
                record["managed"] = self.copy_all(source, target)
            elif entry.action == "create":
                record["managed"] = self.copy_all(source, target)
            elif entry.action in {"merge", "update_merged"}:
                prior = entry.managed
                source_hashes, target_hashes = tree_hashes(source), tree_hashes(target)
                for relative, expected in source_hashes.items():
                    destination = target / relative
                    if relative not in target_hashes or (relative in prior and target_hashes[relative] == prior[relative]):
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(source / relative, destination)
                record["managed"] = {relative: file_hash(target / relative) for relative in source_hashes if (target / relative).exists() and file_hash(target / relative) == source_hashes[relative]}
            records.append(record)
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps({"scope": self.scope, "workspace": str(self.workspace) if self.workspace else None, "entries": records}, indent=2) + "\n")
        print("\nApplied public skills. Next: run $govern-agentic-work when beginning medium or large agentic work.")
        print(f"Undo with: {self.root / 'uninstall.sh'} --scope {self.scope}" + (f" --workspace {self.workspace}" if self.workspace else ""))

    def uninstall(self) -> None:
        state = self.state()
        if not state:
            print("No managed public installation exists for this scope.")
            return
        print("\nResolved removal preview:")
        for record in state["entries"]:
            print(f"- remove managed files from {record['target']}" + (f"; restore {record['backup']}" if record["backup"] else ""))
        if not confirm("Remove these managed changes?"):
            print("No changes applied.")
            return
        for record in state["entries"]:
            target, source = Path(record["target"]), Path(record["source"])
            for relative, expected in record["managed"].items():
                path = target / relative
                if path.exists() and file_hash(path) == expected:
                    path.unlink()
                elif path.exists():
                    print(f"Preserved later change to {path}")
            for directory in sorted((item for item in target.rglob("*") if item.is_dir()), reverse=True) if target.exists() else []:
                if not any(directory.iterdir()):
                    directory.rmdir()
            if target.exists() and not any(target.iterdir()):
                target.rmdir()
            if record["backup"] and Path(record["backup"]).exists() and not target.exists():
                shutil.move(record["backup"], target)
        self.state_path.unlink(missing_ok=True)
        print("Removed managed public skills and restored safe backups.")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("install", "uninstall"))
    parser.add_argument("--scope", choices=("global", "workspace"))
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--conflict", choices=("merge", "replace", "cancel"))
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    scope = args.scope or choose_scope()
    workspace = args.workspace.resolve() if args.workspace else None
    if scope == "workspace" and workspace is None:
        entered = input(f"Workspace path [{Path.cwd()}]: ").strip()
        workspace = Path(entered or Path.cwd()).resolve()
    if workspace and not workspace.is_dir():
        parser.error(f"workspace is not a directory: {workspace}")
    manager = Manager(root, scope, workspace, args.conflict)
    if args.command == "install":
        manager.plan()
        manager.render()
        if args.apply and not manager.cancelled and confirm("Apply these changes?"):
            manager.apply()
        elif args.apply:
            print("No changes applied.")
        else:
            print("\nPreview only. Re-run with --apply to confirm in the same session.")
    else:
        if not args.apply:
            state = manager.state()
            if state:
                print("Managed public installation found. Re-run with --apply to preview and confirm removal.")
            else:
                print("No managed public installation exists for this scope.")
        else:
            manager.uninstall()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
