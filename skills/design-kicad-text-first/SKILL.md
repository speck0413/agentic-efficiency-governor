---
name: design-kicad-text-first
description: Design, modify, inspect, and verify KiCad schematics and PCBs using native text files, deterministic reports, and command-line checks as the primary evidence. Use for .kicad_sch, .kicad_pcb, .kicad_pro, .kicad_dru, symbol, footprint, netlist, BOM, ERC, DRC, placement, routing, fabrication, or hardware-design work. Use visuals only for an explicitly spatial question or final human review.
---

# Design KiCad Text First

Treat design intent, KiCad source files, and deterministic reports as the machine interface. Treat rendered images as an exception.

## Establish The Contract

1. Locate the KiCad project, schematic, board, design rules, and local libraries.
2. Read or create the smallest useful design contract described in [text-artifacts.md](references/text-artifacts.md).
3. Record assumptions, interfaces, constraints, and unresolved decisions before changing connectivity or geometry.
4. Consult the user before changing component selection, footprints, pin mapping, stackup, manufacturing constraints, or mechanical assumptions unless those changes were explicitly requested.

## Inspect Without Rendering

- Read native KiCad S-expression files and project configuration as text.
- Run `scripts/kicad_text_snapshot.py` for a compact inventory and change baseline.
- Use `kicad-cli` reports for ERC, DRC, schematic-to-board parity, BOM, netlist, position, and board statistics when supported by the installed version.
- Compare structured outputs, hashes, counts, coordinates, constraints, and violations rather than screenshots.
- Filter large files by object, net, reference, layer, UUID, or rule. Do not paste complete boards or schematics into context.

## Change In Bounded Steps

- Make one logical connectivity, constraint, placement, or routing change at a time.
- Preserve UUIDs, generator metadata, hierarchy, library identifiers, and unrelated formatting.
- Prefer a documented parser, API, or minimal patch over broad regeneration.
- Update the decision log and affected text artifacts with each accepted design decision.
- Run the matching validation tier from [validation.md](references/validation.md) after each bounded change.

## Visual Gate

Do not render or inspect a schematic or board during routine iteration.

Use a visual only when all are true:

1. State the precise spatial question.
2. Explain why native files, coordinates, reports, or rules cannot answer it.
3. Render the smallest relevant sheet, layer, crop, or object set.
4. Record the conclusion in text so later agents do not need the image.

Always reserve a final human visual review for readability, mechanical sense, assembly clarity, and fabrication signoff.

## Finish

- Run ERC and DRC with machine-readable output when available.
- Confirm schematic-board parity and expected unconnected items.
- Reconcile BOM, footprints, pin maps, constraints, and fabrication manifest.
- Summarize changes and residual risks in text.
- Consult the user before generating or releasing manufacturing outputs unless release was explicitly requested.

