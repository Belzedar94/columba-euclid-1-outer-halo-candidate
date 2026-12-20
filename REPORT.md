# Columba-Euclid-1 (`Euclid J054202.9-412637`): A Candidate Compact Overdensity of Predominantly Unresolved Sources in Euclid DR1 (`TS = 67.28`, `r_h = 7.97"`, `4/4` Brightest Matched in DES DR2; No Unequivocal Prior Identification in Audited Archives, SIMBAD Pending) -- Candidate Extreme Outer-Halo Ultra-Faint Stellar System (Distance Open Pending Deep MSTO & Spectroscopy)

**Wave 8 Front 40 -- R3 Hermetic Verification Closure (`bundle_p2_v3/`)**
**Date:** 2026-12-20
**Coordinate Center (Circular Plummer MLE):** `RA = 85.512078 deg`, `Dec = -41.443763 deg` (`05h 42m 02.90s, -41d 26m 37.5s` ICRS; Galactic `l = 247.1809 deg`, `b = -30.0481 deg`; median `E(B-V) = 0.045162 mag`; Euclid DR1 Tile `102028223`)
**Dynamic Discovery Classification Scale v1.0 Verdict:**
- **Columba-Euclid-1 compact overdensity:** `A · E1 · [OBJ]`
- **Extreme outer-halo UFD hypothesis (conditional potential impact at `D ~ 282 kpc`, `r_h ~ 10.9 pc`, aperture-normalized `M_V ~ -1.17`):** `S · E1 · [OBJ]`
- **Euclid DR1 tile sweep methodology (`10,375` cached + `615` extra DEEP tiles audited):** `A · E1 · [INFRA]`

---

## 1. Executive Summary & Explicit R1 -> R2 -> R3 Scientific Reframes

`Columba-Euclid-1` (`Euclid J054202.9-412637`) is a candidate compact overdensity of predominantly unresolved Euclid VIS sources (`TS = 67.28`, `r_h = 7.97"`, `N_eff = 17.70 / 62`) with independent DES DR2 bright-component detections for all `4` brightest sources of the `18`-source photometric sample (`0.037"-0.217"`). No unequivocal prior identification of this grouping was found in the audited archives (including `macrogrants/skydex` updated through 2026-12-20 07:02 UTC, arXiv, Zenodo, Pace LVDB, VizieR, Gaia DR4, and NED), while live SIMBAD queries remain `PENDING_SERVICE_OUTAGE`. All earlier sealed archives (`bundle_p2/` and `bundle_p2_v2/`) remain untouched; this R3 closure (`bundle_p2_v3/`) resolves every quantitative, figure, traceability, and editorial condition identified in `results/wave6_codex_dark_fronts/ASTRA_AUDIT_COLUMBA_EUCLID_1_R1.md` and `ASTRA_AUDIT_COLUMBA_EUCLID_1_R2.md`.

