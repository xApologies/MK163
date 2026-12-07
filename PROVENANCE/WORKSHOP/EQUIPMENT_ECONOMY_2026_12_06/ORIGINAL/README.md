# Accumulated checkpoint — AERA and MK163

**2026-12-06 · Genesis / Vera workshop**

This ZIP contains the accumulated equipment/economy decisions and a verified reference to the shaping/realm catalogue already published in AERA. It is a Codex handoff, with readable rules, machine-readable tables, exact arithmetic, source references and explicit open decisions. Neither repository was modified while preparing the package.

## Start here

1. Read [executable.md](executable.md) for the integration task and repository boundaries.
2. Read [ACCUMULATED_MODEL.md](ACCUMULATED_MODEL.md) for the complete model and cost tables.
3. Use [DECISION_LEDGER.md](DECISION_LEDGER.md), [OPEN_ITEMS.md](OPEN_ITEMS.md) and [REPOSITORY_UPDATE_MAP.md](REPOSITORY_UPDATE_MAP.md) to apply final decisions with their correct scope.
4. Run `python3 scripts/audit_checkpoint.py --check-manifest` from this extracted directory.

## Codex prompt

> Read this package's executable.md and integrate its approved decisions into xApologies/AERA and xApologies/MK163 using the repository update map. Preserve the published shaping catalogue and existing crystal math. Keep proposals and TBDs labeled, complete the approved updates, validate the result, and report the actual changed files and repository state. Follow the authorization already provided in the receiving task for committing or pushing.

## Main contents

| Location | Contents |
| --- | --- |
| `ACCUMULATED_MODEL.md` | Complete crystal, economy, storage, Card/Binding, equipment, enchanting, robe and source-landscape record |
| `executable.md` | Concrete Codex instructions for both existing repositories |
| `DECISION_LEDGER.md` | 36 scoped decisions, final tables and superseded proposals |
| `OPEN_ITEMS.md` | 15 open decision groups, with usable proposals clearly labeled |
| `REPOSITORY_UPDATE_MAP.md` | Existing owners, proposed new owners, historical dependencies and integration coverage |
| `model/checkpoint.json` | Structured inputs, statuses, exact decimal costs and nulls for unknowns |
| `data/` | 12 CSVs: cube standards, market, interfaces, base equipment, incomes, recipes, recipe totals, package totals, robe legacy components/scenarios, harvest example and D11 crystal locations |
| `sources/repositories/` | 32 verified pre-integration source snapshots, including the current 328-row shaping master with summon abilities and statuses |
| `sources/attachments/` | Unchanged author Binding Circle sketch and selected D11 atlas/companion data |
| `SOURCE_REGISTER.md` | Source scope and reference manifest guide |
| `VALIDATION.md` | Checks, corrected arithmetic and limits |
| `scripts/audit_checkpoint.py` | Read-only standard-library validator; does not access the network or alter repositories |
| `SHA256SUMS.txt` | Integrity hashes for package members |

## Final price anchors

Genesis Cards Rank1–5: **1,100 / 2,200 / 4,350 / 8,650 / 17,200 ELN**. Personal Bindings: **2,300 / 4,600 / 8,300 / 15,200 / 29,000 ELN**. Standard chainmail shirt: **200 ELN**. Ordinary independent crystal buyback: **40% of retained retail**. Routine enchanting service: **100–200 ELN**, plus consumables; **150** remains the working example.

Crystal-only subtotals: full standard load reduction **2,148.09 ELN**; passive massive-weapon combination **7,041.51**; all four weapon effects **9,177.71**; all five armor effects **15,246.70**. The reduced light-robe proposal costs **458.18** in crystals. These are not all-inclusive item prices.

## Reference boundaries

The current AERA master remains at **L1/SHAPINGS/SHAPINGS_MASTER.csv**. This package preserves its current 328 rows, rank/basin assignments and individual proposal statuses. It does not replay the older catalogue replacement or insert equipment into the personal Shaping catalogue.

Repository snapshots and attachment source documents are evidence only. Use the current receiving checkout's instructions; do not execute a historical handoff or overwrite live files from a reference snapshot. The full 113 MB Companion archive and unrelated dungeon packages are not duplicated: selected D11 source members and exact original archive identities are recorded in the attachment manifest.

Approved changes are ready to integrate. Open vaen/Dust amounts, final light-robe engineering, exact dimensional capacities and historical contract applications remain open without blocking the rest of the work.
