#!/usr/bin/env python3
"""
Hermetic, 100% offline verification gate for Wave 8 Front 40 R3 bundle (bundle_p2_v3/).
Bare Python 3.12 (stdlib + numpy + matplotlib.image only; zero astropy/pandas/network/filterwarnings).

Checks:
  1. Strict --verify-sums SHA-256 tamper verification FIRST (exits rc=2 on any tamper, missing, or extra file).
  2. AST-level code hygiene across all .py scripts (0 forbidden imports/filterwarnings).
  3. Zero U+2013/U+2014 Unicode dashes across all .py, .md, and .json bundle files.
  4. Zero __pycache__ directories or .pyc bytecode files anywhere in the bundle.
  5. Strict RFC-8259 JSON parsing (no NaN/Infinity) for summary_results.json and gate_v0_exclusion_audit.json.
  6. All 43 frozen FITS files verified as valid SIMPLE FITS headers.
  7. 70+ quantitative assertions closing every Astra R1 & R2 condition (Sections 1-10).
  8. 5 counterfactual scenarios (+ 1 baseline) plus dynamic justification & negative E4-gate tests via classify_scale_v1().
  9. 6-metric PNG QA across all 4 regenerated 300-DPI figures.
"""

import ast
import csv
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.image as mpimg
import numpy as np

BUNDLE_DIR = Path(__file__).resolve().parent
DATA_DIR = BUNDLE_DIR / "data"
OUT_DIR = BUNDLE_DIR / "outputs"
FIG_DIR = BUNDLE_DIR / "figures"

FORBIDDEN_IMPORTS = {
    "astropy", "pandas", "requests", "urllib", "http", "httpx", "aiohttp", "socket",
    "astroquery", "pyvo", "sep", "photutils",
}
VALID_SCALE_TAGS = {"[OBJ]", "[POP]", "[PHYS]", "[INFRA]", "[NULL]"}
VALID_CLASSES = {"X", "S+", "S", "A", "B", "C", "D"}
VALID_EVIDENCE = {"E1", "E2", "E3", "E4"}
MANIFEST_NAMES = {"SHA256SUMS.txt", "manifest.sha256"}


def fail(msg, code=1):
    sys.stderr.write(f"VERIFY_FAIL: {msg}\n")
    sys.exit(code)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            blk = f.read(1 << 20)
            if not blk:
                break
            h.update(blk)
    return h.hexdigest()


def load_json_strict(path):
    def reject_const(val):
        raise ValueError(f"Non-RFC-8259 JSON constant {val!r} in {path.name}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f, parse_constant=reject_const)


def check_ast_and_hygiene():
    for p in BUNDLE_DIR.rglob("*"):
        if p.name == "__pycache__" or p.suffix == ".pyc":
            fail(f"Bytecode artifact found inside bundle: {p}")

    py_files = sorted(BUNDLE_DIR.glob("*.py"))
    if len(py_files) < 2:
        fail(f"Expected >= 2 Python scripts in bundle, found {len(py_files)}")
    for pf in py_files:
        src = pf.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=str(pf))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    if top in FORBIDDEN_IMPORTS:
                        fail(f"Forbidden import '{alias.name}' in {pf.name}")
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    top = node.module.split(".")[0]
                    if top in FORBIDDEN_IMPORTS:
                        fail(f"Forbidden from-import '{node.module}' in {pf.name}")
            elif isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Attribute) and fn.attr in ("filterwarnings", "simplefilter"):
                    fail(f"Warning suppression '{fn.attr}' in {pf.name}")
                elif isinstance(fn, ast.Name) and fn.id in ("filterwarnings", "simplefilter"):
                    fail(f"Warning suppression '{fn.id}' in {pf.name}")

    for ext in ("*.py", "*.md", "*.json"):
        for fp in BUNDLE_DIR.rglob(ext):
            txt = fp.read_text(encoding="utf-8")
            if "\u2013" in txt or "\u2014" in txt:
                fail(f"Disallowed Unicode dash (U+2013/U+2014) in {fp.relative_to(BUNDLE_DIR)}")


