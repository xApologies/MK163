# Standard enhanced-weapon functions and crystal inputs — 2026-12-06

The massive sword, axe and maul share the selected standard recipes. [Unenchanted base prices](../ECONOMY/MELEE_WEAPON_BASE_PRICES.md) are 495 ELN each; this does not fix a complete enhanced weapon quote. Three passive functions and optional active amplification remain separate:

| Function | Behavior | Crystal counts (25 mm / 7 mm) | Crystal-only subtotal ELN |
|---|---|---|---:|
| Gravitational Load Reduction | Passive; reduces experienced gravitational load | Red 6/2; Blue 5/3 | 2,148.09 |
| Inertial Decoupling | Passive; eases acceleration and handling | Orange 3/1; Green 4/1; Blue 4/1 | 2,446.71 |
| Impact Recoupling | Passive conditional; automatically restores intended coupling at impact | Orange 3/1; Green 4/1; Blue 4/1 | 2,446.71 |
| Impact Amplification | Active optional addition of impact/impulse | Red 2/1; Orange 3/2; Yellow 4/2; Blue 4/2 | 2,136.20 |

The corrected small Blue count for decoupling/recoupling is one; amplification uses four large and two small Blue. [Exact approved per-basin data](data/EQUIPMENT_CRYSTAL_RECIPES.csv) retains raw values and masses. Sum unrounded values before displaying money: the three passive components use 33 large + 11 small cubes and cost 7,041.51 ELN; all four use 46 large + 18 small and cost 9,177.71 ELN. A sum of displayed rounded component lines may differ by one cent. These are raw crystals only, excluding the base item, service, vaen, additional Dust, custom hardware and inscription. Missing components are unknown, not free. The all-four combination is not a compulsory purchase.

Manufacture uses the [prepared Binding Circle / closed sigil](ENCHANTING_AINETH.md) even for passive functions. The coherent-system rule does not require a separate fee for every named microscopic property. Service of 100–200 ELN applies to routine prepared operations; 150 ELN is a working benchmark. Custom activated mounts, engraved grip/weapon networks and new designs retain unselected prices, controls, reserve life and fatigue law. Personal supply, finite reserve and basin conduit remain distinct mechanisms.

The selected recipes do not solve field/Shield anchoring, recoil, conservation or impact physics. No physical reduction percentage, damage multiplier, free energy, zero weight or universal activation latency follows. The existing geometric and calculus representations and their illustrative 300 lb maul example below are preserved unchanged. Personal augmentation remains complementary; Inertial Manipulation here is equipment engineering rather than a new personal catalogue Shaping.


[Accumulated model](../../../PROVENANCE/WORKSHOP/EQUIPMENT_ECONOMY_2026_12_06/ORIGINAL/ACCUMULATED_MODEL.md) · [Decision ledger](../../../PROVENANCE/WORKSHOP/EQUIPMENT_ECONOMY_2026_12_06/ORIGINAL/DECISION_LEDGER.md) · [Integration audit](../../../CHECKPOINTS/EQUIPMENT_ECONOMY_2026_12_06/INTEGRATION_REPORT.md)

---

## Earlier record — preserved in full

The approved standard recipes and passive/active classification supersede only the old absence of a selected recipe and any active-recoupling implication. Unresolved universal physics and quantitative performance remain OPEN. All unrelated detail and original evidence remain in force.

# Genesis-engineered heavy weapons and impulse geometry

**Status:** AUTHOR-APPROVED conceptual architecture and representations; field implementation and illustrative values retain their explicit limits.

## Selected conceptual architecture and open realization

Massive war mauls, oversized swords (including six-to-seven-foot examples) and large war axes can use reduced experienced handling inertia and gravitational load, with a distinct impact-recoupling function. Personal augmentation may complement the equipment. Inertial decoupling during handling with impact recoupling and optional amplification is the accepted conceptual design. Reaction and recoil management are necessary.

Attachment or anchoring to the Genesis Field or Shield as the means of apparent mass displacement remains a **working hypothesis**, not an established topology or proven mechanism. No universal reduction percentage, recipe, activation latency, reservoir arrangement, energy cost or performance limit is fixed. Gravity/load reduction and inertial reduction are separate controls. Simply declaring a larger impact mass does not supply energy or momentum. “Impulse transduction” is working vocabulary. This is an L2 realization record, not a new L0 law or rewrite of AERA/_bricked.

## Preferred geometric representation

Impulse is the vector displacement in momentum space:

`J = p_final - p_initial = Δp`.

For a sufficiently isolated combined system:

`Δp_weapon + Δp_target + Δp_GenesisField + Δp_wielder/surroundings (if applicable) = 0`.

A closed vector polygon is the preferred geometric visual language. A three-term closure is valid only where omitted external interactions are negligible or already included in the field term. Target impulse is its own momentum change, not automatically the maul's initial momentum. Field-supplied energy/momentum must balance the full weapon–target–field–wielder system.

## Classical calculus cross-reference

`J = ∫_(t_initial)^(t_final) F_net(t) dt = Δp`; `F_avg = J/Δt`.

For constant mass and ordinary mechanics: `p = mv`, `E_kinetic = (1/2)mv²`. Geometry and calculus are parallel descriptions. Geometry does not remove conservation requirements, and these formulas alone do not solve the hypothetical field coupling.

## Illustrative 300-pound maul — not universal parameters

Physical mass ≈ 136 kg; experienced handling inertia ≈ 13.6 kg; speed 10 m/s. Under the simplified comparison, the reduced-state momentum and energy are 136 kg·m/s and 680 J; full-mass equivalents are 1360 kg·m/s and 6800 J. Differences are 1224 kg·m/s and 6120 J. A field-mediated equivalent must account for these differences rather than obtain them for free. Actual outcomes also depend on contact geometry, duration and recoil; no damage multiplier is locked.

The author approved retaining both geometric and calculus descriptions. Exact field coupling, reaction management and energy/momentum budgets remain unresolved. No new combat scene, Kaira equipment acquisition, physical proof or upstream amendment follows.

[Combat competency](../CULTURE/MELEE_COMBAT_COMPETENCY.md); [Physical construction prices](../ECONOMY/MELEE_WEAPON_BASE_PRICES.md); [AERA configurations already recorded locally](ENCHANTING_AINETH.md).

## Source and authority

[GENESIS_WEAPON_IMPULSE_GEOMETRY.md](../../../PROVENANCE/WORKSHOP/LIVE_MODEL_006/SESSION_006/GENESIS_WEAPON_IMPULSE_GEOMETRY.md), [MELEE_COMBAT_COMPETENCY_EXTENSION.md](../../../PROVENANCE/WORKSHOP/LIVE_MODEL_006/SESSION_006/MELEE_COMBAT_COMPETENCY_EXTENSION.md). [decision journal](../../../PROVENANCE/WORKSHOP/LIVE_MODEL_006/DECISION_AND_REVISION_JOURNAL.md). Original workshop records are retained unchanged; they are a partial reconstruction, not a full verbatim transcript. Upstream references are inherited and were not independently fetched during this integration.