### Explicit Withdrawals & Scope Discipline
1. **Withdrawn: `"confirmed discovery"`, `"confirmed Milky Way satellite"`, `"unpublished"`, and `"rigorously established"`.** Supported under the audited model assumptions, `Columba-Euclid-1` is a **candidate compact overdensity with no unequivocal prior identification in the audited archives (SIMBAD pending)**; absolute precedence, physical association, distance, and astrophysical nature remain open pending deep main-sequence turnoff (MSTO) imaging and spectroscopy.
2. **Withdrawn: `"3-sigma independent diffuse unresolved glow"`.** Replacing R1's overlapping control grid with a disjoint `step = 21"` grid (`54-60` non-overlapping control apertures on `columba_euclid_VIS_120as.fits`, single `2.5 sigma` threshold) yields `z = +1.303` (`6/59` controls beat core at `dil = 8`), and a fixed `0.8"` circular mask (`2,920` MER + `P01`) yields `z = -0.162` (`26/60`). No independent diffuse VIS detection is claimed, nor is a faint host excluded.
3. **Withdrawn: `"100% of all Euclid DR1"`, `"136 distinct systems"`, and `"blind held-out recovery"`.** The archived cache contains `10,375` tile catalogs (`9,547` WIDE + `828` DEEP; `355` centers in geographic veto strips; `393` tiles with `< 200` rows incl. `210` empty) and `615` extra ESA `dr1.mosaic_product` DEEP tiles (`490` searched with `>= 200` rows, `125` skipped `< 200` rows, `194` centers in veto strips, `1,193,763` filtered rows, `0` additional peaks in the external `step17b` run), totaling `10,990` unique tile indices (distinct from VMPZ effective area). Because `step17b` selection cuts were tuned while inspecting `Columba-Euclid-1` and reference systems, the sweep is NOT a frozen blind held-out sky validation. The `136` catalog-matched peaks reconcile to **`87` distinct raw strings** and **`69` canonical keys / `69` unified display names**, which **include** the three reference systems (`Fornax 7`, `Eridanus V`, `Eridanus VI`).
4. **Withdrawn: `"sole blind survivor"` and `"8 sigma global significance"`.** All **`4` isolated post-cut survivors** are tabulated with homogeneous MW-channel Plummer MLE (`102038001`, `102028223`, `102028200`, `102009182`). `sqrt(TS) = 8.20` is strictly a **local** contrast; `0/200` multi-start overlapping controls (`1,273` `cos dec` / `1,275` spherical overlapping pairs) give a binomial `1.49%` reference under independence (not guaranteed coverage with overlapping disks); and the **real non-uniform survey** `p_global` remains **`UNCALIBRATED_PENDING_END_TO_END_SKY_MOCKS`**.
5. **Corrected: Luminosity/mass aperture normalization, `Fornax 7` identity, `Eridanus VI` size, VPOS plane angle, and MSTO predictions.** All contradictions identified in R2 are resolved directly in code, tables, and figures below.

---

## 2. Survey Census, Extra 615 DEEP Tile Audit & Four Isolated Survivors

| Census Quantity | R3 Verified Value | Provenance & Caveats |
| :--- | :---: | :--- |
| Archived cached Euclid DR1 tile catalogs | `10,375` | `9,547` WIDE + `828` DEEP; `355` centers in geo veto strips; `393` with `< 200` rows (`210` empty) |
| Extra ESA `dr1.mosaic_product` DEEP tiles audited | `615` | `490` searched (`>= 200` rows), `125` skipped (`< 200` rows, `103` empty), `194` centers in veto strips, `1,193,763` filtered rows, `0` peaks from external `step17b` audit |
| Total unique tile indices audited | `10,990` | Tile indices != VMPZ effective unmasked area (`deg^2`) |
| Unique PLP scan peaks (`Z_LiMa >= 6.0/6.3`) | `232` | `81` `MW_DEEP` + `151` `LV_DEEP` (all WIDE tiles) |
| Catalog-matched peaks (`< 180"`) | `136` | Full mapping in `outputs/peak_to_system_mapping.csv` |
| Distinct raw strings / canonical keys / unified names | `87 / 69 / 69` | `69` canonical keys **include** `Fornax 7`, `Eridanus V`, and `Eridanus VI` |
| Exact reference peak recoveries (key + position `< 30"`) | `Fornax 7: Z = 8.30` (`2.9"`) | `Eridanus V: Z = 12.68` (`3.5"`); `Eridanus VI: Z = 7.21` (`0.6"`); `Columba: Z = 7.82` |
| Shifted-catalog accidental-match estimate | `2.25` (range `0-4`) | `8` correlated shifts (`+-0.25 deg` axial, `+-0.18 deg` diagonal); orientative ratio `2.25/136 = 1.65%` |
| `det_quality_flag` bit 512 sensitivity on Columba | `61/62` have `dqf = 0` | `1` source has `dqf = 256`; `dqf = 0` gives `TS = 67.78`; vetoing bit 512 keeps `TS = 67.28` |

### Homogeneous MW-Channel Plummer MLE Across All 4 Isolated Survivors
Note: Associations with nearby galaxies below are **catalog hypotheses** (not proven physical identifications from the MLE), and applying the MW channel to `LV_DEEP` peaks is exploratory.