def check_fits_headers():
    fits_files = sorted(DATA_DIR.rglob("*.fits"))
    if len(fits_files) != 43:
        fail(f"Expected exactly 43 frozen FITS files, found {len(fits_files)}")
    for fp in fits_files:
        with open(fp, "rb") as f:
            head = f.read(80)
        if not head.startswith(b"SIMPLE  ="):
            fail(f"Invalid FITS header in {fp.relative_to(BUNDLE_DIR)}")


def check_png_qa():
    expected_figs = [
        "fig1_columba_discovery_and_multifacility.png",
        "fig2_fourband_cmd_and_parsec_isochrone.png",
        "fig3_raw_psf_controls_and_injection_recovery.png",
        "fig4_all_euclid_dr1_footprint_and_vpos.png",
    ]
    for fn in expected_figs:
        fp = FIG_DIR / fn
        if not fp.exists():
            fail(f"Missing figure: {fn}")
        raw = fp.read_bytes()
        if len(raw) < 100_000:
            fail(f"Figure {fn} unexpectedly small ({len(raw)} bytes)")
        if raw[:8] != b"\x89PNG\r\n\x1a\n":
            fail(f"Invalid PNG signature in {fn}")
        arr = mpimg.imread(fp)
        if arr.ndim != 3 or arr.shape[2] not in (3, 4):
            fail(f"Unexpected PNG channel layout in {fn}: {arr.shape}")
        h, w = arr.shape[0], arr.shape[1]
        if w < 1800 or h < 1000:
            fail(f"Figure {fn} resolution too low: {w}x{h}")
        rgb = arr[:, :, :3].astype(np.float64)
        std_val = float(np.std(rgb))
        if std_val < 0.05:
            fail(f"Figure {fn} appears nearly blank (std={std_val:.4f})")
        non_white_frac = float(np.mean(np.min(rgb, axis=2) < 0.96))
        if non_white_frac < 0.04 or non_white_frac > 0.995:
            fail(f"Figure {fn} abnormal ink coverage ({non_white_frac:.3f})")


