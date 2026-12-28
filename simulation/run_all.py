#!/usr/bin/env python3
"""Regenerate every figure and the results table for the honest simulation.

    pip install -r requirements.txt
    python run_all.py

Outputs: figures/fig1..fig9_*.png, results/results.json, results/results_table.md
Self-checks can fail. Exit code is 1 if any check fails.
"""
import json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ct2 import experiments as ex  # noqa: E402
from ct2.params import DEFAULTS, LITERATURE, kappa, n_thermal  # noqa: E402

FIG = os.path.join(HERE, "figures"); RES = os.path.join(HERE, "results")
os.makedirs(FIG, exist_ok=True); os.makedirs(RES, exist_ok=True)


def main():
    t0 = time.time(); R = {}
    k = kappa(DEFAULTS["alpha"], DEFAULTS["f0"])
    R["setup"] = dict(f0_GHz=DEFAULTS["f0"] / 1e9, alpha=DEFAULTS["alpha"], T_K=DEFAULTS["T"],
                      kappa_per_s=k, linewidth_FWHM_MHz=k / (2 * np.pi) / 1e6,
                      n_thermal=n_thermal(DEFAULTS["f0"], DEFAULTS["T"]),
                      sender_amplitude_a=DEFAULTS["a_send"], numpy=np.__version__,
                      literature=LITERATURE)
    steps = [("chern", ex.chern_study), ("v1_protocol_confound", ex.old_protocol_confound),
             ("factorial_2x2", ex.factorial), ("sensitivity", ex.sensitivity),
             ("timing_1km", ex.timing_test), ("timing_budget", ex.timing_budget),
             ("dynamical_axion_local", ex.dynamical_axion_local),
             ("cavity_coupling_literature", ex.cavity_coupling_literature),
             ("phonon_leakage", ex.phonon_leakage_check)]
    for name, fn in steps:
        t = time.time(); print(f"[{name}] running...", flush=True)
        R[name] = fn(FIG)
        print(f"[{name}] done in {time.time() - t:.1f} s", flush=True)

    checks = {}
    c = R["chern"]
    checks["QWZ textbook Chern numbers (0,-1,+1,0 pattern)"] = [int(round(c["qwz_check"][m])) for m in (-3.0, -1.0, 1.0, 3.0)] == [0, -1, 1, 0]
    checks["magnon model gives only |C|<=1"] = set(c["magnon_C_values_found"]) <= {-1, 0, 1}
    checks["FHS results are integers"] = c["max_abs_noninteger_residual"] < 1e-6
    f = R["factorial_2x2"]
    checks["classical world: no topology effect (|z|<3) in either setup"] = all(
        abs(f[s]["topology_effect_in_F-matched"]["z"]) < 3 for s in ("tabletop_classical_world", "v2_isolated_classical_world"))
    checks["injected CF is recovered as a topology effect (z>5) in isolated setup"] = \
        f["v2_isolated_with_hypothetical_CF"]["topology_effect_in_F-matched"]["z"] > 5
    checks["isolated classical world: every cell below 5 sigma"] = all(
        f["v2_isolated_classical_world"][cell[0]]["sigma"] < 5 for cell in ex.CELLS)
    s = R["sensitivity"]
    checks["null false-positive rate at p<0.05 within 0.01..0.10"] = 0.01 <= s["null_false_positive_rate_p<0.05"] <= 0.10
    checks["MC detection at threshold ~90% (0.75..1.0)"] = all(
        0.75 <= v["detected_fraction"] <= 1.0 for v in s["monte_carlo_check_target_0.9"].values())
    tm = R["timing_1km"]
    checks["light-speed world is at chance inside spacelike window (p>0.01)"] = tm["classical, light-speed"]["p_value_vs_chance"] > 0.01
    checks["instantaneous world beats chance inside spacelike window (p<1e-6)"] = tm["hypothetical instantaneous CF"]["p_value_vs_chance"] < 1e-6
    tb = R["timing_budget"]
    kittel_300 = next(r for r in tb["modes"] if r["label"].startswith("Kittel, 300 K, alpha=1e-4"))
    checks["300 K Kittel lifetime is sub-microsecond"] = kittel_300["energy_lifetime_s"] < 1e-6
    checks["30 mK literature lifetime is not used as the Kittel ringdown"] = (
        LITERATURE["yig_shortwave_lifetime_30mK_s"] > 10 * kittel_300["energy_lifetime_s"])
    ax = R["dynamical_axion_local"]
    checks["local axion lifetime matches the assumed decay"] = (
        np.isfinite(ax["fitted_amplitude_lifetime_s"])
        and abs(ax["fitted_amplitude_lifetime_s"] - ax["expected_amplitude_lifetime_s"])
        / ax["expected_amplitude_lifetime_s"] < 0.15)
    ph = R["phonon_leakage"]
    checks["mechanical path is frequency-sensitive (detuned sigma < matched sigma)"] = (
        ph["detuned_10MHz"]["sigma"] < ph["matched"]["sigma"])
    checks["mechanical path goes quiet on dummy load"] = ph["dummy_load"]["sigma"] < 5
    cc = R["cavity_coupling_literature"]
    checks["cavity figure uses the labelled literature splittings"] = (
        cc["rabi_splitting_dispersive_Hz"] == LITERATURE["yig_1mm_rabi_dispersive_Hz"]
        and cc["rabi_splitting_flatband_Hz"] == LITERATURE["yig_1mm_rabi_flatband_Hz"])
    R["self_checks"] = checks
    R["runtime_s"] = round(time.time() - t0, 1)

    with open(os.path.join(RES, "results.json"), "w") as fh:
        json.dump(R, fh, indent=2, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    write_table(R)
    print("\nSELF-CHECKS")
    for kk, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {kk}")
    print(f"\nTotal runtime {R['runtime_s']} s. Figures in {FIG}, tables in {RES}")
    return 0 if all(checks.values()) else 1


def write_table(R):
    c, o, f, s, t = R["chern"], R["v1_protocol_confound"], R["factorial_2x2"], R["sensitivity"], R["timing_1km"]
    L = [
         '<p align="center">',
         "  <picture>",
         '    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">',
         '    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">',
         '    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">',
         '    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">',
         "  </picture>",
         "</p>",
         "",
         "# Honest simulation results", "",
         f"Generated by `run_all.py` (numpy {R['setup']['numpy']}, runtime {R['runtime_s']} s). Seeds are fixed.", "",
         "## Setup", "",
         f"- Kittel mode {R['setup']['f0_GHz']} GHz, Gilbert alpha = {R['setup']['alpha']}, linewidth (FWHM) = "
         f"{R['setup']['linewidth_FWHM_MHz']:.2f} MHz, T = {R['setup']['T_K']} K, thermal magnons per mode = {R['setup']['n_thermal']:.0f}",
         "- Default hypothetical coupling g_cf = 0. Literature inputs are listed in `ct2/params.py`.", "",
         "## 1. Chern numbers (Fukui-Hatsugai-Suzuki)", "",
         f"- Textbook check (Qi-Wu-Zhang, m = -3, -1, 1, 3): {list(c['qwz_check'].values())}",
         f"- Honeycomb DMI magnon model: Chern values that exist = **{c['magnon_C_values_found']}**; gap closes at D = {c['gap_closed_points']}",
         f"- C does not depend on Bz: {c['C_independent_of_Bz']}",
         f"- At v1's claimed 'C = 3' point (D/J = 0.9, Bz/J = 0.25): {c['C_at_v1_claimed_point_D0.9_Bz0.25']} (grid N: C)",
         f"- Samples used for the 2x2: {c['C_for_samples_used_in_2x2']}", "",
         "## 2. v1 protocol confound (g_cf = 0, -60 dB leak, mismatch made by field detuning)", "",
         f"- 'Matched': amplitude {o['matched_amp']:.2f} quanta, {o['matched_sigma']:.1f} sigma",
         f"- 'Mismatched' (+0.357 mT = 10 MHz): amplitude {o['detuned10MHz_amp']:.2f}, {o['detuned10MHz_sigma']:.1f} sigma",
         f"- Apparent 'topology contrast' from classical leakage alone: **{-o['apparent_topology_contrast_dB']:.1f} dB suppression** "
         f"(Lorentzian prediction {-o['lorentzian_prediction_dB']:.1f} dB; v1 predicted > 20 dB as its topology signature)", "",
         f"## 3. 2x2 factorial + dummy load ({f['nbits_per_cell']} random bits per cell; injected 2g/kappa = {f['injected_2g_over_kappa']:g} where noted)", "",
         "| setup | F-match/T-match | F-match/T-mismatch | F-detuned/T-match | F-detuned/T-mismatch | dummy load | topology effect z |",
         "|---|---|---|---|---|---|---|"]
    for name in ("tabletop_classical_world", "tabletop_with_hypothetical_CF", "v2_isolated_classical_world", "v2_isolated_with_hypothetical_CF"):
        r = f[name]
        cells = " | ".join(f"{r[cn[0]]['sigma']:.1f} sigma" for cn in ex.CELLS)
        L.append(f"| {name} | {cells} | {r['topology_effect_in_F-matched']['z']:+.1f} |")
    L += ["", "## 4. Sensitivity (white-noise assumption)", ""]
    for key in ("alpha=0.0001", "alpha=3e-05"):
        r = s[key]
        L.append(f"- {key}: 5-sigma discovery threshold 2g/kappa = "
                 + ", ".join(f"{k_}: {v:.2e}" for k_, v in r["discovery_5sigma_90pc_2g_over_kappa"].items()))
        L.append(f"  - Null result 95% CL upper limit 2g/kappa = "
                 + ", ".join(f"{k_}: {v:.2e}" for k_, v in r["null_95CL_upper_limit_2g_over_kappa"].items())
                 + f"  -> after 1 h: g_cf < {r['null_95CL_upper_limit_g_per_s_1h']:.2e} /s "
                 f"(equivalent to a {r['equivalent_leak_dB_1h']:.0f} dB leak)")
    L.append(f"- Monte-Carlo check at the threshold (target 90%): " + ", ".join(
        f"N={nb}: {v['detected_fraction']:.0%} of {v['reps']}" for nb, v in s["monte_carlo_check_target_0.9"].items()))
    L.append(f"- Null false-positive rate at p < 0.05: {s['null_false_positive_rate_p<0.05']:.3f}")
    L += ["", "## 5. 1 km timing test", "",
          f"- Light time {t['light_time_us']:.3f} us; sync sigma {t['sync_sigma_ns']:.0f} ns per node; spacelike deadline {t['spacelike_decision_deadline_us']:.3f} us",
          "| world | accuracy at spacelike deadline | p vs chance | accuracy at 6 us |", "|---|---|---|---|"]
    for w in ("no coupling", "classical, light-speed", "hypothetical instantaneous CF"):
        L.append(f"| {w} | {t[w]['accuracy_at_spacelike_deadline']:.3f} (tau = {t[w]['tau_used_us']:.1f} us) | {(f"{t[w]['p_value_vs_chance']:.2g}" if t[w]['p_value_vs_chance'] > 0 else '< 1e-300')} | {t[w]['accuracy_at_6us']:.3f} |")
    tb = R["timing_budget"]
    L += ["", "## 6. Timing budget (mode and temperature)", ""]
    for row in tb["modes"]:
        L.append(f"- {row['label']}: energy lifetime {row['energy_lifetime_s']*1e6:.3f} us ({row['source']})")
    ax = R["dynamical_axion_local"]
    L += ["", "## 7. Local dynamical-axion oscillator", "",
          f"- Frequency {ax['frequency_Hz']/1e9:.1f} GHz; Q assumption {ax['Q_assumption']}; "
          f"fitted amplitude lifetime {ax['fitted_amplitude_lifetime_s']*1e9:.3f} ns",
          f"- {ax['note']}"]
    cc = R["cavity_coupling_literature"]
    L += ["", "## 8. Published 1 mm YIG cavity couplings", "",
          f"- Dispersive Rabi splitting {cc['rabi_splitting_dispersive_Hz']/1e6:.0f} MHz; "
          f"flat-band {cc['rabi_splitting_flatband_Hz']/1e6:.0f} MHz ({cc['source']})"]
    ph = R["phonon_leakage"]
    L += ["", "## 9. Phonon / mechanical crosstalk (g_cf = 0)", "",
          f"- Matched {ph['matched']['sigma']:.1f} sigma; detuned 10 MHz {ph['detuned_10MHz']['sigma']:.1f} sigma; "
          f"dummy load {ph['dummy_load']['sigma']:.1f} sigma"]
    L += ["", "## Self-checks", ""] + [f"- [{'PASS' if v else 'FAIL'}] {k_}" for k_, v in R["self_checks"].items()]
    with open(os.path.join(RES, "results_table.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main())
