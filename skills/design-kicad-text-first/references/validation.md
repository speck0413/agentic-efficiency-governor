# Validation Ladder

Discover the installed CLI version and command syntax before invoking commands. KiCad capabilities differ by version.

## During schematic work

- Parse the changed schematic successfully.
- Run ERC on the affected design.
- Export or compare a netlist when connectivity changed.
- Reconcile references, values, footprints, pin maps, and expected no-connects.

## During PCB work

- Parse the changed board successfully.
- Run DRC on the affected board.
- Enable schematic parity checking when available.
- Compare net, footprint, track, via, zone, and unconnected counts against the baseline.
- Export position or statistics data when placement changed.

## At a milestone

- Run full ERC and DRC once.
- Reconcile schematic, PCB, BOM, design rules, and decision log.
- Verify all exclusions are intentional and documented.

## At a release candidate

- Refill zones and rerun full checks when supported.
- Generate fabrication outputs in a clean release directory.
- Create a manifest containing file hashes.
- Perform a human visual review of schematic readability, PCB geometry, fabrication layers, and assembly outputs.