| Euclid Tile | Entry Channel | Peak RA, Dec (deg) | Scan `Z` | `N_MW` (`120"`) | MW Plummer `TS` | MW `r_h` (") | Nearby-Galaxy Hypothesis / Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `102038001` | `LV_DEEP` | `78.013281, -33.003627` | `7.98` | `114` | `71.73` | `41.69"` | Nearby-galaxy hypothesis: `PGC 16904 = UGCA 106` (`SBm`, `2.02'` in VII/237; unconfirmed) |
| **`102028223`** | **`MW_DEEP`** | **`85.511817, -41.443638`** | **`7.82`** | **`62`** | **`67.28`** | **`7.97"`** | **`Columba-Euclid-1` (most compact among the 4 post-cut survivors)** |
| `102028200` | `MW_DEEP` | `69.971164, -41.258191` | `6.89` | `94` | `50.26` | `21.39"` | Nearby-galaxy hypothesis: `PGC 15757 = MCG -07-10-015` (`S0`, `1.66'`, NED `z = 0.033360`; distinct neighbor `WISEA J043955.90-411449.9` at `0.847'` has `z = 0.034507`) |
| `102009182` | `LV_DEEP` | `66.786448, -62.749799` | `6.31` | `154` | `115.57` | `50.00"` | Nearby-galaxy hypothesis: `PGC 3095684` (`1.94'` in VII/237, no NED row; MLE hits `r_h = 50"` and `dx = -22"` bounds; unconfirmed) |

---

## 3. Structural MLE, Multi-Start Same-Tile Controls & Look-Elsewhere Honesty

- **Circular Plummer MLE (`R <= 120"`, `N = 62`):** `TS = 67.2765` (`sqrt(TS) = 8.202` local), `r_h = 7.970"`, `N_eff = 17.70`. Strict `mumax_minus_mag < -2.75` (`N = 47`): `TS = 58.05`, `r_h = 8.23"`. Pure `dqf == 0` (`N = 61`): `TS = 67.78`, `r_h = 7.93"`. Exponential profile: `TS = 66.07`, `r_h = 8.14"`.
- **Exact-Normalization Elliptical Plummer MLE:** Polar numerical quadrature over the displaced `R = 120"` circular disk gives `TS = 70.978`, `a = 10.776"`, `q = 0.4875` (`e = 0.5125`), `r_h,geom = 7.524"`, and astronomical **`PA = 79.58 deg (N -> E)`**. `Delta TS = +3.70` does NOT prove tidal elongation.
- **200 Multi-Start Same-Tile Controls:** Optimized with the same multi-start grid used on `Columba-Euclid-1`, yielding **`0/200`** reaching `TS >= 67.28` (`median = 6.70`, `p95 = 11.01`, `p99 = 14.25`, **`max = 18.84`**). The `200` `R = 120"` disks have **`1,273`** overlapping pairs under `cos dec_fit` and **`1,275`** under exact spherical distance (including `10` pairs `< 20"`), so `1.49%` is an illustrative binomial reference under independence rather than guaranteed frequentist coverage.
- **100 Local Catalog-Level Plummer Injections (`r_h = 8"`, 3 central starts at known injection center):** `N = 12` (`34` trials, `median TS = 43.51`, `32/34 >= 25`, `14/34 >= 45`), `N = 16` (`34` trials, `59.81`, `34/34`, `28/34`), `N = 20` (`32` trials, `75.58`, `32/32`, `32/32`) -- characterizing catalog-level MLE recovery only, NOT image-level detection.
- **Ideal vs Real Look-Elsewhere:** Under an ideal uniform Poisson field (`100,000` importance-sampled trials at fixed `(center, scale)`, `N = 62`), `p_local = (8.843 +/- 0.101)e-17`, multiplying by `1.273e8` equivalent `r_h = 8"` disks (`1,975 deg^2`) to `1.126e-8` (or `5.659e-7` for `6.399e9` `2"` grid nodes). Because real clustering, gradients, and selection violate uniformity, `real_survey_p_global_status` remains **`UNCALIBRATED_PENDING_END_TO_END_SKY_MOCKS`**.

---

## 4. Gaia-Matched Point References, All 34 Core MER Sources, Central Blends & `P01`

The `21x21` cubic-spline-centered empirical VIS PSF (`25x25` for DECam `griz`) is constructed strictly from **`8` isolated Gaia-matched point references** (`35.6"-97.5"` from center, EXCLUDING target `ID 10`; `data/columba_gaia8_psf_calibrators.csv`):
- **Catalog Nuances & Leave-Out-`G1` Invariance:** `G7` updates ID from Gaia DR3 `4804660204706799616` to Gaia DR4 `4804660209004472192` (`0.0326"` positional match). `G1` (`4804659483152293120`) appears in `gaiadr3.qso_candidates` (`redshift_qsoc = 2.042`, DSC QSO prob `0.739`, Euclid PHZ star prob `0.00413`; not spectroscopically confirmed). Leaving `G1` out leaves the calibration essentially invariant: median VIS FWHM shifts from **`0.2034"` to `0.2073"`**, maximum `0.7"` aperture-correction shift across all 4 bands is **`0.0017 mag`**, ring-excess KS remains `D = 0.970`, and 4-band flux-space `DM = 24.05` is unchanged.
- **408 Magnitude-Matched Attenuated PSF Injections (`24` blank-sky placements x `17` core stars using the same template):** `median FWHM = 0.2128"` (`p16-p84 = 0.2056-0.2251"`), `median ell = 0.084`, `median A_ring = -0.0059`, `median eta = 0.165`. These test estimator behavior under background sky noise only (not spatial PSF variation, crowding, or source Poisson noise).
- **Descriptive PSF Contrasts:** `Core17` (`R <= 10"`) gives `median FWHM = 0.1986"`, `A_ring = -0.0296`, `eta = 0.204`, vs `67` extended field galaxies (`18"-44"`, `dmu > -2.0`, `FWHM = 0.4241"`, `A_ring = +0.5903`, **KS `D = 0.970`, `p = 1.34e-15`**); unfiltered bright core (`25` sources, `F > 0.04, S >= 4`) vs `134` field sources gives **KS `D = 0.550`, `p = 1.81e-6`**. Both are descriptive post-selection contrasts (neither yields stellar membership probabilities nor excludes compact unresolved extragalactic knots).
- **Central Blend Audit (`34` Core MER Sources + Uncatalogued Peak `P01`):**
  - Uncatalogued bright central VIS peak **`P01`** (`+0.171", -2.515"`, `0.517"` from `ID 6`, `1.203"` from `ID 4`, `S_smoothed = 39.81`, `FWHM = 0.2127"`, `ell = 0.022`, `A_ring = +0.005`, `I/Y/J/H = 25.09 / 25.16 / 25.61 / 25.17`) leads `18` uncatalogued VIS peaks (`>= 5 MAD`, `>= 0.30"` from MER within `12"`).
  - Flagged confused core sources (triggered on `FWHM` or `dc_px >= 1.0`): **`ID 6`** (`FWHM = 0.2348"`, `ell = 0.428`, `eta = 0.437`, **`dc = 1.77 px`**, `0/24` exceed `FWHM/ell/eta`) and **`ID 13`** (`FWHM = 0.2119"`, `eta = 0.334`, **`dc = 1.25 px`** -- `> 1 px`, NOT sub-pixel; note `0/24` in `eta` also occurs for `ID 10` and `ID 22`).
  - Simultaneous forced PSF fitting (`34` MER within `12"` + `P01`, noting `41` MER entries lie within `14"`) shows strong `ID 6 / P01` amplitude anti-correlations in ground-based DECam (`r = -0.78 / -0.71 / -0.69 / -0.60` in `g/r/i/z`) vs `-0.018` in Euclid VIS.
  - Five bright red resolved background galaxy candidates (`dr1.phz_photo_z_wide`): `ID 3` (`0.404"`, `z_phot = 1.71 [1.43-2.01]`), `ID 11` (`0.339"`, `0.93 [0.83-1.04]`), `ID 23` (`0.374"`, `0.64 [0.57-0.72]`), `ID 27` (`0.689"`, `0.65 [0.64-0.65]`), and `ID 34` (`0.330"`, `0.93 [0.84-0.96]`, matching `WISEA J054203.84-412642.3` at `11.67"`).
  - **`phz_classification` Code Note:** `TAP_SCHEMA.columns` describes `1 = galaxy, 2 = star`, whereas the Euclid DR1 DPDD documentation and empirical bright Gaia stars (`36/40` receive `1`, median star prob `0.988`) favor `1 = star, 2 = galaxy`. Faint stars in `Fornax 7` (`30/31`), `Eridanus V` (`37/37`), and `Eridanus VI` (`15/15`) likewise receive `2` (low SNR is a plausible contributing factor, not a proven exclusive cause); `phz_class` is therefore NOT used as a veto.

---

## 5. Empirical Blank-Aperture Noise, Exported Fluxes & Forced DECam `griz`

- **Aperture Corrections (`0.3" -> 0.7"` and `1.3"`):** `VIS = -0.1294 +/- 0.0107`, `Y = -0.5040 +/- 0.0400`, `J = -0.5834 +/- 0.0284`, `H = -0.6788 +/- 0.0165` mag (`0.7"`), and `-0.1699, -0.5763, -0.6717, -0.7868` mag (`1.3"`).
- **1,000-Aperture Empirical Correlated Noise:** `VIS = 1.48x`, `NIR_Y = 3.77x`, `NIR_J = 3.79x`, `NIR_H = 3.94x`. Among the `18` photometric sources, `>= 2 sigma` detections are `18/18 VIS`, `13/18 Y`, `13/18 J`, `12/18 H`, with **`9/18`** across all 4 bands. Zero pixels are masked in `ID 16` (`NIR_Y`: `1 px`) and `ID 27` (`NIR_J`: `29 px`).
- **Full Flux Export (`outputs/columba_core34_morphology_and_photometry.csv`):** All `34` core MER sources include extinction-corrected `fI0..fH0` (`0.7"`) and forced Legacy `fg0..fz0` fluxes & formal errors in `uJy`, **preserving negative fluxes** (`1, 1, 2, 2` negative values in `g, r, i, z` among the `18` sources).
- **4 DES DR2 Matches vs Forced Legacy `griz` (`(g-r)_0` with formal uncertainties):** `ID 10` (`0.461 +/- 0.137` DES vs `0.445 +/- 0.078` forced Legacy), `ID 4` (`0.569 +/- 0.195` vs `0.628 +/- 0.224`), `ID 22` (`0.538 +/- 0.453` vs `0.704 +/- 0.377`), and **`ID 24`** (`1.857 +/- 0.778` noisy DES vs **`0.776 +/- 0.262`** forced Legacy; consistent with an old red giant branch locus without proving stellar classification).

---

## 6. Withdrawn Diffuse VIS Claim (Disjoint Grid, `2.5 sigma` Mask & Mean-SB Recovery)

On `columba_euclid_VIS_120as.fits` with a disjoint `step = 21"` control grid (`42"-96.6"`, common sky annulus `22"-40"`):
- Single **`2.5 sigma`** threshold + dilation: `dil = 4` -> `19,703` core px, `12/60` controls beat core (`z = +0.479`); `dil = 8` -> `8,297` px, `6/59` (`z = +1.303`, raw `mu_VIS ~ 28.70`); `dil = 12` -> `2,747` px, `6/54` (`z = +1.229`).
- Fixed `0.8"` circular mask around all **`2,920`** tile MER entries (excluding `spurious_flag = 1` `ID 33`) + `P01`: `25,921` core px, **`26/60`** (`z = -0.162`).
- Smooth-profile transmission through the `dil = 8` mask (normalized by **mean surface brightness within `R <= 10"`**, `<mu>_10 = 27` and `28`, corresponding to central `mu_0 = 25.97 / 26.97` for Plummer and `25.62 / 26.62` for Exponential): `49.38% / 63.47%` (Plummer) and `51.86% / 65.84%` (Exponential). These four transmission trials neither detect diffuse light nor exclude a faint underlying host galaxy.

---

## 7. Distance-Open Photometric Inference, Luminosity/Mass Normalization & Follow-Up

### 7.1 Two-Band Sensitivity & Full 4-Metallicity Flux-Space Matrix (PARSEC v1.2S `12.5 Gyr`, Phases `1-3`)
In the 2-band sensitivity matrix at `[M/H] = -1.80`, the R1 baseline gives `DM = 22.25 [22.05, 22.40]` (`281.8 kpc [257.0, 302.0 kpc]`); Gaia8 `0.7"` corrections alone keep `22.25`; empirical color errors shift to `24.00` (`631.0 kpc`); empirical `H >= 2 sigma` detection routing (which does **NOT drop sources**, instead routing `H < 2 sigma` or color outside `[-0.9, 1.5]` to the logistic non-detection branch while retaining `I`) shifts to `17.65` (`33.9 kpc`); and applying all three shifts to `24.00` (`631.0 kpc`).

| `[M/H]` | `IYJH` (`0.7"`) `DM` (`Delta 22.25` / `Delta 1-4 Mpc`) | `IYJH + DES4` `DM` (`Delta 22.25` / `Delta 1-4 Mpc`) | `IYJH + Forced Legacy griz` `DM` (`Delta 22.25` / `Delta 1-4 Mpc`) |
| :---: | :---: | :---: | :---: |
| `-2.19` | `24.30` (`724 kpc`; `4.42` / `1.57`) | `24.30` (`2.30` / `2.68`) | `24.30` (`5.88` / `1.72`) |
| **`-1.80`** | **`24.05` (`646 kpc`; `4.09` / `1.72`)** | **`24.05` (`2.03` / `3.77`)** | **`24.05` (`4.98` / `1.96`)** |
| `-1.40` | `23.75` (`562 kpc`; `3.24` / `5.12`) | `23.70` (`1.22` / `7.69`) | `23.70` (`3.39` / `5.99`) |
| `-1.00` | `23.40` (`479 kpc`; `1.27` / `9.05`) | `21.60` (`0.05` / `13.90`) | `23.35` (`0.54` / `12.85`) |

At `1.3"` aperture corrections (`[M/H] = -1.80`), `IYJH` gives `DM = 24.00` (`631 kpc`, `Delta 22.25 = 6.41`, **`Delta 1-4 Mpc = 0.30`**). Evaluating **leave-one-out member influence** on `IYJH` (`[M/H] = -1.80`, `0.7"`): **`17/18`** omissions remain at `DM = 24.05`, whereas omitting brightest DES star **`ID 10`** shifts the maximum to **`DM = 25.10 (1.047 Mpc)`**; dropping `ID 4+6` keeps `24.05` (`Delta 22.25 = 2.13`), dropping `ID 4+6+13` keeps `24.05` (`1.61`), and `12 FM` only keeps `24.05` (`3.29`).

### 7.2 Positive-Control Transfer Checks (Both `12"` and Matched `10.5"` Selections)
Using the `12"` + `peak_S >= 4` + scaled-noise selection on `Fornax 7` (`31` stars, pub `20.86 +/- 0.37`), `Eridanus V` (`37`, pub `21.10 +/- 0.30`), and `Eridanus VI` (`15`, pub `21.63 +/- 0.19 +/- 0.10`) recovers **`20.60 (-0.26)`, `20.70 (-0.40)`, and `21.75 (+0.12)`** (`mean = -0.18 mag`, `RMS = 0.284 mag`, `sample std = 0.269 mag`). Under a matched `10.5"` sensitivity without the `peak_S >= 4` cut using Columba's blank-sky `sigma` (`30 / 29 / 12` stars), they recover **`20.60 / 20.60 / 21.60`**. Because three controls with their own distance uncertainties examined during development cannot establish a transferable error floor, the R2 phrase "irreducible 0.3-0.5 mag floor" is withdrawn.

### 7.3 Luminosity `M_V`, Phases `1-3` Initial Mass & Distance-Conditional VPOS Plane Geometry
The primary values below are **aperture-normalized (`R <= 10.5"`, `f_ap = 1`, `sum Mini` over PARSEC phases `1-3`, `0.09-0.793 M_sun`, NOT extrapolated by `1/f_ap`, and NOT present-day or dynamical mass)**. Alongside them we quote the **illustrative `f_ap = 0.6345` Plummer-scaled bracket** purely to show the magnitude of radial aperture truncation (NOT a joint total mass/luminosity estimate pending simultaneous membership + field modeling). Note: the VPOS angle is the angle **from the Pawlowski+2021 VPOS plane** (`arcsin(|r.n|/R_GC)`; the complementary angle to the plane normal at `DM = 22.25` is `76.59 deg`).

| Regime | `D_helio` / `R_GC` (kpc) | `r_h` (pc) | Aperture-Norm `M_V` (`R<=10.5"`) | Aperture-Norm `sum Mini` (`M_sun`) | Illustrative `f_ap=0.6345` `M_V` / `sum Mini` | VPOS Plane Angle / Perp (kpc) / Belt |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `DM = 18.75` | `56.2 / 59.4` | `2.17` | `+2.33 [+1.63, +2.94]` | `33.3` | `+1.75` / `52.6` | `19.20 deg` / `19.6` / `32.9%` |
| `DM = 22.25` | `281.8 / 284.7` | `10.89` | `-1.17 [-1.85, -0.72]` | `564.1` | `-1.74` / `896.6` | `13.41 deg` / `66.0` / `23.2%` |
| `DM = 24.05` | `645.7 / 648.4` | `24.95` | `-3.53 [-3.88, -3.16]` | `4,035.4` | `-4.04` / `6,355.8` | `12.56 deg` / `141.0` / `21.7%` |

*(Published reference values in `fig2d`: `Fornax 7` `M_V = +0.51`, `r_h = 5 pc`, `Eridanus V` `-1.45`, `12 pc` from Gatto et al. 2026 `arXiv:2611.16025`; **`Eridanus VI`** `M_V = -1.8 (+0.5, -0.7)`, **`r_h = 37 (+8, -7) pc`** from Pai et al. 2026 `arXiv:2612.10813`.)*

### 7.4 Tested Distance Models vs Unmodeled Rivals & Decisive Observational Follow-Up
- **Tested models (`12.5 Gyr` metal-poor SSP):** Cannot cleanly separate outer-halo (`~282 kpc`), far outer-halo (`~646 kpc`), `1-4 Mpc` old-population distances (`Delta ln L = 0.30-1.96`), or nearby star-cluster (`~34-56 kpc`) regimes across error/band recipes.
- **Unmodeled physical rivals (NOT fitted in our likelihood; remain unexcluded):** A faint Local Volume irregular / H II-knot host galaxy, a compact background galaxy group (noting `19 vs 11.5` extended sources inside `14"`), or strong-lensing knots remain unexcluded until tested by dedicated imaging/spectroscopy.
- **Exact MSTO Follow-Up Predictions (fiducial phase-1 endpoint `M_I = 3.540`; `+0.34 mag` at bluest turnoff):**
  - `56 kpc` (`DM = 18.75`): **`I_0 = 22.29`** (`22.63` bluest turnoff)
  - `282 kpc` (`DM = 22.25`): **`I_0 = 25.79`** (`26.13`)
  - `646 kpc` (`DM = 24.05`): **`I_0 = 27.59`** (`27.93`)
  - `1-4 Mpc` (`DM = 25.00-28.01`): **`I_0 = 28.54-31.55`** (`28.88-31.89`)
  Deep high-resolution imaging (with sufficient angular resolution to resolve the `0.52"` `ID 6 / P01` pair and measured completeness in the observed filters) plus multi-object spectroscopy of `ID 10, 4, 22, 24`, `P01`, and red neighbors `ID 3, 11` (measuring stellar absorption vs nebular emission vs background `z`, intrinsic velocity dispersion with binary control, and chemical abundances) are required to close Box 16 and establish the nature of `Columba-Euclid-1`.
