---
name: setup-code-navigation
description: Plan portable, user-approved setup of semantic and structural code-navigation tooling across Windows, Linux, and macOS. Use when enabling or troubleshooting language servers, project metadata, structural search, Ctags, or code relationship mapping for C#, VBA, Python, C/C++, Rust, Verilog/SystemVerilog, or VHDL.
---

# Set Up Code Navigation

Create a reproducible navigation environment without silently installing tooling or changing editor settings. Python 3.11+ is sufficient for the bundled scripts; Python 3.14+ is supported.

## Workflow

1. Run `scripts/plan_setup.py <repo-root>` on the target machine. It identifies languages, project metadata, and executables already on `PATH`.
2. Ask which detected language lanes the user wants enabled. Do not enable every lane by default.
3. Present the smallest platform-specific plan: required semantic server, build/project metadata, optional structural tool, and verification command.
4. Obtain explicit approval before installing packages, modifying `PATH`, adding editor extensions, or writing configuration.
5. After setup, rerun the inventory and test one definition/reference or diagnostic query per enabled lane. Report the verified capability and any unresolved limitations.

## Required Capabilities

- Semantic navigation comes from a language server plus trustworthy project metadata.
- Structural navigation comes from Tree-sitter or ast-grep where supported.
- Universal Ctags is optional and provides an inexpensive symbol inventory, not authoritative references.
- The bundled relationship mapper is always available as a read-only, coarse fallback.

## Platform Contract

- Keep the shared policy and scripts in Git; use only Python standard-library scripts for baseline inventory and fallback maps.
- Prefer the language ecosystem's normal package channel: .NET SDK for C#, LLVM/clangd for C/C++, Rustup/Cargo for Rust, Python environment tooling for Python, and the selected HDL server's documented release channel.
- Keep machine-specific executable paths in a local, ignored configuration; never commit them to the shared policy repository.
- Excel/VBA requires exported textual modules for reproducible navigation. The setup plan may add a user-approved export workflow but never extracts or uploads workbook content automatically.

## Read More

Read [tooling.md](references/tooling.md) for language-specific prerequisites, limitations, and verification evidence.

