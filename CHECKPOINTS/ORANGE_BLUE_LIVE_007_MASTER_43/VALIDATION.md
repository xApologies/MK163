# Master 43 validation

The [validator](validate.py) checks the scoped index and original sources against the pre-integration revision. The [inventory](CHANGES.json) fixes the expected paths. With the original archive and the AERA checkout available, run from the MK163 root using Python 3.

~~~shell
python -B CHECKPOINTS/ORANGE_BLUE_LIVE_007_MASTER_43/validate.py --index --archive _inbox/MK163_AERA_Blue_Live007_Master43_Codex.zip --aera ../_AERA
~~~

Omit the optional archive and upstream parameters to check the preserved member hashes and local decisions alone. Use the index check on this revision. Later changes require their own scope. Historical checkpoint gates tied to earlier change lists and external repositories were left intact.

## Results

The existing structural validator passed on 242 payload files, 76 topic records and 67 author evidence passages, including source preservation, prophecy blobs and recombined API parts. The [Live 005](../MK163_L2_LIVE_005/VALIDATION.md) and [Live 006](../MK163_BLUE_VIOLET_LIVE_006/VALIDATION.md) checks cover the prerequisite and dependent decisions.

The cumulative check passed for 57 additions, 51 modifications and zero deletions. The inventory excludes unrelated art and all previous receipts. All 3,208 local Markdown links and fragments in the changed active files and reports resolved. The 36 original files were checked separately for byte integrity. All 145 root hashes, the five and six nested member hashes, the exact expanded copies, the dependency and all seven pinned AERA files matched.

The validator checks exact case rows, hub membership, 11 female and 6 male victims, pricing, buyback exclusions, Awakening arithmetic, qualifications, chronology and current writing position. All 1,638 Red day coordinates are intact. Only the Day 899 and 901 event descriptions changed. All 164 dated Orange rows are unchanged. The 23 Blue relative entries stop at City 69. Earlier quoted evidence and the prior Blue contract were checked for preservation. The manual reverse comparison records interpretive boundaries including the unresolved City 70 district question.