def check_quantitative_results(res, gate):
    # 1. Candidate basics
    cand = res["candidate"]
    if cand["euclid_tile_index"] != 102028223:
        fail("Wrong Euclid tile index")
    if not (85.511 < cand["ra_icrs_deg"] < 85.513 and -41.445 < cand["dec_icrs_deg"] < -41.443):
        fail("Candidate RA/Dec out of expected bounds")

    # 2. Survey census, exact Fornax 7 Z=8.30, 615 extra DEEP audit, 4 survivors
    sc = res["survey_census_provenance"]
    if sc["cached_tiles_total"] != 10375 or sc["cached_wide_tiles"] != 9547 or sc["cached_deep_tiles"] != 828:
        fail("Cached tile census mismatch")
    if sc["cached_tiles_in_geo_veto_strips"] != 355:
        fail("Geographic veto strip count mismatch")
    if sc["extra_deep_tiles_audited"] != 615 or sc["extra_deep_tiles_searched_ge_200_rows"] != 490 or sc["extra_deep_tiles_skipped_lt_200_rows"] != 125:
        fail("Extra 615 DEEP searched/skipped audit mismatch")
    if sc["extra_deep_tiles_in_geo_veto_strips"] != 194:
        fail("Extra 615 DEEP geo-veto count mismatch")
    if sc["extra_deep_total_filtered_rows"] != 1193763 or sc["extra_deep_additional_peaks_from_step17b"] != 0:
        fail("Extra 615 DEEP row/peak audit mismatch")
    if sc["total_unique_tile_indices_audited"] != 10990:
        fail("Total unique tile count mismatch")
    if sc["total_unique_plp_peaks"] != 232 or sc["matched_peaks_within_180as"] != 136 or sc["distinct_raw_matched_names"] != 87:
        fail("Matched peak census mismatch")
    if sc["canonical_alias_merged_systems_incl_3_refs"] != 69:
        fail(f"Canonical merged system count mismatch: {sc['canonical_alias_merged_systems_incl_3_refs']}")
    bm = sc["dynamic_benchmark_z_lima"]
    if not (abs(bm["Fornax_7"]["z_lima"] - 8.30) < 0.02 and bm["Fornax_7"]["tile"] == "102036729"):
        fail(f"Exact Fornax 7 benchmark mismatch (must be Z=8.30, tile 102036729): {bm['Fornax_7']}")
    if not (abs(bm["Eridanus_V"]["z_lima"] - 12.68) < 0.02 and abs(bm["Eridanus_VI"]["z_lima"] - 7.21) < 0.02):
        fail(f"Eridanus V/VI benchmark mismatch: {bm}")
    if not (abs(sc["shifted_catalog_accidental_matches_mean"] - 2.25) < 0.01):
        fail("Shifted-catalog accidental match mean mismatch")
    if len(sc["isolated_four_survivors_homogeneous_mle"]) != 4:
        fail("Expected all 4 isolated survivors tabulated")
    surv_by_tile = {s["tile"]: s for s in sc["isolated_four_survivors_homogeneous_mle"]}
    if not (surv_by_tile["102028223"]["r_h_mw_arcsec"] < 9.0 and surv_by_tile["102038001"]["r_h_mw_arcsec"] > 35.0):
        fail("4-survivor homogeneous MLE r_h ordering failed")

    # 3. Structural MLE & exact-norm elliptical PA N->E & multi-start controls (cosd + spherical pairs)
    sm = res["structural_mle_and_controls"]
    cp = sm["circular_plummer"]
    if not (67.20 < cp["ts"] < 67.35 and 7.90 < cp["r_h_arcsec"] < 8.05 and cp["n_tot_r120"] == 62):
        fail(f"Circular Plummer MLE mismatch: {cp}")
    ep = sm["elliptical_plummer_exact_norm"]
    if not (70.5 < ep["ts"] < 71.5 and 77.0 < ep["pa_deg_n_to_e"] < 82.0 and 0.45 < ep["ellipticity"] < 0.56):
        fail(f"Exact-norm elliptical Plummer MLE mismatch: {ep}")
    mc = sm["multistart_same_tile_controls"]
    if mc["n_controls"] != 200 or mc["n_beat_obs"] != 0 or not (16.0 < mc["max_ts"] < 23.0):
        fail(f"Multi-start controls mismatch: {mc}")
    if mc["n_overlapping_disk_pairs_cosd"] != 1273 or mc["n_overlapping_disk_pairs_spherical"] != 1275:
        fail(f"Overlapping control pair counts mismatch: {mc}")
    inj = sm["local_catalog_synthetic_injections"]
    for k_inj in ("N_inj_12", "N_inj_16", "N_inj_20"):
        if k_inj not in inj or inj[k_inj]["n_trials"] < 30:
            fail(f"Missing injection series {k_inj}")
    if sm["real_survey_p_global_status"] != "UNCALIBRATED_PENDING_END_TO_END_SKY_MOCKS":
        fail("Real survey p_global honesty flag mismatch")

    # 4. Gaia8 point references, leave-out-G1 invariance, 408 injections, P01, confused ID 6 & 13
    gm = res["gaia8_psf_morphology_and_blends"]
    if gm["n_gaia8_point_references"] != 8 or not (0.195 < gm["gaia8_median_fwhm_arcsec"] < 0.212):
        fail(f"Gaia8 point references mismatch: {gm['gaia8_median_fwhm_arcsec']}")
    nog1 = gm["leave_out_G1_qso_candidate_invariance"]
    if not (0.200 < nog1["g7_no_g1_median_fwhm_arcsec"] < 0.215 and nog1["g7_no_g1_max_abs_delta_apcorr_0p7_mag"] < 0.005):
        fail(f"Leave-out-G1 invariance check failed: {nog1}")
    att = gm["attenuated_psf_injections_408"]
    if att["n_injections"] != 408 or "ID_6" not in att["flagged_confused_or_shifted_core_sources"]:
        fail("408 attenuated PSF injections or ID_6 blend flag failed")
    if gm["columba_all34_r12"]["n"] != 34 or gm["columba_all34_r12"]["n_spurious_flagged"] != 1:
        fail("Core34 catalog completeness mismatch")
    p01 = gm["uncatalogued_central_vis_peak_P01"]
    if not (0.0 < p01["de_arcsec"] < 0.35 and -2.75 < p01["dn_arcsec"] < -2.30 and p01["smoothed_S"] > 30.0):
        fail(f"Uncatalogued central VIS peak P01 mismatch: {p01}")
    fc = gm["field_comparison_18_to_44as"]
    if not (fc["ks_core17_vs_field_ext_A_p"] < 1e-12 and fc["ks_core_all_r10_vs_field_all_fwhm_p"] < 1e-5):
        fail(f"PSF vs field KS contrast failed: {fc}")

    # 5. Empirical noise, detection counts, masked zero pixels, 4 DES + forced Legacy formal error
    en = res["empirical_noise_and_photometry"]
    ba = en["blank_aperture_empirical_noise"]
    if not (1.2 < ba["VIS"]["correlated_noise_ratio"] < 2.0):
        fail(f"VIS empirical correlated-noise ratio unexpected: {ba['VIS']}")
    for nb in ("NIR_Y", "NIR_J", "NIR_H"):
        if not (3.2 < ba[nb]["correlated_noise_ratio"] < 4.4):
            fail(f"{nb} empirical correlated-noise ratio unexpected: {ba[nb]}")
    if en["phot18_empirical_detection_counts"]["NIR_H"]["ge_2sig"] != 12 or en["phot18_ge_2sig_all_4_bands"] != 9:
        fail("Empirical NISP detection counts mismatch")
    mz = en["masked_zero_pixel_flags"]
    if mz["ID_16_NIR_Y_zeros_in_ap"] != 1 or mz["ID_27_NIR_J_zeros_in_ap"] != 29:
        fail(f"Masked zero-pixel flags mismatch: {mz}")
    des24 = next(d for d in en["des_dr2_four_bright_matches"] if d["id_seq"] == 24)
    if not (0.65 < des24["forced_legacy_gr0"] < 0.90 and 0.20 < des24["forced_legacy_e_gr0_formal"] < 0.35):
        fail(f"ID 24 forced Legacy (g-r)_0 +/- err mismatch: {des24}")

    # 6. Withdrawn diffuse glow (2.5 sigma threshold, disjoint controls, mean SB r<=10" recovery)
    df = res["diffuse_vis_sb_disjoint_audit"]
    if df["status"] != "WITHDRAWN_NO_3SIGMA_INDEPENDENT_DIFFUSE_DETECTION" or abs(df["mask_threshold_sigma"] - 2.5) > 1e-6:
        fail("Diffuse glow withdrawal or 2.5-sigma threshold mismatch")
    if df["fixed_circular_mask_mer_count"] != 2920:
        fail(f"Fixed circular mask MER count mismatch: {df['fixed_circular_mask_mer_count']}")

    # 7. Distance-open inference (all 4 [M/H] optical grids, LOO ID 10 = 25.10, 10.5" controls, both aperture & f_ap M_V/M_init)
    di = res["distance_open_inference"]
    if di["status"] != "DISTANCE_OPEN_PENDING_DEEP_MSTO_AND_SPECTROSCOPY":
        fail("Distance-open honesty flag mismatch")
    m18 = di["two_band_sensitivity_by_mh"]["MH_-1.80"]
    if not (abs(m18["best_dm"] - 22.25) < 1e-6 and 256.5 < m18["d_1sig_kpc"][0] < 257.5 and 301.5 < m18["d_1sig_kpc"][1] < 302.5):
        fail(f"2-band arithmetic fix mismatch: {m18}")
    f4 = di["four_band_flux_space_fits"]
    for mh_s in ("-2.19", "-1.80", "-1.40", "-1.00"):
        for pfx in ("IYJH", "IYJH_plus_DES4", "IYJH_plus_forced_griz"):
            if f"{pfx}_MH_{mh_s}" not in f4:
                fail(f"Missing 4-band metallicity grid key {pfx}_MH_{mh_s}")
    if not (abs(f4["IYJH_plus_DES4_MH_-1.00"]["best_dm"] - 21.60) < 0.05 and abs(f4["IYJH_plus_forced_griz_MH_-1.00"]["best_dm"] - 23.35) < 0.05):
        fail("4-band optical [M/H]=-1.00 check failed")
    mi = di["member_influence_4band_mh_m1p80"]
    if mi["n_loo_stay_24p05"] != 17 or abs(mi["drop_ID_10_best_dm"] - 25.10) > 0.05:
        fail(f"LOO member influence (drop ID 10 -> 25.10) mismatch: {mi}")
    pct = di["positive_control_4band_transfer_check"]
    if pct["fornax_7"]["n_core_stars_10p5as"] != 30 or pct["eridanus_v"]["n_core_stars_10p5as"] != 29 or pct["eridanus_vi"]["n_core_stars_10p5as"] != 12:
        fail(f"Matched 10.5 arcsec positive control star counts mismatch: {pct}")
    reg22 = di["luminosity_and_initial_imf_mass_by_regime"]["DM_22.25"]
    if not (abs(reg22["f_ap_plummer_10p5"] - 0.634474) < 0.001 and abs(reg22["M_V_aperture_norm_median"] - (-1.172)) < 0.02 and abs(reg22["M_V_illustrative_fap_scaled"] - (-1.739)) < 0.02):
        fail(f"Aperture-normalized vs illustrative f_ap M_V mismatch: {reg22}")

    # 8. Gate v0 honesty
    g0 = res["gate_v0_summary"]
    if g0["prior_discovery_matches"] != 0 or g0["simbad_status"] != "PENDING_SERVICE_OUTAGE":
        fail(f"Gate v0 summary mismatch: {g0}")
    ned_chk = [c for c in gate["checks"] if c["archive"].startswith("NED TAP")]
    sim_chk = [c for c in gate["checks"] if c["archive"].startswith("SIMBAD")]
    if not ned_chk or "175 rows" not in ned_chk[0]["archive"] or "11.67" not in ned_chk[0]["nearest_source"]:
        fail(f"NED TAP check mismatch: {ned_chk}")
    if not sim_chk or sim_chk[0]["status"] != "PENDING_SERVICE_OUTAGE" or sim_chk[0]["hits"] is not None:
        fail(f"SIMBAD PENDING check mismatch: {sim_chk}")

    # 9. CSV table completeness (34 rows w/ negative forced fluxes preserved; 136 peaks -> 69 unique canonical names == 69 keys!)
    with open(OUT_DIR / "columba_core34_morphology_and_photometry.csv", encoding="utf-8") as f:
        r34 = list(csv.DictReader(f))
    if len(r34) != 34:
        fail(f"Expected 34 rows in columba_core34 CSV, got {len(r34)}")
    for col_req in ("fI0_ujy", "eI0_ujy", "fH0_ujy", "eH0_ujy", "fg0_ujy", "eg0_ujy", "fz0_ujy", "ez0_ujy"):
        if col_req not in r34[0]:
            fail(f"Missing flux column {col_req} in columba_core34 CSV")
    # Confirm negative forced Legacy fluxes are preserved (e.g. ID 19 fg0_ujy < 0)
    r19 = next(r for r in r34 if int(r["id_seq"]) == 19)
    if not (float(r19["fg0_ujy"]) < 0.0 and float(r19["fz0_ujy"]) < 0.0):
        fail(f"Negative forced Legacy fluxes not preserved in CSV for ID 19: {r19}")

    with open(OUT_DIR / "peak_to_system_mapping.csv", encoding="utf-8") as f:
        r136 = list(csv.DictReader(f))
    if len(r136) != 136:
        fail(f"Expected 136 rows in peak_to_system_mapping CSV, got {len(r136)}")
    n_cn = len(set(r["canonical_name"] for r in r136))
    n_ck = len(set(r["canonical_key"] for r in r136))
    if n_cn != 69 or n_ck != 69:
        fail(f"Canonical display names ({n_cn}) and keys ({n_ck}) must both equal 69")


