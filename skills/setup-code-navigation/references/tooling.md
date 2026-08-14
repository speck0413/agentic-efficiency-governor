# Language Tooling Reference

| Lane | Semantic tool | Project evidence | Verification |
| --- | --- | --- | --- |
| C# | C# language server | `.sln`, `.csproj`, restore state | definition and references across project reference |
| C/C++ | clangd | `compile_commands.json` | definition/reference under the intended compile flags |
| Rust | rust-analyzer | `Cargo.toml`, `cargo metadata` | definition/reference and diagnostics after Cargo resolves |
| Python | Pyright or Basedpyright | `pyproject.toml`, interpreter and import roots | definition/reference and type diagnostics in selected environment |
| Verilog/SystemVerilog | Verible LS or SVLS | file list, include paths, defines | module definition/reference for intended file set |
| VHDL | vhdl_ls or hdl_checker | library and project configuration | entity/architecture lookup and diagnostics |
| VBA/Excel | text exports plus host-aware tooling | exported `.bas`, `.cls`, `.frm` modules | locate declaration and host invocation in exported modules |

Tree-sitter and ast-grep are optional structural accelerators. Universal Ctags is an optional inventory tool. The Python scripts in the public skill require no third-party packages and work as a baseline on Windows, Linux, and macOS.

