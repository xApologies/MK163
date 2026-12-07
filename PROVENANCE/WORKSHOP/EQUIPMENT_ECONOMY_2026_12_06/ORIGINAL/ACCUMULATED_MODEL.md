# AERA / MK163 — accumulated equipment and economy model

**Checkpoint:** 2026-12-06 · **Author:** Genesis · **Status:** complete workshop handoff with explicit open parameters.

This checkpoint gathers the finalized crystal, market, Card, Binding, equipment, enchanting and robe decisions from the current workshop. It also preserves the published shaping and realm baseline that the workshop builds on. It is ready for Codex integration into **xApologies/AERA** and **xApologies/MK163**. Creating this checkpoint has not changed either repository.

AERA owns the reusable fantasy mechanics and standard equipment reference. MK163 owns the ELN economy, Crown policy, local equipment implementation and Kaira's enterprise. The same mechanics can be described in both at their appropriate level; a world-specific price or royal policy does not become a universal AERA law.

## 1. Authority, scope and the published shaping baseline

Latest explicit author corrections supersede earlier proposals only in their stated scope. This document uses six statuses: **APPROVED**, **PRESERVED**, **DERIVED**, **DERIVED_CONDITIONAL**, **WORKING_PROPOSAL**, and **OPEN**. A derived figure is arithmetic, not a new selection. An unresolved cost is unknown rather than zero.

The verified repository heads are:

| Repository | Main commit checked for this checkpoint |
| --- | --- |
| AERA | `870f792d5d90004947acb315db26c091b14ff890` |
| MK163 | `3f627d14775814c1394f691cd2d5f65bc5647425` |

The active AERA master is **`L1/SHAPINGS/SHAPINGS_MASTER.csv`**, in **Level 1**, with **328 records: 218 Individual, 106 Summon, and four Prime**. A byte-verified copy is included under `sources/repositories/AERA/` for reference. It carries each summoned entity's existing abilities, notes and status. This equipment checkpoint preserves that catalogue; it does not replace it again or restore the earlier compact live model. Most basin assignments remain working defaults in the published source: the checkpoint does not silently turn them into historical author locks. [Published master](https://github.com/xApologies/AERA/blob/870f792d5d90004947acb315db26c091b14ff890/L1/SHAPINGS/SHAPINGS_MASTER.csv)

The fourteen architectures remain:

| Rank | Architectures |
| --- | --- |
| 1 | Burst; Plane |
| 2 | Orb; Ring; Wave |
| 3 | Arc; Field; Shard; Dome |
| 4 | Shield; Link; Anchor |
| 5 | Beam; Projectile |

Rank, basin count, interface quality and actual energy draw remain distinct. Ordinary standard catalogue entries require two to five basins. The four standard Primes—Genesis, Coherence, Decoherence and Resonance—are all **Rank 5 and six basins**. Advanced Cardsmithing or vaen-assisted engineering may reduce a particular interface's basin requirement; those exceptions are not inserted into the general master.

Protected standard examples are Fire Orb / colloquial Fireball **ROB**, Genesis Shield **OYGB**, CSR Flight **OYBV**, and Genesis Beam **YG**. Fire Orb and Fire Projectile are separate catalogue operations/cards; the latter is the higher-rank projectile form discussed in the workshop. Manipulation remains present, including Fire Manipulation and metal manipulation. The published metal enumeration and its qualifications are preserved unchanged.

The already-published realm assignments remain:

| Realm | Native race | Current specialization |
| --- | --- | --- |
| Red | Dragons | Dimensional Geometry; Chirality; third specialization open |
| Orange | Vaelith | Coherence and Decoherence only |
| Yellow | Primordials | Resonance and Elemental Transduction |
| Green | Sprites | Resolution; existing rules protected |
| Blue | Leviathans | Genesis Expression |
| Violet | Unicorns | Genesis Field Topology; direct field weaving |

