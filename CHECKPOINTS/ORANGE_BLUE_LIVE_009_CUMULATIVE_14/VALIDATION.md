# Live 009 cumulative 14 · Validation

The [scoped check](validate.py) uses the existing revision 13 media, D14 and link checks. Run at the matched checkout with Python 3, Pillow, pypdf and Git. Set `GIT_EXE` for a Git executable outside PATH. The archive option additionally tests the original local ZIP.

```sh
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_009_CUMULATIVE_14/validate.py --staged --archive _inbox/MK163_Blue_Live009_Cumulative_14_Blue_Complete_Codex.zip
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_009_CUMULATIVE_14/validate.py --revision origin/main
```

## Results

**PASS.** The scoped check resolved 1,564 local links, including 143 fragments.

- The archive contained unique, safe relative paths and no symbolic links. All 65 manifest entries passed CRC and SHA-256 checks. The manifest itself is the 66th member. The published source records and earlier paths account for all 25 current members.
- The unchanged revision 13 validator passed against its own baseline before edits. Its old stopping point at the second arrival and release-specific inventory remain historical. The new check reuses the unaffected functions. Ten PNGs and two original PDFs match their hashes, plate order and page counts. All seven D14 route segments and cumulative distances match the retained CSV. This check covers the supplied route extract.
- All 15 shared case rows remain unchanged, covering 11 female and 6 male victims. Compared the ten personal visits with the [fixture](../../PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_009_CUMULATIVE_14/ORIGINAL/review/BLUE_VISITS.csv) in order, including case counts, descriptions, houses, author context, result and the basis of each lead or dead end. The first six fields match exactly. The last field separates testimony from author-only facts.
- The ledger has 48 entries. The first 41 remain unchanged. OB-040 retains the arrival. OB-041 through OB-046 follow the interview, garden scent, interception, final inquiry, return and report. Both 17-day intervals stand. No new absolute day, Violet scene, fatality or failure of the travel pairing is inferred.
- The repository structural validator passed for 242 payload files, 76 topic records, 67 author passages, source preservation, prophecy blobs and the recombined API parts. Command used `CHECKPOINTS/TOOLS/validate_live_model.py --root . --manifest CHECKPOINTS/LIVE_MODEL_003_DELIVERY_MANIFEST.json --structural-only` with a report outside the checkout.
- The [change inventory](CHANGES.json) records 10 additions, 21 modifications and zero deletions. SHA-256 covers original evidence bytes and LF-normalized active text. The inventory lists its own path separately without self-hashing. The Git check compares every path, operation and blob, checks whitespace and excludes changes outside this set.

[Source coverage and open issues](INTEGRATION_REPORT.md)
