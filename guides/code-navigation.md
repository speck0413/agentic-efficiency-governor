# Code Navigation

Efficient code navigation has four layers:

1. A language server resolves semantic questions: definition, reference, caller/callee, implementation, type relation, and diagnostics.
2. Build and project metadata tells the language server which configuration, dependencies, generated files, and compiler flags are real.
3. Tree-sitter or ast-grep provides syntax-aware structural discovery.
4. Ctags and `rg` provide fast inventory and exact text fallback.

The public `code-navigation-text-first` skill tells the agent to start at the highest-confidence, lowest-context layer and inspect only bounded source windows. `setup-code-navigation` inventories a repository and produces an explicit plan for the chosen languages. Neither skill installs software or changes editor settings without approval.

## Portable baseline

The included scripts use the Python standard library and run on Windows, Linux, and macOS with Python 3.11 or newer, including Python 3.14. They provide a read-only inventory, a coarse relationship map, and bounded line reads even where an LSP is not yet installed.

## What tree-sitter does—and does not—do

Tree-sitter can parse code into a syntax tree and make structural queries such as “all import declarations” or “calls shaped like this.” It does not fully resolve code relationships across configurations. For example, it cannot on its own determine dynamic dispatch in C#, macro-selected C++ paths, Python runtime imports, Rust feature-gated modules, or HDL elaboration. Use the language server and active project metadata when those relations matter.

## Enable a lane deliberately

Invoke `$setup-code-navigation` in the target project, select the languages you care about, approve the plan, and verify one semantic query after setup. Keep tool paths and editor-specific details local and ignored; keep the shared skill and policy in Git.
