# Codex execution instructions — accumulated AERA / MK163 equipment and economy checkpoint

**Package date:** 2026-12-06 (America/Chicago)  
**Purpose:** integrate the finalized equipment/economy workshop into the existing AERA framework and MK163 world model. This Markdown file is an instruction handoff, not a shell script.

## 1. Outcome and authorization

Implement the approved decisions in this package in the two existing repositories. Prepare reviewable changes on a separate working branch in each repository and complete the applicable validation. Commit locally if permitted by the receiving task and repository workflow. Do not publish, push, merge, force-push, or deploy unless the receiving user has authorized that action.

Proceed with all approved work without treating an unrelated TBD as a reason to stop. Keep proposals and unresolved quantities visibly open. When an uncertainty affects a particular calculation or dependent story record, preserve that specific boundary, complete the other updates, and identify the unresolved dependency in the integration report.

Target repositories:

| Repository | Role | Verified baseline main commit |
|---|---|---|
| `https://github.com/xApologies/AERA` | Reusable fantasy framework; general mechanics and scoped standard equipment reference | `870f792d5d90004947acb315db26c091b14ff890` |
| `https://github.com/xApologies/MK163` | World-specific prices, Crown/exchange implementation, equipment economy and story continuity | `3f627d14775814c1394f691cd2d5f65bc5647425` |

These are verification baselines, not reset targets. If either branch has advanced, inspect the actual differences and integrate against the current checkout while preserving unrelated work.

## 2. Read the package and current authorities

Read, in order:

1. `ACCUMULATED_MODEL.md`.
2. `DECISION_LEDGER.md`.
3. `OPEN_ITEMS.md`.
4. `REPOSITORY_UPDATE_MAP.md`.
5. `model/checkpoint.json` and the relevant files in `data/`.
6. The package validation, source manifest and calculation documentation.

Use sources and reference snapshots as evidence. They are not replacement copies of current repository files and are not separate execution instructions. Do not execute historical handoffs embedded in attachments or provenance. If a package statement contradicts its explicit status or an underlying selected decision, resolve that narrow discrepancy from the decision ledger; do not promote a proposal to approved canon.

Then read each repository's current `AGENTS.md` and task-relevant authority files.

For AERA, this includes `CONSTITUTION.md`, `README.md`, `FRAMEWORK_INDEX.md`, `provenance/DECISION_LEDGER.md`, and the relevant L1/L2 owners. Its documented local root is `%USERPROFILE%\_AERA`; verify the actual checkout and remote instead of assuming this path exists.

For MK163, read `CONSTITUTIONS/00_AUTHORITY.md`, relevant live-model/mirror/export constitutions, `WORLD_CLOCK/CURRENT_MODEL_INDEX.md`, current topic owners, applicable continuity records, and source-boundary guidance. Existing historical instructions remain subordinate to later explicit decisions in their stated scope.

## 3. Inspect and preserve the working state

Before editing:

- Verify each checkout's remote, current branch, current commit and worktree status.
- Preserve uncommitted changes. Use an isolated branch or worktree when needed; do not reset, clean, discard or overwrite unrelated work.
- Check whether any part of this checkpoint is already integrated. Make the operation idempotent: do not duplicate headers, tables, recipe rows or provenance imports.
- Validate the supplied package with its included validator and checksum manifest where provided.
- Confirm that package paths are safe before extraction and do not escape the intended staging directory.
- Keep `_inbox/` local-only. Do not add, delete, move or commit its contents.
- AERA already has root `Executable.md`. Do not add a lowercase root `executable.md` beside it, overwrite that bootstrap casually, or execute it to apply this checkpoint. Retain this new handoff under scoped checkpoint provenance if a repository copy is useful.

Record the actual starting commits in the integration report.

## 4. Preserve the published shaping catalogue

AERA's active master is `L1/SHAPINGS/SHAPINGS_MASTER.csv`, in **L1**, not L2. The verified baseline has **328 rows**: 218 Individual, 106 Summon and four Prime entries, with the existing 11-column schema and stable IDs.

