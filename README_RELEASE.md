# Columba-Euclid-1 (`Euclid J054202.9-412637`): Candidate Compact Overdensity of Unresolved Sources in Euclid DR1 (`TS = 67.28`, `4/4` Brightest Matched in DES DR2)

**Author:** David Jimenez Alba (`@noemascope`, ORCID: `0009-0007-2264-3540`)  
**Target SkyDex Hunts:** `/hunt: nearby-ultrafaint-resolved-galaxies` & `/hunt: milky-way-satellites`  
**Coordinates (Circular Plummer MLE):** `RA = 85.512078 deg`, `Dec = -41.443763 deg` (`05h 42m 02.90s, -41d 26m 37.55s` ICRS; `l = 247.1809 deg`, `b = -30.0481 deg`; Euclid DR1 WIDE Tile `102028223`)  
**Calibrated Classification (`DISCOVERY_CLASSIFICATION_SCALE.md` v1.0, confirmed across `GPT-6.3 Astra (max)` Rounds R1, R2 & R3):**
- **Columba-Euclid-1 Compact Overdensity Candidate:** `A · E1 · [OBJ]`
- **Conditional Extreme Outer-Halo UFD Hypothesis (`D ~ 282 kpc`, `r_h ~ 10.9 pc`, aperture-normalized `M_V ~ -1.17`):** `S · E1 · [OBJ]` *(distance remains open pending deep MSTO imaging & spectroscopy)*
- **Euclid DR1 Multi-Tile Resolved-Star Sweep Methodology (`10,375` cached + `615` extra DEEP tiles audited):** `A · E1 · [INFRA]`

**Complete Offline Archive (Zenodo Permanent DOI):** [10.5281/zenodo.25443515](https://doi.org/10.5281/zenodo.25443515)

## Independent Verification & Transparent Round-3 Errata Disclosures
Independent `GPT-6.3 Astra (max)` audits (R1, R2, and R3, all three included verbatim in this release) verified `43/43` authentic ESA Euclid DR1 & Legacy DR10 FITS files byte-exact, `77/77` files byte-exact in cold offline replay (`rc=0`, `0` warnings, `0 B` stderr), `270/270` flux/error pairs to `< 0.00005 uJy`, `12/12` multi-band distance-modulus maxima, `Fornax 7 Z = 8.30` (`2.9"`), `69/69` unified canonical system keys, `4/4` figures inspected at 300 DPI, zero unequivocal prior identifications across `100%` of `macrogrants/skydex` through `2026-12-20 08:00:25 UTC`, arXiv, Zenodo, Pace LVDB, VizieR, Gaia DR4, and NED (`WISEA J054203.84-412642.3` at `11.67"` matches red background galaxy ID 34), and confirmed all three E1 grades above.

Four transparent R3 errata disclosures are documented here (without altering any frozen manifest hash in `bundle_p2_v3`):
1. **Cached Tile `< 200`-Row Denominator in `outputs/summary_results.json` (`L17`):** In `bundle_p2_v3/outputs/summary_results.json`, `survey_census_provenance.cached_tiles_lt_200_rows` prints `10375` because the portable coordinate table `data/all_euclid_dr1_10375_tiles_summary.csv` omits `n_stars` and `reproduce_all.py` defaulted missing values to `0`. `REPORT.md` (`L20`, `L30`) and Astra R3's independent direct recount of all `10,375` source NPZs confirm the exact counts: **`9,982` eligible (`>= 200` rows)** and **`393` skipped (`< 200` rows, incl. `210` empty)** across `93,436,933` cached rows (`WIDE`: `9,547` total / `9,189` eligible / `358 < 200` / `208` empty; `DEEP`: `828` total / `793` eligible / `35 < 200` / `2` empty). Combined with the `615` extra ESA DEEP tiles (`490` eligible / `125` skipped incl. `103` empty / `1,193,763` rows / `0` extra peaks), the full audited census covers **`10,472` eligible tiles across `10,990` unique ESA DR1 indices**.
2. **SIMBAD Status:** Live SIMBAD TAP/web queries at both CDS (`HTTP 404`) and Harvard CfA (`45 s` timeout) remained unreachable through `2026-12-20 07:43 UTC`; SIMBAD is explicitly logged as `PENDING_SERVICE_OUTAGE` (`hits = null`, never counted as zero).
3. **Distance & Astrophysical Nature Open (`E1`):** Empirical 1,000-aperture blank-sky noise (`3.77-3.94x` correlated NISP factor) opens the distance across regimes: 2-band `(I, I-H)` fiducial `DM = 22.25 [22.05-22.40]` (`257-302 kpc`), 4-band flux-space `I/Y/J/H` `DM = 24.05` (`646 kpc`; `DM = 25.10 / 1.047 Mpc` omitting brightest DES star `ID 10`), and nearby `DM = 17.65` (`34 kpc`) under empirical H censoring. Deep high-resolution MSTO imaging (`I_0 ~ 25.8-28.5`, resolving `0.52"` blend `ID 6 / P01`) and spectroscopy of bright stars (`ID 10, 4, 22, 24`) and red neighbors (`ID 3, 11`) are required to establish distance and separate a dark-matter-dominated UFD, remote globular cluster, or compact extragalactic knot rival.
4. **Minor R3 Cosmetic & Validator Notes:** In `fig2(b)`, the lower-right legend slightly touches `ID 18` at `(1.377, 26.161)`; in `fig4(a)`, sky-mirrored RA ticks show `-alpha` rather than `0-360 deg`; `verify_bundle.py L41` lists `D` instead of `Omega` (unused by the emitted labels); and `reproduce_all.py L2038-2043` assigns survivor host notes by tile index rather than coordinates.

## Quick Offline Reproduction
```bash
python -B -W error::RuntimeWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
```
See `REPORT.md`, `ASTRA_AUDIT_COLUMBA_EUCLID_1_R1.md`, `ASTRA_AUDIT_COLUMBA_EUCLID_1_R2.md`, and `ASTRA_AUDIT_COLUMBA_EUCLID_1_R3.md` for complete scientific details.
