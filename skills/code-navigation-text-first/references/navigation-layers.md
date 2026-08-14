# Navigation Layers

Use this order when the task asks “what is related to this code?”

1. **Semantic layer:** a language server resolves names against the active project and can answer definitions, references, implementations, calls, type relations, and diagnostics. Correct project metadata is part of the evidence.
2. **Project/build layer:** solution, package, compilation database, Cargo, HDL file-list, and generated-source metadata explain which files and configurations the semantic layer actually sees.
3. **Structural layer:** Tree-sitter and ast-grep match syntactic shapes efficiently. They are useful for declarations, call-like syntax, imports, and local scopes, but not semantic dispatch or runtime behavior.
4. **Symbol inventory:** Universal Ctags is quick and portable for locating declarations. It is not a substitute for semantic references.
5. **Text layer:** `rg` finds exact spelling. Confirm results with a bounded source window.

## Relationship Confidence

Call a relationship **resolved** only when the language server or compiler/build analysis resolves it for the active configuration. Call it **structural** when an AST query identifies the shape. Call it **heuristic** when a regex or fallback map infers it. Mark dynamic dispatch, reflection, macros, generated code, and host callbacks as potentially incomplete.

## Why This Saves Context

Navigation tools run locally and return a small answer—one definition, a reference list, or a graph slice. The agent should pass only the relevant result and source windows into model context, rather than scanning or pasting whole files.

