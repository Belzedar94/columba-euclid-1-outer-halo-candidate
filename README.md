# Columba-Euclid-1 (`Euclid J054202.9-412637`) -- R3 Hermetic Verification Bundle (`bundle_p2_v3/`)

**Title:** `Columba-Euclid-1` (`Euclid J054202.9-412637`): A Candidate Compact Overdensity of Predominantly Unresolved Sources in Euclid DR1 (`TS = 67.28`, `r_h = 7.97"`, `4/4` Brightest Matched in DES DR2; No Unequivocal Prior Identification in Audited Archives, SIMBAD Pending) -- Candidate Extreme Outer-Halo Ultra-Faint Stellar System (Distance Open Pending Deep MSTO & Spectroscopy).

This self-contained, 100% offline, bare-Python 3.12 (`numpy + scipy + matplotlib` only) verification bundle is the **R3 closure** for Wave 8 Front 40, addressing every quantitative, figure, traceability, and editorial finding in `results/wave6_codex_dark_fronts/ASTRA_AUDIT_COLUMBA_EUCLID_1_R2.md`. Both earlier sealed archives (`bundle_p2/` and `bundle_p2_v2/`) remain 100% untouched.

---

## Discovery Classification Scale v1.0 (Dynamically Computed)

All three claim grades and justification strings are computed dynamically from frozen inputs via `classify_scale_v1()` in `reproduce_all.py` and verified by **5 counterfactual scenarios (+ 1 baseline)** plus dynamic-rationale and negative E4-gate tests in `verify_bundle.py`:

| Claim | Scale v1.0 Grade | Sustainable Basis & Remaining Conditions |
| :--- | :---: | :--- |
| **Columba-Euclid-1 compact overdensity** | **`A · E1 · [OBJ]`** | Candidate compact overdensity of predominantly unresolved Euclid VIS sources (`TS = 67.28`, `r_h = 7.97"`, `0/200` multi-start overlapping controls, `KS p = 1.34e-15` vs extended field galaxies, `4/4` brightest independently matched in DES DR2). Held at `E1` while distance remains open, central blends (`ID 4/6 + P01`) & unmodeled compact extragalactic rivals remain unexcluded, and live SIMBAD is `PENDING_SERVICE_OUTAGE`. |
| **Extreme outer-halo UFD hypothesis** | **`S · E1 · [OBJ]`** | Conditional potential-impact rating only: if confirmed as a dark-matter-dominated UFD at `D ~ 282 kpc` (`r_h ~ 10.9 pc`, aperture-normalized `M_V ~ -1.17`), it would probe the cluster/galaxy boundary beyond Eridanus VI (`211 kpc`). Remains `E1` pending deep MSTO imaging, spectroscopy, kinematics/chemistry, external validation, and rival exclusion (Box 16 `EXTERNAL_PENDING`). |
| **Euclid DR1 tile sweep methodology** | **`A · E1 · [INFRA]`** | Reproducible sweep over `10,375` cached tiles (`9,547` WIDE + `828` DEEP; `355` centers in geographic veto strips) plus `615` extra ESA DEEP tiles audited (`490` searched with `>= 200` rows, `125` skipped `< 200` rows, `194` centers in veto strips, `1,193,763` filtered rows, `0` additional peaks from external `step17b`) reconciles `69` canonical catalog keys (`69` unified display names, `87` raw names, `136` matched peaks), **including** reference systems `Fornax 7` (`Z = 8.30`), `Eridanus V` (`Z = 12.68`), and `Eridanus VI` (`Z = 7.21`). Held at `E1` pending frozen held-out sky split, VMPZ effective area mask, and end-to-end sky-mock calibration. |

---

## Quick Offline Reproduction & Verification

Run from inside `bundle_p2_v3/` using bare Python 3.12 (`numpy`, `scipy`, `matplotlib` only -- zero `astropy`, zero `pandas`, zero network calls, zero warning suppression):

```powershell
$env:PYTHONWARNINGS="error::RuntimeWarning"
$env:OMP_NUM_THREADS="1"
$env:OPENBLAS_NUM_THREADS="1"
$env:MKL_NUM_THREADS="1"
$env:NUMEXPR_NUM_THREADS="1"
$env:VECLIB_MAXIMUM_THREADS="1"
$env:MPLBACKEND="Agg"
python -B reproduce_all.py
python -B verify_bundle.py --verify-sums
```

Expected cold runtime: ~40 seconds, exit code `0`, `0 B` stderr, `0` `__pycache__` files, byte-exact deterministic outputs across repeated replays, and exit code `2` on any tampered, missing, or extra file under `--verify-sums`.
