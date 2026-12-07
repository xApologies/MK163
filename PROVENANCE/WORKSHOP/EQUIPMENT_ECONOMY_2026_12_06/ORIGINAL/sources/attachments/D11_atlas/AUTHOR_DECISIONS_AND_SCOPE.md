# D11 - authority and scope

**Revision:** `D11_ATLAS_001`  
**Scope:** Third Green Domain structural atlas, with synchronized maps and an offline explorer.

## Selected constraints

D11 is a **Green-ending dungeon in the Green political Domain**. The user accepted the Green Domain depth schedule and selected D11 as the next map after D10. Its maximum modeled depth is **11.5 miles**, with four strata:

| Stratum | Minimum depth (mi) | Maximum depth (mi) | Thickness (mi) |
|---|---:|---:|---:|
| Red | 0 | 1.3 | 1.3 |
| Orange | 1.3 | 3.2 | 1.9 |
| Yellow | 3.2 | 6.2 | 3.0 |
| Green | 6.2 | 11.5 | 5.3 |

The [accepted Phase 1 schedule](provenance/domain_depth_schedule/DEPTH_SCHEDULE.md) supplies these depths and the D09–D17 roster. Political domain and deepest stratum are distinct fields. The original planning snapshot is preserved unchanged, including its then-current `NOT_STARTED` status; this D11 atlas supplies the subsequent construction status.

D11 follows the [established D01 mapping method](provenance/method_reference/DUNGEON_MAPPING_STANDARD.md) and its configuration-driven adaptations. Every view derives from the same authoritative `data/dungeon_graph.json`.

## Computational proposals

Horizontal spans, node allocations, terminal arms, transition counts, exact coordinates, and passage bends are explicit design proposals recorded in [the configuration](config/dungeon_spec.json).

| Stratum | Principal E-W span (mi) | Provisional N-S span (mi) | Principal nodes | Terminal nodes | Terminal arms | Links to next stratum |
|---|---:|---:|---:|---:|---:|---:|
| Red | 2.7 | 2.2 | 30 | 9 | 3 | 10 |
| Orange | 4.8 | 3.8 | 40 | 12 | 4 | 12 |
| Yellow | 7.5 | 6.0 | 50 | 15 | 5 | 14 |
| Green | 11.0 | 8.8 | 62 | 18 | 6 | None |

The seed is **1631101**, preserved with the implementation and dependency environment. The saved graph contains 236 nodes, 490 passages, and 255 independent cycles. Subsequent rendering and environmental work use that graph. Node and passage records carry `DESIGN_PROPOSAL_D11_001` as their geography status; in-world survey knowledge remains separately unassigned.

Principal widths are total east-west spans. Terminal arms extend beyond them. Placement envelopes do not establish chamber volume, passage clearance, or measured ecological boundaries.

## Shared mapping conventions

- Coordinates use miles: x east-positive, y north-positive, depth downward-positive. R001 is the surface entrance at the local origin `(0, 0, 0)`.
- Stable cross-dungeon identity is `(dungeon_id, node_id)`. `D11-G080` is shorthand for `(D11, G080)`; matching local numbers in other dungeons remain separate locations.
- Best-candidate placement and pruned Delaunay connections create looped principal networks. The selected policy preserves biconnectivity within each principal stratum and the combined principal core.
- Terminal arms attach once and retain their attachment depth. Distributed natural passages join adjacent strata using distinct endpoints within each layer pair.
- Each passage owns a stored 3D polyline. The two elevations, four plans, common-scale overlay, and explorer project those same vertices.
- A projected crossing requires a shared node to be a junction. Geological connectivity and a party's traversal method remain separate records.

Structural validation establishes coherence of this representation and its selected policies. It does not establish in-world survey history, practical access, or a simulated geological origin.

## Current stage and open work

This handoff covers Phase 2 graph construction and includes the source work order's Phase 3 displays: seven map views and a nine-page compiled atlas including two guides. D11 is the third structural map in the Green Domain sequence. D12, at 13 miles, is next; six dungeons remain, D12–D17.

Environmental Companion construction remains pending. Forests, waterways, crystals, vaen, natural velis, ELDRIS formation profiles, difficulty, crossing methods, and party clearances remain OPEN. Unassigned environmental records mean not yet authored.

Structural route checks are analytical paths to the deepest modeled Green node, G080, and back. Official markers, authored expeditions, dates, travel days, fatigue, encounters, and outcomes remain OPEN. D11's place name, world surface location, precise administration, age, and survey history also remain OPEN unless established separately.

## Continuity and provenance

D01–D10 retain their graphs, IDs, routes, and authority. D11 is a new geography owner. Existing Violet chronology, Genesis Robe work, character capabilities, and Card mechanics remain with their existing records.

The immediate implementation baseline is `MK163_D10_ATLAS_001`, with its tools preserved under `provenance/d10_tool_baseline/`. Generator version `MK163_CONFIGURED_DUNGEON_GENERATOR_004` and `config/generation_parameters.json` are unchanged from D10. The optional `political_domain` field introduced for D09 is inherited, and D11 records `Green`. This build adds its own dungeon specification and saved geography without a new generator or construction-algorithm change. The [baseline regression](validation/D10_BASELINE_REGRESSION.json) records the comparison against D10's frozen graph products.

The complete original method is retained in `provenance/method_reference/` and `provenance/source_method.zip`. The exact Green Domain Phase 1 package is retained in `provenance/domain_depth_schedule/` and `provenance/source_depth_schedule.zip`. The D10 source archive is identified by its recorded hash; its full atlas is not nested inside this package.

See [provenance/REVISION_HISTORY.md](provenance/REVISION_HISTORY.md). Actual validation results and their scope live under `validation/`. No historical environmental-generation code is claimed. The package is a standalone D11 atlas; repository integration has not been performed.