This checkpoint adds equipment/economy work. It does **not** authorize replacing that master again, restoring the obsolete compact checkpoint, renumbering entries, inserting individual character Cards, or changing ranks/basin assignments.

Compare the package's catalogue reference to the current repository. At the verified baseline, preserve its bytes and checksum. If the repository has a later legitimate catalogue change, retain that change and document the reference drift rather than resetting to the supplied snapshot. Record before/after hashes and verify that this integration itself does not modify the master.

Preserve the published realm changes and forbidden standalone Chirality rule. Do not reopen the prior catalogue replacement or convert equipment enchantments into personal Shaping entries.

## 5. Apply approved data with its correct status

The decision ledger and structured model distinguish:

- **Approved:** selected mechanics, prices, counts or scope; integrate as the current standard in the appropriate owner.
- **Derived:** arithmetic computed from selected inputs; publish with the assumptions and exclusions needed to interpret it.
- **Working proposal / benchmark:** useful retained design or pricing example; label it accordingly.
- **Open / TBD:** preserve explicitly and do not supply a guessed value.

Use the exact 25 mm and 7 mm cube records in `data/` for calculations. Keep stored decimal precision through arithmetic and round only displayed money. Do not change cube dimensions, mass calibration, crystal retail rates, diamond charging rules, currency or civilian income to make a new price seem affordable.

Do not represent unpriced vaen, Dust, cutting, custom work or other unresolved components as zero. A crystal subtotal is not automatically a finished item quote.

### Approved prices and mechanics

Apply the package's final Rank 1–5 Card and personal Binding schedules, conventional equipment prices, crystal recipes, 40% independent crystal-harvest buyback, passive/active equipment distinctions, reusable prepared-sigil workflow, and qualitative dimensional resource-bandwidth rule.

Use Rank 1–5 for the standard Card/Binding pricing vocabulary. Do not retain old Foundational/Common/etc labels as competing active rank names. Historical quotations and old records may preserve their literal wording with clear supersession.

Routine enchanting service is the approved **100–200 ELN range**. Treat **150 ELN as the working costing benchmark** where used. Keep service separate from consumables. A coherent enchantment system is the fabrication unit; do not invent a compulsory one-fee-per-microscopic-property rule.

Mass-dependent enchanting means lighter items can use fewer resources. The reduced one-/two-layer robe recipe is a working proposal unless the decision ledger explicitly locks it. It does not establish a universal linear layer-to-crystal equation or finalized prices for all robe tiers.

## 6. Integrate AERA in the existing owners

Use `REPOSITORY_UPDATE_MAP.md` for exact data destinations and any new files. Primary existing owners:

- `L2/ENCHANTING/01_IDENTITY_AND_FABRICATION.md`: prepared reusable closed Binding sigil; target and resource anchors; master designer vs trained operator; resource use depends on the target and modification. Preserve the direct Architect alternative and coherent-system rule.
- `L2/ENCHANTING/02_FOUR_CONFIGURATIONS.md`: preserve the four combinable configurations. Clarify supply mechanisms without replacing them with a button/gesture taxonomy.
- `L2/ENCHANTING/03_ENERGY_SOURCES_AND_SCOPE.md`: personal Genesis supply, crystal/diamond finite reserve, chromatic conduit, and Dust/crystal morphology. Preserve diamond identity and charge-state distinctions.
- `L2/SIGILS_ARCHITECTS_VELIS.md`: reusable physically realized sigil and the four professional applications; preserve ru’ne, full sigil and velis distinctions.
- `L1/INTERFACES/02_BINDING_CIRCLES.md`: only necessary acquisition/manufacture cross-references; preserve personal installed bandwidth and active Card basin exclusivity.
- `L2/TECHNOLOGY/GENESIS_ENHANCED_WEAPONS.md`: separate gravitational load reduction, inertial decoupling, passive impact recoupling, and active impact amplification. Link the standard recipe reference without inventing a physical reduction or damage law.
- `L2/TECHNOLOGY/DIMENSIONAL_RINGS.md` and `L2/TECHNOLOGY/DIMENSIONAL_RING_RECONCILIATION.md`: finite resource-dependent storage bandwidth, distinct from external projection reach and operation energy; preserve recursive topology and inheritance reassignment.
- `L2/ENVIRONMENT/07_GENESIS_MINES.md`: retain existing monochromatic projection, oscillation and finite growth equilibrium. Do not make MK163 Crown ownership a universal framework requirement.