def check_scale_v1_counterfactuals(res):
    spec = importlib.util.spec_from_file_location("reproduce_all_mod", BUNDLE_DIR / "reproduce_all.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    classify = mod.classify_scale_v1

    # Baseline live metrics
    base = dict(res["grade_input_metrics"])
    c_base = classify(base)
    if c_base["overall"] != "A \u00b7 E1 \u00b7 [OBJ]":
        fail(f"Baseline overall grade mismatch: {c_base['overall']}")
    if c_base["claims"]["extreme_outer_halo_ufd_hypothesis"]["label"] != "S \u00b7 E1 \u00b7 [OBJ]":
        fail("Baseline Claim 2 grade mismatch")
    if c_base["claims"]["euclid_dr1_tile_sweep_methodology"]["label"] != "A \u00b7 E1 \u00b7 [INFRA]":
        fail("Baseline Claim 3 grade mismatch")
    if c_base != res["classification_scale_v1"]:
        fail("Live summary_results.json classification_scale_v1 differs from classify_scale_v1(grade_input_metrics)")
    if "Z=8.30" not in c_base["claims"]["euclid_dr1_tile_sweep_methodology"]["rationale"]:
        fail("Claim 3 rationale missing dynamic Fornax 7 Z=8.30")

    for cl in c_base["claims"].values():
        if cl["class"] not in VALID_CLASSES or cl["evidence"] not in VALID_EVIDENCE or cl["tag"] not in VALID_SCALE_TAGS:
            fail(f"Invalid Scale v1.0 token in {cl}")

    # Counterfactual 1: Prior discovery hit -> C . E1 . [OBJ] (not auto E2!), Claim 2 -> C . E1 . [NULL]
    r1 = classify(dict(base, prior_discovery_matches=1))
    if r1["overall"] != "C \u00b7 E1 \u00b7 [OBJ]" or r1["claims"]["extreme_outer_halo_ufd_hypothesis"]["label"] != "C \u00b7 E1 \u00b7 [NULL]":
        fail(f"Counterfactual 1 (prior hit) failed: {r1}")

    # Counterfactual 2: Dynamic justification & control/DES sensitivity (3 DES, 1/125 controls stays A.E1 AND updates rationale!)
    r2_dyn = classify(dict(base, n_des_matches=3, n_controls=125, n_ctrl_beat=1, ctrl_beat_frac=1.0 / 125.0))
    rat2 = r2_dyn["claims"]["columba_euclid_1_overdensity"]["rationale"]
    if r2_dyn["overall"] != "A \u00b7 E1 \u00b7 [OBJ]" or "3 DES DR2" not in rat2 or "1/125" not in rat2:
        fail(f"Counterfactual 2a (dynamic rationale) failed: {rat2}")
    r2_fail = classify(dict(base, ctrl_beat_frac=0.05, n_ctrl_beat=10))
    if r2_fail["overall"] != "B \u00b7 E1 \u00b7 [OBJ]":
        fail(f"Counterfactual 2b (control fail) failed: {r2_fail}")

    # Counterfactual 3: PSF & TS failure -> C . E1 . [NULL]; nearby cluster hypothesis -> Claim 2 downgrades to B; missing triad -> Claim 3 downgrades to B
    r3 = classify(dict(base, plummer_ts=14.0, ks_p_ring_vs_gal=0.25))
    if r3["overall"] != "C \u00b7 E1 \u00b7 [NULL]":
        fail(f"Counterfactual 3a (PSF/TS fail) failed: {r3}")
    r3_near = classify(dict(base, hypothesis_d_kpc=56.2, hypothesis_rh_pc=2.17, hypothesis_mv=2.33, benchmarks_triad_recovered=2))
    if r3_near["claims"]["extreme_outer_halo_ufd_hypothesis"]["label"] != "B \u00b7 E1 \u00b7 [OBJ]" or r3_near["claims"]["euclid_dr1_tile_sweep_methodology"]["label"] != "B \u00b7 E1 \u00b7 [INFRA]":
        fail(f"Counterfactual 3b (nearby cluster + missing triad) failed: {r3_near}")

    # Counterfactual 4: Full E2 conditions -> A . E2 . [OBJ] & A . E2 . [INFRA]
    r4 = classify(dict(base, distance_stable_across_error_models=True, simbad_priority_closed=True, heldout_sky_mock_calibrated=True, rivals_quantitatively_excluded=True))
    if r4["overall"] != "A \u00b7 E2 \u00b7 [OBJ]" or r4["claims"]["euclid_dr1_tile_sweep_methodology"]["label"] != "A \u00b7 E2 \u00b7 [INFRA]":
        fail(f"Counterfactual 4 (E2 upgrade) failed: {r4}")

    # Counterfactual 5: Negative E4 gate (spectroscopy + SIMBAD WITHOUT dynamics/chemistry/external/rivals MUST stay E1!) + Full E4 upgrade!
    r5_neg = classify(dict(base, box16_spectroscopy_confirmed=True, simbad_priority_closed=True, distance_stable_across_error_models=True))
    if r5_neg["overall"] != "A \u00b7 E1 \u00b7 [OBJ]" or r5_neg["claims"]["extreme_outer_halo_ufd_hypothesis"]["label"] != "S \u00b7 E1 \u00b7 [OBJ]":
        fail(f"Counterfactual 5a (negative E4 gate) failed: {r5_neg}")
    r5_full = classify(dict(base, box16_spectroscopy_confirmed=True, simbad_priority_closed=True, distance_stable_across_error_models=True, dynamics_or_chemistry_confirmed=True, external_independent_validation=True, rivals_quantitatively_excluded=True))
    if r5_full["overall"] != "A \u00b7 E4 \u00b7 [OBJ]" or r5_full["claims"]["extreme_outer_halo_ufd_hypothesis"]["label"] != "S \u00b7 E4 \u00b7 [OBJ]":
        fail(f"Counterfactual 5b (full E4 upgrade) failed: {r5_full}")


def verify_sha256_manifests():
    s1 = BUNDLE_DIR / "SHA256SUMS.txt"
    s2 = BUNDLE_DIR / "manifest.sha256"
    if not s1.exists() or not s2.exists():
        fail("Missing SHA256SUMS.txt or manifest.sha256", code=2)
    b1 = s1.read_bytes()
    b2 = s2.read_bytes()
    if b1 != b2:
        fail("SHA256SUMS.txt and manifest.sha256 are not byte-identical", code=2)

    expected = {}
    for line in b1.decode("utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail(f"Malformed manifest line: {line!r}", code=2)
        expected[parts[1]] = parts[0]

    actual_files = {}
    for p in sorted(BUNDLE_DIR.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(BUNDLE_DIR).as_posix()
        if rel in MANIFEST_NAMES:
            continue
        actual_files[rel] = sha256_file(p)

    missing = sorted(set(expected.keys()) - set(actual_files.keys()))
    extra = sorted(set(actual_files.keys()) - set(expected.keys()))
    mismatched = sorted(k for k in expected if k in actual_files and expected[k] != actual_files[k])

    if missing:
        fail(f"Missing files listed in SHA256SUMS.txt: {missing}", code=2)
    if extra:
        fail(f"Unexpected extra files not in SHA256SUMS.txt: {extra}", code=2)
    if mismatched:
        fail(f"SHA-256 mismatch on files: {mismatched}", code=2)
    return len(expected)


def main():
    verify_sums = "--verify-sums" in sys.argv[1:]
    n_manifest = 0
    if verify_sums:
        n_manifest = verify_sha256_manifests()
    check_ast_and_hygiene()
    check_fits_headers()
    check_png_qa()
    res = load_json_strict(OUT_DIR / "summary_results.json")
    gate = load_json_strict(DATA_DIR / "gate_v0_exclusion_audit.json")
    check_quantitative_results(res, gate)
    check_scale_v1_counterfactuals(res)
    print(
        f"VERIFY_BUNDLE_R3_PASS | fits=43 | figs=4 | core34=34 | peaks=136 (69 keys/names) | "
        f"scale_v1={res['classification_scale_v1']['overall']} (5 counterfactuals + 1 baseline PASS) | "
        f"manifest_files={n_manifest if verify_sums else 'skipped'}"
    )


if __name__ == "__main__":
    main()
