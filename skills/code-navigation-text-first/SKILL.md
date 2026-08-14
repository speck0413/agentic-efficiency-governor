---
name: code-navigation-text-first
description: Navigate and change code using semantic relationships, project metadata, structural queries, and bounded source windows. Use for unfamiliar codebases, code search, callers/callees, definitions/references, imports/includes, dependency graphs, cross-file changes, or source languages including C#, VBA, Python, C/C++, Rust, Verilog/SystemVerilog, and VHDL. Use before broad grep or reading large files.
---

# Code Navigation, Text First

Use the cheapest evidence that can answer the navigation question. Treat an AST, semantic index, project graph, and text search as complementary layers—not substitutes.

## Choose The Right Layer

1. For definitions, implementations, references, callers, callees, type hierarchy, diagnostics, or rename impact: use the language server and its project/build metadata first.
2. For syntax-aware local patterns, scopes, declarations, or repeatable structural search: use Tree-sitter, ast-grep, or an equivalent structural tool.
3. For portable cross-file orientation or when semantic tooling is unavailable: run `scripts/relationship_map.py` for a deterministic, coarse project map.
4. For exact text: use `rg` with a narrow pattern and then `scripts/bounded_read.py` to inspect only the relevant window.
5. Use a visual IDE view only when a spatial or interactive question remains unanswered by text evidence.

Tree-sitter parses syntax and supports local structural queries. It does not resolve a C# virtual dispatch, a C++ preprocessor configuration, a Python runtime import, or a cross-file call graph by itself. The language server is the semantic authority; build metadata makes that authority trustworthy.

## Start Every Unfamiliar Code Task

1. Run `scripts/detect_code_navigation.py <repo-root>` to inventory languages, project metadata, and currently available navigation tools.
2. If the needed semantic tool is unavailable, invoke `$setup-code-navigation` to produce an explicit, user-approved enablement plan. Do not install packages or alter editor configuration without approval.
3. Capture only the applicable relationship slice: language server result when available, otherwise `relationship_map.py`, then bounded source windows.
4. State coverage and confidence: for example, “Rust references resolved through rust-analyzer” or “VHDL entity edges are heuristic because no language server is configured.”

## Language Lanes

| Language | Semantic authority | Project evidence | Portable fallback |
| --- | --- | --- | --- |
| C# | C# language server | `.sln`, `.csproj`, project references | Ctags + `relationship_map.py` |
| C/C++ | clangd | `compile_commands.json`, build files | Ctags + include map |
| Rust | rust-analyzer | `Cargo.toml`, `cargo metadata` | Ctags + `use`/module map |
| Python | Pyright/Basedpyright | `pyproject.toml`, venv/import roots | Ctags + import map |
| Verilog/SystemVerilog | Verible LS or SVLS | file lists, include paths | module/include map |
| VHDL | vhdl_ls or hdl_checker | project/library configuration | entity/use map |
| VBA/Excel | exported VBA text plus host-aware inspection | `.bas`, `.cls`, `.frm`, workbook module export | declaration/run map |

Do not claim semantic completeness from Ctags or the fallback map. They are inventory tools, not type-aware reference engines.

## Bounded Evidence Rules

- Do not read an entire large source file merely to locate a declaration. Search or navigate, then read the smallest source window that answers the question.
- Record why each related file matters: import/include, caller/callee, project dependency, generated source, test coverage, or external contract.
- When a symbol has dynamic dispatch, generated code, reflection, macros, conditional compilation, or host-driven execution, mark the relationship as partial and identify the next validation step.
- Before a cross-file edit, enumerate the likely call/reference and test impact. Validate via the relevant build, analyzer, or focused test afterward.

## Minimal Code Change Gate

Before a nontrivial code edit, state the expected files and change surface. Reuse the existing local pattern and make the smallest patch that meets the request.

- Do not perform opportunistic refactors, renames, reformatting, generated-file churn, or unrelated documentation changes.
- Treat each file beyond the expected set as a scope expansion: state why it is necessary before editing it.
- Inspect the diff before validation. Preserve unrelated user changes and do not restore or overwrite them.

## Resources

- Read [navigation-layers.md](references/navigation-layers.md) when deciding which evidence is authoritative.
- `scripts/detect_code_navigation.py` inventories language lanes and available local tools without installing anything.
- `scripts/relationship_map.py` emits a deterministic coarse relationship map.
- `scripts/bounded_read.py` returns a bounded, line-numbered source window as JSON.