Elemental Transduction moved from Red to Yellow. Regeneration and Rebirth were removed from Orange as separate disciplines; restorative topology is handled through Coherence. Resonance combines **Genesis Expression, Coherence and Chirality**, supporting maintained personal augmentation. Standalone Chirality is forbidden, with no Chirality Card or Binding manufacture. Composite Resonance legality and native Dragon enforcement remain open; the standalone prohibition is not extended to those questions by inference. [Current catalogue rules](https://github.com/xApologies/AERA/blob/870f792d5d90004947acb315db26c091b14ff890/L1/SHAPINGS/CATALOGUE_RULES.md)

## 2. Protected crystal standards

The existing crystal math remains unchanged. A large standard cube is **25 mm = 2.5 cm on each edge**, with volume **15.625 cm³**. A small standard cube is **7 mm = 0.7 cm on each edge**, with volume **0.343 cm³**. A 25 mm Red Genesis cube weighs **100 g**. The sizes are edge lengths, not surface areas or millimeters accidentally substituted for centimeters.

| Basin | 25 mm mass (g) | 7 mm mass (g) | 25 mm raw value (ELN) | 7 mm raw value (ELN) |
| --- | --- | --- | --- | --- |
| Red | 100.0 | 2.1952 | 20.0 | 0.43904 |
| Orange | 122.278867046 | 2.684265689 | 42.797603466 | 0.939492991 |
| Yellow | 143.106720749 | 3.141478734 | 85.86403245 | 1.88488724 |
| Green | 160.00868155 | 3.512510577 | 176.009549705 | 3.863761635 |
| Blue | 173.988081636 | 3.819386368 | 400.172587764 | 8.784588647 |
| Violet | 183.530506731 | 4.028861684 | 917.652533653 | 20.144308419 |

These are the recorded raw-material values at the preserved mass-based retail rates. They exclude unselected cutting costs or specialist markup. Calculations use the exact decimal strings from the existing twelve-row reference; no two-decimal per-cube rounding occurs before multiplication. Small source precision differences from recomputing rounded grams do not change the displayed totals. The original source CSV is included unchanged. [Twelve-row mass and crystal-price reference](https://github.com/xApologies/MK163/blob/3f627d14775814c1394f691cd2d5f65bc5647425/PROVENANCE/WORKSHOP/DIPLOMATIC_POUCH_015_2026_11_10/014/ALL_12_MASS_AND_CRYSTAL_PRICE_RECORDS.csv)

The six discrete mass calibrations remain **H = [1, 13, 143, 1001, 5005, 15015]** with `m25 = 100 g × [1 + 0.2 log10(H)]` and `m7 = m25 × (7/25)^3`. The charging calibration **C = [1, 3, 9, 18, 36, 72]** is a separate system. It must not replace H in the mass formula. White is a six-basin superposition, not a seventh independent basin, and its cube mass remains open.

Genesis crystals are structured Genesis energy. Genesis Dust is the same energy resource in fine crystalline form. The distinction is morphology; pulverizing a resource does not automatically evade its dimensional storage demand. Dust and an intact crystal can still have different recipe roles, processing needs and market terms. Dust can be recovered from Eldris and produced by alchemical breakdown of crystals. Existing identity-bearing **vaen** remain a distinct resource.

Genesis diamonds are energy reserves with their own structure, charging and pricing. A reserve does not automatically replace the intrinsic basin-specific crystal structure required by a recipe. The retained additive fictional diamond mass rule uses carbon mass of **1.205645 g for 7 mm** and **54.921875 g for 25 mm**, plus the matched energy mass. This checkpoint changes no diamond exchange or charging schedule.

## 3. Resource supply and exchange economics

Ordinary Red–Violet Genesis mines are the principal commercial supply. Local environmental structure isolates a basin in a prism-like projection of the Genesis field. Mines oscillate and can replenish harvested crystals, subject to the existing equilibrium rule: at stable crystalline capacity, oscillation continues without additional net growth. There is no selected universal replenishment period or mass yield. [Existing AERA mine mechanism](https://github.com/xApologies/AERA/blob/870f792d5d90004947acb315db26c091b14ff890/L2/ENVIRONMENT/07_GENESIS_MINES.md)

In **MK163, the Crown controls the mines and supplies the public exchange**. The new harvester buyback is a separate transaction: independent dungeon harvesters sell ordinary crystals for **40% of the unchanged retail reference**. The Crown's primary supply is not paid through this 40% rule.

| Basin | Retail / kg (ELN) | Independent harvester / kg (ELN) |
| --- | --- | --- |
| Red | 200 | 80.0 |
| Orange | 350 | 140.0 |
| Yellow | 600 | 240.0 |
| Green | 1100 | 440.0 |
| Blue | 2300 | 920.0 |
| Violet | 5000 | 2000.0 |
| White | 31000 | OPEN |

White retains its exceptional **31,000 ELN/kg retail reference**. Its supply comes from domai central cores and rare failed domai-forming collapses, not ordinary White mines. Crown-associated forces dominate the more dangerous Yellow-through-Violet domai harvests; Red/Orange opportunities can be exploited by vaelum and some noble houses. Practical supply dominance does not establish an absolute legal monopoly over every White resource. The rare failed-collapse story exception is preserved. No new White Dust price or White cube mass is selected.

The 40% decision is recorded for ordinary raw crystals. A universal Dust buyback schedule and White buyback remain open. Existing Yellow Dust retail parity remains source-scoped evidence; it does not authorize a new all-basin Dust price ladder.

### The selected harvest example

Twenty kilograms of Yellow, six of Orange, and three of Red sell for:

| Harvest | Calculation | Gross ELN |
| --- | --- | ---: |
| 20 kg Yellow | 20 × 240 | 4,800 |
| 6 kg Orange | 6 × 140 | 840 |
| 3 kg Red | 3 × 80 | 240 |
| Total | 29 kg | **5,880** |

The corresponding retail reference is 14,700 ELN. An equal seven-way split is **840 ELN each before expedition costs or contractual allocations**. The example does not establish a normal trip yield, a solo haul, equal contractual shares, or guaranteed survival.

Vaelum enter dungeons to earn their living. They may also keep suitable harvests for their own Bindings, Cards or other commissions. Accepted client-supplied materials reduce the material purchase component of a quote; the workshop is still paid for its service and any additional inputs. Do not sell the same materials in an accounting example and also count them as retained, or charge their retail purchase a second time after they are supplied.

Dungeons replenish resources and Eldris through their environmental cycles and provide the ordinary delving community's training and income setting. Domai and Genesis storms are more chaotic, advanced expeditions. Danger, party division, access, hauling and possible loss of the bearer constrain cash flow. No new fixed mortality rate, encounter quota, expedition duration or low-yield cap is imposed simply to force a grind.

### Existing contract dependency

The old Yellow market owner uses **49 ELN/100 g wholesale**, with **35 + 7 + 7** divided among a vaelum and two contracted supports. The new ordinary crystal benchmark is **24 ELN/100 g**. Codex must mark the generic benchmark's supersession while preserving the historical contract and identifying its unresolved application. It must not invent replacement shares or retrospectively recalculate a dated payment. [Existing market and contract evidence](https://github.com/xApologies/MK163/blob/3f627d14775814c1394f691cd2d5f65bc5647425/WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/GENESIS_CRYSTAL_MARKET_PRICES.md)

## 4. Dimensional storage and expedition hauling

The projected radius is the external distance at which an object can be selected for storage. It is not the ring's internal storage capacity. The existing recursive topology, selection, conservation and retrieval model is preserved.

The approved addition is a **finite storage bandwidth**. Structured Genesis resources impose a greater storage demand per unit mass than ordinary equipment, and higher-energy basin structures impose more demand than lower-energy ones. This applies to both crystals and Dust. The demand is separate from projection reach, external physical load and energy used to operate the device.

The example of storing **20 kg Red versus 5 kg Violet** illustrates the intended relationship. It does not select an exact fourfold multiplier, a universal device capacity or an intermediate-basin curve. Exact capacity, resource coefficients, pricing, mixed-load allocation and numerical performance remain open.

MK163 uses **rings and bracelets**. Preserve the existing general statement that a comparable bracelet can hold roughly two to three times a ring's capacity; this is not a universal comparison between every bracelet and every higher-quality ring. Lower-quality devices are cheaper and more limited; White-quality devices are expensive capital. Affluence can buy access early, while many beginners rely on backpacks and shared loads.

Dungeon hauling uses carried expedition equipment or dimensional devices. A vaelum may buy a shared device carried by one member. If that member falls and the group cannot recover the item, the expedition may lose the cargo. This is a logistical risk, not a new rule that death destroys storage or makes it automatically available to another person. Multiple devices add expense and capacity. No caravan throughput is assumed inside the dungeon.

## 5. Cards, personal Bindings and the economy's reference population

Use **Rank 1 through Rank 5** for these price schedules. The older Foundational/Common/etc class names are historical and no longer active rank labels.

| Rank | Genesis Card (ELN) | Personal Binding (ELN) |
| --- | --- | --- |
| 1 | 1,100 | 2,300 |
| 2 | 2,200 | 4,600 |
| 3 | 4,350 | 8,300 |
| 4 | 8,650 | 15,200 |
| 5 | 17,200 | 29,000 |

These are the finalized MK163 standard schedules recovered from the workshop. They do not imply a price per required basin, a color multiplier, a kilogram of crystal per Card, or a fee for an object enchantment. Special interface improvements, exceptional materials and custom work retain their own pricing questions. [Existing owner to update](https://github.com/xApologies/MK163/blob/3f627d14775814c1394f691cd2d5f65bc5647425/WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/GENESIS_CARD_CLASS_PRICES.md)

Genesis Cards provide a transferable prepared interface. An active Card exclusively occupies its required personal basins; those basins cannot simultaneously support another Card, a Binding or native use by that person. Inactive Cards release that exclusive use. A personal Binding is permanently installed and uses its established installed-bandwidth model, but it does not intrinsically reserve its required basins exclusively whenever present. An active Card can still block the basins the Binding needs. Concept, control, compatible supply and fatigue remain relevant; possession does not confer mastery.

Employer-owned Cards support ordinary businesses. A smithy can own thermal and general metal manipulation Cards and train workers to use them; every smith need not personally buy the equipment. General Metal Manipulation remains a Rank 3 catalogue operation. Flight is a major civilian use, but this checkpoint does not select a separate discounted Flight price or change the catalogue's ranks.

The reference income schedule remains:

| District | ELN/month | ELN / 11 accounting months |
| --- | --- | --- |
| Red | 310 | 3410 |
| Orange | 580 | 6380 |
| Yellow | 890 | 9790 |
| Green | 1290 | 14190 |
| Blue | 3000 | 33000 |
| Violet | 5100 | 56100 |

The workshop uses **Yellow district income as its primary calibration**, while Red and Orange represent constrained entry-level purchasing. The economy includes readily available diverse vegetarian food supplied by Genesis agriculture; housing, food and clothing are central recurring needs. No complete household budget or mandatory savings fraction has been fixed. A six-month or multi-year saving example is a narrative affordability illustration, not a universal promise.

Long lives make extended saving periods plausible. Preserve the existing approximate AERA ranges: innate Neurogenesis about 130 years on average; six chromatic potions around 250–270; White Awakened typically **400–500**, with exceptional historical individuals around 700. Advanced maintenance can extend the applicable ranges. The author's qualitative aging clarification is normal childhood and puberty, slowing in early adulthood, a prolonged youthful appearance, and faster decline near the end of life. Ages 20–50 looking youthful are illustrative; no aging equation or guaranteed death age is selected. [Longevity source](https://github.com/xApologies/AERA/blob/870f792d5d90004947acb315db26c091b14ff890/L1/NEUROGENESIS/04_LONGEVITY.md)

**Access-Card dependency:** existing charging-work examples describe six single-basin access Cards at 100 ELN each / 600 total. Those access interfaces are not automatically replacement Shaping rows. The new Rank 1 price does not by itself authorize a 6,600 ELN access kit. Codex should preserve the distinction and flag the unresolved price scope while applying the selected Shaping Card schedule.

## 6. Conventional equipment before enchanting

Sigil-grown metals and transduction-assisted manufacture keep conventional materials relatively inexpensive. The approved final adjustment is **three times the old ordinary weapon/leather benchmarks**, with the chainmail shirt explicitly returned to its existing **200 ELN** price.

| Base item | ELN |
| --- | --- |
| Standard sword | 105 |
| Large waraxe | 90 |
| Warmaul | 60 |
| Massive sword | 495 |
| Massive axe | 495 |
| Massive maul | 495 |
| Light mycelium leather | 150 |
| Medium mycelium leather | 330 |
| Full mycelium leather | 540 |
| Standard chainmail shirt | 200 |
| Full leather plus chainmail shirt | 740 |

These are base items before enchantments, personal Bindings, embedded energy reserves, conduit hardware or specialist inscription. The 740 ELN leather-and-shirt comparison is an arithmetic sum, not a new discounted product. Leather here refers to the established mycelium-derived material. Steel is an engineered alloy; inexpensive elemental feedstock does not make all fabrication or skilled labor free.

The existing shirt reference uses about 23,000 rings priced at 80 ELN. The remaining 120 ELN covers assembly, finishing and the other pricing components; it is not automatically pure profit. The threefold adjustment does not multiply already-agreed robe ring prices, supplier contracts or wages.

The massive sword, axe and maul all use the same selected standard enhancement recipes below. Their 495 ELN base price is a small component of a fully enhanced weapon. Specialty activated weapons are custom commissions; no universal final price or inscription fee is selected.

## 7. Enchanting, Binding Circles and professions

**Aineth** is enchanting; an **Ain** is the persistent property; an **Aenith** is the enchanted object. **ru’ne** are individual markings and pathways, while a complete prepared sigil is the closed functional structure. A Binding Circle is the generic prepared structure with anchors; it is not restricted to a permanent personal Binding.

The final clarification is explicit: **passive object enchanting still uses a Binding Circle / prepared closed sigil during manufacture**. Passive describes how the resulting property behaves, not the absence of a fabrication circle. The earlier simplification “passive means no Binding Circle” is superseded.

The enchanter puts the object on its target anchor—folding a robe if needed—places the appropriate crystal cubes and vaen at the designated resource anchors, adds any recipe-required Dust, checks the setup, and activates the prepared system. The designated consumables are used in the restructuring. The properly constructed sigil apparatus remains reusable, with ordinary maintenance and setup costs.

The author sketch has **six anchors total: one violet central target and five peripheral anchors**. Its colors identify diagram positions; they do not assign those anchors to corresponding Genesis basin colors. A Red-colored position can hold another basin's cubes if that is what the sigil requires. The black strokes depict ru’ne. This is an explanatory sketch, not a universal six-anchor engineering specification. The unchanged image is included in `sources/attachments/BINDING_CIRCLE_AUTHOR_SKETCH.jpg`.

A master designs or constructs the sigil. A trained operator can repeatedly prepare and run an established table without redesigning the mathematics for every customer. The author's technician comparison explains this division of labor. It does not establish that a novice can ignore training, material compatibility or the prepared operation's instructions.

| Professional application | Target and purpose |
| --- | --- |
| Cardsmithing | Create or alter a Genesis Card |
| Personal Binding practice | Restructure a person's Genesis field with the selected Binding |
| Alchemy | Transduce materials or prepare an alchemical product |
| Enchanting | Establish a persistent property in an object |

These are four uses of prepared sigils, not four new energy basins or a hierarchy of ranks. Preserve the existing direct Architect fabrication route as a separate method. It is not automatically priced or supplied like a routine prepared-table service.

### Service price

Routine enchanting service is approved at **100–200 ELN** for use of the prepared setup and the trained operator's work. **150 ELN is the working costing benchmark within that range.** Consumable crystals, any required vaen or Dust, and custom work are additional unless a particular quote explicitly includes them. The routine fee accounts for use of the existing sigil and normal setup/operation; a new bespoke sigil design is a different commission.

Preserve the current coherent-system rule: one operation can realize a coherent enchantment system. Independent systems can need separate resource sets and operations. Counting five named properties does not, by itself, prove five obligatory service fees. No package discount or mandatory multi-operation tariff is selected. [Existing fabrication owner](https://github.com/xApologies/AERA/blob/870f792d5d90004947acb315db26c091b14ff890/L2/ENCHANTING/01_IDENTITY_AND_FABRICATION.md)

### Power supply and activated specialty equipment

The workshop distinguished three supply mechanisms:

| Mechanism | Function |
| --- | --- |
| Personal Genesis input | The user supplies energy into the item's operational sigil network |
| Finite reserve | A suitable Genesis diamond or crystal supplies stored energy until depleted |
| Chromatic conduit | Embedded crystals connect the designed sigil system to the required basin supply |

Touch and pressure can be controls, but they are not the three supply mechanisms. A finite reserve and a conduit are not automatically interchangeable. Preserve the existing four combinable enchanting configurations—intrinsic, activated, finite-reservoir and chromatic-conduit—rather than replacing them with a competing three-button classification.

Custom weapons can include crystal or diamond mounts and engraved operational sigils extending along the grip and weapon. The sigil smith connects the supply arrangement to the designed activated function. The workshop did not standardize their mount cost, engraving labor, activation gesture, reserve life or fatigue law.

## 8. Standard weapon and armor crystal recipes

In the table, **“25 mm / 7 mm” means the number of large cubes followed by the number of small cubes for that basin**. It does not mean a mixed dimension or a ratio. The seven standard recipes are approved. The last row is the retained lighter-robe working proposal.

| Property | 25 mm / 7 mm counts by basin | Crystal subtotal (ELN) | Status |
| --- | --- | --- | --- |
| Gravitational Load Reduction | Red: 6 / 2; Blue: 5 / 3 | 2148.09 | APPROVED |
| Inertial Decoupling | Orange: 3 / 1; Green: 4 / 1; Blue: 4 / 1 | 2446.71 | APPROVED |
| Impact Recoupling | Orange: 3 / 1; Green: 4 / 1; Blue: 4 / 1 | 2446.71 | APPROVED |
| Impact Amplification | Red: 2 / 1; Orange: 3 / 2; Yellow: 4 / 2; Blue: 4 / 2 | 2136.20 | APPROVED |
| Impact Attenuation | Orange: 3 / 2; Green: 3 / 2; Blue: 3 / 2 | 1884.11 | APPROVED |
| Structural Reinforcement | Yellow: 2 / 1; Green: 3 / 2; Violet: 3 / 0 | 3462.33 | APPROVED |
| Genesis Energy Attenuation | Red: 3 / 2; Green: 2 / 1; Blue: 3 / 2; Violet: 4 / 0 | 5305.46 | APPROVED |
| Reduced robe Gravitational Load Reduction proposal | Red: 2 / 1; Blue: 1 / 2 | 458.18 | WORKING_PROPOSAL |

### Weapon behavior

Gravitational Load Reduction reduces experienced gravitational load. Inertial Decoupling makes acceleration and handling easier. Impact Recoupling restores the intended coupling under the impact condition automatically; it is **passive conditional behavior**, not an activated player command. Impact Amplification is the separate **activated** addition of impact/impulse through the selected engineered system.

These four effects remain distinct. The first three are passive; amplification is optional and active. The same standard quantities apply across the three massive weapon forms. The final Inertial Decoupling small Blue count is **one**, and Impact Recoupling uses the same recipe. The final Amplification Blue count is **four large and two small**. No reduction percentage, damage multiplier, free-energy mechanism, recoil solution or absolute weightlessness is selected.

### Armor behavior

The standard armor set contains five passive Ain: Gravitational Load Reduction, Inertial Decoupling, Impact Attenuation, Structural Reinforcement and Genesis Energy Attenuation. Impact Attenuation reduces transmitted physical impact. Structural Reinforcement protects the integrity of the armor. Genesis Energy Attenuation reduces harmful Genesis-energy exposure rather than conferring total immunity.

The final Impact Attenuation recipe is **three large and two small each in Orange, Green and Blue**; the later “across the board” correction supersedes the first Orange small-cube count. Structural Reinforcement has **three large Violet and no small Violet**. Genesis Energy Attenuation has **four large Violet and no small Violet**.

Thermal Negation is removed from this standard armor list. That does not require deleting every historical custom example, but it is not an extra sixth standard recipe. All five properties operate passively once fabricated; their manufacture still uses the prepared sigil. A robe does not automatically receive all five simply because it is made of chainmail.

### Aggregate raw-crystal costs

| Reference combination | 25 mm cubes | 7 mm cubes | Crystals only (ELN) |
| --- | --- | --- | --- |
| Massive weapon passive reference | 33 | 11 | 7041.51 |
| Massive weapon all four reference | 46 | 18 | 9177.71 |
| Armor all five reference | 51 | 22 | 15246.70 |

These totals exclude the base item, service, vaen, additional Dust and custom hardware/inscription. The all-four weapon subtotal is not a mandatory purchase: a weapon can use the selected passive handling package without optional activated amplification. The armor all-five subtotal is a comparison for the full reference combination, not the price of every suit of armor or every robe.

Using exact recorded cube values gives Gravitational Load Reduction **2,148.09**, Inertial Decoupling **2,446.71**, Impact Attenuation **1,884.11**, and the all-five armor combination **15,246.70 ELN**. Earlier workshop figures differing by one cent are corrected here. Recipe counts and protected underlying standards are unchanged. Aggregate amounts are rounded after summing unrounded terms, so a sum of separately displayed rounded lines can differ by a cent.

## 9. Chainmail robes and mass-dependent enchanting

The amount of crystal needed for load reduction depends on the target's actual mass and the intended modification. A lower-mass one- or two-layer robe can require fewer resources than a five-layer robe. “Garment grade” versus “combat grade” is not the governing distinction. Layer count is useful for comparing related designs; it is not a complete engineering equation by itself.

The five-layer robe remains a substantial metal object before enchanting. The discussion's approximately 300-pound example conveys the mass scale; it is not a certified mass or a new fixed ring count. Its full reference GLR recipe is expensive, and the author accepts this. Kaira's originals are limited-production specialty garments. Wealthier buyers can afford them; ordinary one- through five-layer copies spread the Transductionist identity more widely.

Higher-layer garments are intended to provide opacity and everyday wear, with load reduction giving a very light wearing experience. Preserve the existing fitting, weave, durability and material qualifications. Metal is durable, but the conversation does not create indestructibility, automatic self-repair or identical opacity for every layer count.

### Reduced recipe and the meaning of “cut the cost”

The retained lighter-robe proposal uses **Red: two 25 mm plus one 7 mm; Blue: one 25 mm plus two 7 mm**. Its crystal subtotal is **458.18 ELN**. This is approximately **78.67% lower** than the full 2,148.09 ELN reference, leaving about 21.33% of its crystal cost. It is not exactly a two-thirds reduction. The author approved the mass-dependent principle; exact certified recipes for every one-, two-, three- and four-layer product remain open.

The proposal may be used for a labeled costing example. It must not be installed as a guaranteed recipe for every light robe or turned into a universal linear `layers/5` material rule. Three- and four-layer recipes are not filled in by interpolation.

### Price decomposition without double counting

The inherited model used ring material `170 × layers`, reference labor `100 + 40 × layers`, an old 150 ELN complete mass-reduction allowance, and a 100 ELN ordinary margin. Original five-layer robes used a 250 ELN reference margin; later Registry terms were 1,550 wholesale and 1,700 retail, including 150 of Registry markup. Those inputs and contracts are retained as evidence, but the old complete 150 allowance no longer covers the newly explicit full crystal cost.

For a comparison that retains the other components:

`conditional new price = old total − old 150 allowance + new crystal subtotal + chosen service fee + other required unpriced inputs`

| Conditional example | 100 ELN service | 150 ELN benchmark | 200 ELN service |
| --- | --- | --- | --- |
| One-layer copy / reduced proposal | 968.18 | 1018.18 | 1068.18 |
| Two-layer copy / reduced proposal | 1178.18 | 1228.18 | 1278.18 |
| Five-layer standard copy / full reference | 3498.09 | 3548.09 | 3598.09 |
| Five-layer original wholesale / full reference | 3648.09 | 3698.09 | 3748.09 |
| Five-layer original Registry retail / full reference | 3798.09 | 3848.09 | 3898.09 |

The one-/two-layer examples use the **working reduced recipe**. The five-layer examples use the approved full reference recipe. Every row is conditional on retaining the source's other components. These are not finalized all-inclusive quotes; required vaen, additional Dust or custom work cannot be treated as zero. The 150 ELN column is a benchmark, not a newly fixed universal tariff. The five-layer original Registry example includes the retained 150 retail markup once.

Ordinary robes include their selected mass/load reduction. The other protective Ain are optional purchases, not automatic extras. A robe's price therefore need not include the all-five armor crystal subtotal.

### Production and accounting continuity

The initial trained workshop uses **four smiths × three robes/month = twelve/month capacity**. Capacity is not guaranteed sales. This is compatible with originals being specialty items and with cheaper copies spreading independently.

Current later enterprise continuity is **City52: four smiths; City40: eight; City21: eight—twenty total**, not the earlier eighteen- or twenty-six-worker versions. Preserve existing transitions and City21's selected eight-per-ten-day cycle. Do not infer a new combined sales schedule. [Current robe/enterprise owner](https://github.com/xApologies/MK163/blob/3f627d14775814c1394f691cd2d5f65bc5647425/WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/ARMOR_AND_CHAINMAIL_PRICES.md)

Per-piece reference labor and actual enterprise salaries are different accounting presentations. Historical enterprise examples used direct ring/enchantment costs, salaries of 580 ELN per smith per month, and the initial 130 ELN monthly Registry management fee. Recalculating a business must not charge an imputed 300 ELN per-piece labor amount and also count the full salaries as unrelated additional labor. Historical negotiated prices, special commissions and realized account balances remain source-scoped until their application is reconciled.

The updated economic model can be integrated immediately. Codex should show which generic tables are superseded and which specific historical contracts remain unresolved, without guessing a story date for repricing or an actual net income.

## 10. Dungeon-resource source checkpoint

The supplied **G03 atlas is D11**. Its reference graph contains **236 nodes and 490 passages**, with 36 interstratum connections and 255 independent cycles. The companion adds 36 proposed environmental regions and 28 water features. Its four crystal-field regions assign these nodes:

| D11 stratum | Proposed crystal-field nodes | Node identifiers |
| --- | --- | --- |
| R | 4 | R002, R004, R005, R017 |
| O | 6 | O007, O010, O011, O014, O026, O027 |
| Y | 7 | Y040, Y048, Y050, Y051, Y052, Y059, Y061 |
| G | 9 | G021, G023, G030, G034, G038, G039, G050, G059, G065 |

Those 26 crystal-field nodes are **node coverage**, not square mileage, reserve mass, mining probability or recoverable tonnage. The companion is an authored environmental proposal. Crystal descriptions and wet-margin recesses locate opportunities; they do not select how many kilograms a party can safely extract.

The checkpoint includes the relevant D11 graph, region/node/passage/resource data and their source identifiers, plus the author sketch. It does not duplicate the full 113 MB multi-dungeon Companion archive or unrelated historical atlas packages. Selected files are unchanged, and `sources/attachment_manifest.json` identifies their original archive names, exact members and SHA-256 hashes. The preserved graph hash is `3e2685263e31213c9342469778464e57d0e139a4ce85d309479b9787c0a0b077`.

No map geometry, route, ecology assignment, fixed encounter, expedition day or population estimate is changed by this economics checkpoint. Resource economics remain compatible with the existing landscape while quantitative harvest yields stay open.

## 11. What is ready to integrate and what remains open

Codex can integrate the selected price schedules, cube recipes, exchange rule, Crown supply distinction, storage-bandwidth principle, passive/active functions, prepared-table workflow and mass-dependent robe rule now. The published shaping and realm catalogue is already integrated and must be preserved.

Remaining parameters include vaen identities and amounts; additional Dust per process; cutting/processing costs; exact per-rank Card/Binding consumable requirements; bespoke sigil and activated-weapon service prices; exact light-robe recipes and complete retail schedule; quantitative dimensional capacities and prices; dungeon extraction yields/replenishment periods; broader Dust/White buyback; access-Card pricing scope; and application of changed generic prices to existing contracts.

These open items are recorded in `OPEN_ITEMS.md`. They do not invalidate the approved model or require the whole integration to wait. `executable.md` and `REPOSITORY_UPDATE_MAP.md` identify the target repositories, owning files, required dependency review, and validation steps.

## 12. Package evidence and reproducibility

`model/checkpoint.json` holds the structured model, including explicit nulls for unknown values. `data/` contains the price schedules, exact cube standards, per-basin recipes, independently auditable totals, robe scenarios and D11 location table. `scripts/audit_checkpoint.py` verifies arithmetic, source hashes, fixed counts, statuses and protected catalogue invariants. `SHA256SUMS.txt` covers package members other than itself.

`sources/repository_manifest.json` records 32 pinned repository files, verified against Git blob hashes. Their copied contents are evidence for the pre-integration state, not replacement files. `sources/attachment_manifest.json` records the selected attachment data. The decision ledger identifies latest corrections and retained proposals. This is a consolidated decision record, not a claim to have recovered every word of an unavailable prior chat.