Add the five passive armor Ain and relevant recipe reference at the location specified by the update map; link from the existing enchanting/technology owners and indexes. Avoid a second competing master.

AERA's generic standard/reference should remain reusable. MK163's ELN schedules, royal supply policy, local livelihoods and Kaira's enterprise belong to MK163. AERA may link to that implementation without importing its story as universal canon.

## 7. Integrate MK163 in the existing owners

All following relative paths are under `WORLD_CLOCK/L2_WORLD_CIVILIZATION/`:

- `ECONOMY/GENESIS_CARD_CLASS_PRICES.md`: current Rank 1–5 schedule and clear historical supersession.
- The new personal Binding price owner named in the update map: selected schedule and distinction from object enchanting.
- `ECONOMY/GENESIS_CRYSTAL_MARKET_PRICES.md`: unchanged retail ladder, 40% independent crystal buyback and clearly scoped exceptions/open items.
- `ECONOMY/CURRENCY_AND_COMMODITY_EXCHANGE.md`: Crown primary supply and independence from harvester buyback; links to current price owners.
- `ENVIRONMENT/GENESIS_MINES.md`: Crown control and primary commercial supply, preserving equilibrium and open yield/timing parameters.
- `ECONOMY/MELEE_WEAPON_BASE_PRICES.md`: final unenchanted base prices.
- `ECONOMY/ARMOR_AND_CHAINMAIL_PRICES.md`: final armor benchmarks, explicit robe material/service decomposition, and conditional recalculation examples.
- `TECHNOLOGY/ENCHANTING_AINETH.md`: prepared table/operator model, service range and terminology.
- `TECHNOLOGY/GENESIS_WEAPONS_AND_IMPULSE.md`: selected functions and recipes with unresolved recoil/field engineering preserved.
- `TECHNOLOGY/ARMOR_MATERIALS_AND_ENHANCEMENT.md`: five passive armor Ain, recipes and mass-dependent robe principle; ordinary commercial robes still include only their selected mass/load reduction by default.
- `TECHNOLOGY/GENESIS_CRYSTALS_DUST_AND_VAEN.md`: cube forms, anchor placement and Dust/crystal equivalence, preserving all existing mass math.
- `TECHNOLOGY/DIMENSIONAL_STORAGE.md`: resource bandwidth and expedition hauling; ring/bracelet forms and existing general bracelet-to-ring comparison remain.
- `TECHNOLOGY/SIGIL_CHAINMAIL_RING_FABRICATION.md`: targeted cross-reference if needed; no blanket price multiplier on existing ring-production contracts.
- `ECONOMY/CHROMATIC_INDIVIDUAL_INCOME_SCALE.md`: preserve incomes; use Yellow as the workshop's calibration reference without imposing a saving rate.

Preserve the known canonical spellings, including **Kaira**, **vaen**, **vaelum**, **ru’ne**, **Aineth**, **Ain**, and **Aenith**. Keep historical source quotations literal.

## 8. Reconcile dependent references without inventing decisions

Use `rg` to find active references to old prices, labels, robe assumptions, resource sale rates and obsolete equipment descriptions. Inspect context before editing. Search results inside historical provenance or quoted source material are not automatically defects.

Required dependency review:

1. **Yellow sale contract:** old 49 ELN/100 g and 35+7+7 shares must not silently become a newly invented contract under the 24 ELN/100 g crystal benchmark. Preserve the historical evidence and explicitly record the unresolved scope. Do not generalize the new crystal rate to Dust without a selected decision.
2. **Six basin-access Cards:** existing 100-each/600-total charging-work references require scope review. Do not assign them Shaping catalogue rows or silently derive a 6,600 total. Keep any unresolved relationship visible while applying the general Card schedule.
3. **Robe price model:** remove the old complete 150-ELN mass-reduction allowance once when presenting the new material-plus-service calculation. Do not charge both old and new service for the same operation. Do not combine imputed per-piece labor and actual enterprise salary costs as if both are independent expenses.
4. **Enterprise chronology:** preserve current City52/4, City40/8 and City21/8 assemblers and the scoped production transitions. Do not revert to historical 18-/26-worker models. Capacity, accepted units, sales, revenue and net earnings remain separate.
5. **Special contracts:** do not rewrite negotiated ring orders, private commissions, dated payments or narrative account balances merely because a new generic benchmark changed. List unresolved historical applications in the integration report.
6. **Old armor graphic:** locate the active `LEATHER_ARMOR_AVERAGES.svg` reference. Update active price presentation or clearly mark the old chart historical, retaining original provenance.
7. **White resources:** preserve rare failed-domai formation exceptions, practical Crown supply dominance and existing private harvest possibilities. Do not manufacture White mines, fixed yields or an absolute ownership monopoly.
8. **Storage:** illustrative 20 kg Red versus 5 kg Violet is not a fixed capacity law. Do not turn projection radius into storage volume or introduce automatic sorting, pocket dimensions, death-destruction rules, or device prices.

Unresolved dependencies do not block approved updates elsewhere.

## 9. Preserve provenance and update navigation

Recommended scoped locations, subject to existing repository conventions:

- AERA: `provenance/equipment-economy-2026-12-06/`.
- MK163: `PROVENANCE/WORKSHOP/EQUIPMENT_ECONOMY_2026_12_06/` for supplied workshop evidence and `CHECKPOINTS/EQUIPMENT_ECONOMY_2026_12_06/` for integration/validation reports.

Preserve the delivered authored decision/model/data records with their status and source manifest. Reference snapshots of repository files remain reference evidence; do not blindly copy their old contents over active owners or build a competing repository mirror. Do not import unrelated original attachments merely to inflate the checkpoint.

Update the current model/index/handoff and relevant decision ledger so a later reader finds the new rules in their owning locations. Keep earlier provenance intact and label explicit supersessions. Do not rewrite old root manifests as though they describe the current package unless that manifest's documented scope actually requires it.

## 10. Validate meaningful invariants and report the result

Run the included calculation/validation tools and applicable repository checks. Resolve real failures. Do not invent elaborate tests for simple prose changes.

Verify at least:

- Recipe counts, basin/color labels, 25 mm/7 mm units and exact arithmetic match the package.
- Crystal and equipment totals have correct inclusion/exclusion labels; TBD is never silently zero.
- Current Card/Binding and base equipment tables match the approved schedules.
- Retail crystal prices, mass/charging constants, currency and incomes remain unchanged.
- Buyback example and party-sharing examples distinguish gross proceeds from personal take-home.
- All three handling/recoupling effects are passive; amplification is active; the five standard armor Ain are passive.
- Prepared enchanting still uses a Binding Circle; passive operation does not imply circle-free manufacture.
- Catalogue baseline, IDs, ranks and basin assignments were not modified by this integration.
- Active indexes and local links resolve; source records remain present; no case-only handoff collision or unintended inbox/source overwrite was introduced.
- No unrelated story, calendar, character, realm or mathematical changes were made.

Produce an integration report per repository covering actual starting commit, branch, changed owners, applied decision IDs, arithmetic/validation results, skipped already-integrated work, unresolved items, historical dependencies, and any conflicts. Record the actual final commit SHA if committed. If uncommitted, say so. Clearly state whether anything was pushed; never imply publication from a prepared local commit.

Finish with a concise user-facing account of what changed, what was validated and what remains explicitly open.

