# Checkpoint validation

This report concerns the delivered checkpoint, not a completed repository integration. Both repository heads were checked and pinned during preparation; neither repository was edited.

## Reproduce

From the extracted package directory:

```bash
python3 scripts/audit_checkpoint.py --check-manifest
```

Requires Python 3 standard library only. The command reads the checkpoint, prints a JSON result and exits. It does not change files, call a service, or write to either repository. `SHA256SUMS.txt` excludes itself and covers every other packaged file.

## Verified during preparation

- Source snapshots reproduce their recorded Git blob hashes; 32 repository files are preserved.
- Current shaping master is byte-identical: SHA-256 `6c26f926c5caaf3bab8dee82891060d2cf200c6741a9f918ff2480c402b07832`, 328 unique IDs, 218 Individual / 106 Summon / 4 Prime, 11 columns.
- Protected Fire Orb / Shield / CSR / Beam basin sets, ordinary basin ranges and four Rank 5 six-basin Primes remain intact.
- All twelve 25 mm / 7 mm cube records retain their dimensions, masses and separate H/C calibrations.
- Seven approved standard recipes plus one labeled light-robe proposal reproduce exact input counts and Decimal totals.
- Rank 1–5 Card/Binding schedules, base equipment, 40% ordinary buyback, income preservation, the 5,880 harvest example and 840 equal-share illustration are checked.
- Service 100–200 is distinct from the 150 benchmark; conditional robe examples remove the legacy 150 allowance once.
- Unknown vaen, additional Dust, capacity, yield and broader buyback values remain unknown rather than zero.
- D11 graph hash, source counts and 26 proposed crystal nodes remain intact. The author sketch is unmodified.
- Final ZIP integrity and member hashes are checked after packaging.

## Rounding corrections

| Calculation | Correct crystal-only subtotal (ELN) |
| --- | ---: |
| Gravitational Load Reduction | 2,148.09 |
| Inertial Decoupling | 2,446.71 |
| Impact Recoupling | 2,446.71 |
| Impact Amplification | 2,136.20 |
| Impact Attenuation | 1,884.11 |
| Structural Reinforcement | 3,462.33 |
| Genesis Energy Attenuation | 5,305.46 |
| Three passive weapon components | 7,041.51 |
| All four weapon components | 9,177.71 |
| All five armor components | 15,246.70 |
| Reduced light-robe proposal | 458.18 |

The corrected cents supersede earlier informal rounded figures. There is no change to recipe counts or the protected crystal standard. Aggregate costs use unrounded components before final rounding.

## Limits of verification

Validation confirms the source identities, selected arithmetic and internal status consistency. It does not finalize vaen/Dust requirements, certify performance or mass-scaling laws, approve conditional robe quotes as tariffs, establish stocks/yields, or resolve historical contracts. After integration, Codex must run relevant receiving-repository checks and report the actual changed files and commit state.
