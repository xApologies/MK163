# Live 009 cumulative 13 · Validation

From the matching MK163 checkout, use Python 3 with Pillow, pypdf and Git available. The optional archive argument checks the local ZIP, including its inert history. The fetched revision mode can run without the local archive. Set `GIT_EXE` if Git is outside PATH.

```sh
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_009_CUMULATIVE_13/validate.py --staged --archive _inbox/MK163_Blue_Live009_Cumulative_13_Codex.zip
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_009_CUMULATIVE_13/validate.py --revision origin/main
```

## Results

**PASS** for the supplied revision. The scoped check resolved 1,775 local links, including 139 fragments. All 63 expected paths are accounted for. The only geographic discrepancy flagged for review concerns the selected Green District venues in two small cities.

- Verified safe, unique relative paths, CRCs and all 55 manifest SHA-256 entries. The [source mapping](INTEGRATION_REPORT.md#scope-and-source-record) accounts for 23 current members plus the manifest. The 32 historical archive entries remain in the local ZIP only.
- Confirmed ten distinct 1536 × 1024 PNGs, six standard and four Genesis-enhanced PDF pages, original plate numbers, titles, profile lines and source digests. Rendered and inspected all ten pages. Compared the vehicle rule with the supported exceptions.
- Compared all 15 case records with the Live 008 fixture. The 17 victims comprise 11 female and 6 male. The paid Green cases remain separate. Retained all 24 prior identifiers, updated OB-018A, OB-020, OB-021 and OB-023, inserted OB-022A and extended through OB-040. The other 20 old rows are unchanged.
- Checked the opening caravan, five Hub I stops, regional spread, transit through 42, awakening before direct travel from 67 to 37 and the second arrival before the estate interview. The two 17-day intervals start at the first visit and at dungeon entry respectively. Checked all seven outbound edges and cumulative distances in the [route extract](../../PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_009_CUMULATIVE_13/ORIGINAL/review/D14_ROUTE.csv). Y014 is at 6.405297 miles and Y007 at 9.336167 miles, before local exploration.
- Searched active owners for stale routes, earlier timings and previous resume instructions. Verified the preserved Green macro, older Blue contract, prior resume history and original desk transaction. Checked the Git delta for unrelated paths, historical edits, duplicate assets, deletions and whitespace errors.
- The structural run of `CHECKPOINTS/TOOLS/validate_live_model.py --root . --manifest CHECKPOINTS/LIVE_MODEL_003_DELIVERY_MANIFEST.json --structural-only` with a report outside the repository passed all 242 payload files, 76 topic records and 67 author passages, source preservation, prophecy blobs and recombined API parts. Release-specific Live 008 tests describe its earlier endpoint and remain historical.

[Scoped validator](validate.py) · [Inventory](CHANGES.json) · [Coverage, supersessions and unresolved decisions](INTEGRATION_REPORT.md)

The inventory hashes LF-normalized active text and original source and media bytes. It lists its own path separately to avoid self-hashing.
