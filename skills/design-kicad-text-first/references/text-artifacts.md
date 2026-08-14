# Text Artifacts

Use only the artifacts relevant to the project.

| Artifact | Purpose |
|---|---|
| `design-intent.md` | Functional goals, architecture, exclusions, acceptance criteria |
| `interfaces.csv` | Connector, signal, direction, voltage, current, protection, destination |
| `pin-map.csv` | Reference, pin, function, net, alternate function, rationale |
| `power-tree.yaml` | Rails, sources, loads, limits, sequencing, decoupling assumptions |
| `constraints.yaml` | Electrical, mechanical, placement, routing, stackup, fabrication constraints |
| `decisions.md` | Accepted decisions, alternatives, evidence, date, approval |
| `bom.csv` | Part identity, value, package, manufacturer data, population state |
| `erc.json` | Electrical-rule evidence |
| `drc.json` | Board-rule and parity evidence |
| `placement.csv` | Reference, footprint, side, X, Y, rotation |
| `board-statistics.json` | Board dimensions and counts useful for trend comparison |
| `fabrication-manifest.txt` | Expected release outputs and hashes |

Do not create every file by ceremony. Add one when it prevents ambiguity, repeated rediscovery, or visual inspection.

