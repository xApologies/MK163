# Live 008 cumulative 03 · Validation

Run from the matched MK163 checkout with Python 3 and Git. The index mode compares the exact staged scope with the pre-integration baseline. After publication use the new commit or the matching fetched branch with the revision option.

```sh
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_008_CUMULATIVE_03/validate.py --staged
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_008_CUMULATIVE_03/validate.py --revision origin/main
```

The [scoped validator](validate.py) compares the register by city independently of row order, checks original member hashes and validates all 24 relative rows including the single insertion. It checks the distinct arrival and writing positions, protected passages, corrected headings, internal links, stale route and case phrases, and both labels of the diagram. It compares the schematic with the frozen Master 43 original, allowing only the two labels to change.

The archive passed path, duplicate, CRC and SHA-256 checks for seven files including six manifest entries. The original ZIP remains local. [CHANGES.json](CHANGES.json) records paths and operations, source SHA-256 values over original bytes and other SHA-256 values over LF text. The inventory itself is an additional tracked file, with no self-hash.

The existing structural check passed with 242 payload files, 76 topic records, 67 author evidence passages, preserved sources, prophecy Git blobs and recombined API parts. It ran with `CHECKPOINTS/TOOLS/validate_live_model.py --root . --manifest CHECKPOINTS/LIVE_MODEL_003_DELIVERY_MANIFEST.json --structural-only` and a report path outside the checkout. The historical Master 43 validator describes that earlier release’s roster, route and file list. It remains unchanged.

## Cumulative results

PASS. All 15 registry rows match, with only the sibling and female assignments at 69 and 49 changed from Live 006. The six Hub I victims and 11 female plus 6 male victims overall reconcile. The 23 previous ledger identifiers remain, OB-018A fills the third visit, and OB-003 remains unchanged. All five visits, the rumor sequence, the direction of spread and the two distinct writing milestones passed. The scoped Markdown check resolved 1,490 local links, including 51 internal fragments. The inventory covers 12 additions and 23 modifications with zero deletions.

[Integration and reverse comparison](INTEGRATION_REPORT.md)
