"""The honest studies. Each returns a plain dict of results (JSON-serialisable)
and draws one figure. Seeds are fixed so a clean run reproduces the numbers."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
from scipy.optimize import brentq

from .params import (DEFAULTS, C_LIGHT, GAMMA_HZ_PER_T, LITERATURE, kappa as kappa_fn, n_thermal,
                     detuning_from_field)
from .chern import magnon_chern, qwz_chern
from .link import LinkConfig, simulate_bits, mode_response
from .stats import correlate, diff_test
from .style import apply as apply_style, PALETTE

apply_style()

DETUNE_10MHZ_T = 10e6 / GAMMA_HZ_PER_T          # 0.357 mT -> 10 MHz Kittel shift


def _bits(rng, n):
    """Stand-in for a hardware/quantum RNG (seeded here only for reproducibility)."""
    return rng.choice([-1.0, 1.0], n)


# --------------------------------------------------------------------------------------
# 1. Chern numbers
# --------------------------------------------------------------------------------------
def chern_study(figdir, N=24):
    out = {}
    # textbook check first: Qi-Wu-Zhang model has known answers
    qwz = {m: float(round(qwz_chern(m, N=N)[0], 6)) + 0.0 for m in (-3.0, -1.0, 1.0, 3.0)}
    out["qwz_check"] = qwz
    D_vals = np.round(np.linspace(-1, 1, 21), 3)
    B_vals = np.round(np.linspace(0, 1, 6), 3)
    grid = np.full((len(D_vals), len(B_vals)), np.nan)
    gaps = np.zeros_like(grid)
    for i, D in enumerate(D_vals):
        for j, Bz in enumerate(B_vals):
            c, gap = magnon_chern(D, Bz, N=N)
            gaps[i, j] = gap
            if gap > 1e-6:
                grid[i, j] = c
    vals = sorted({int(round(x)) for x in grid[np.isfinite(grid)]})
    out["magnon_C_values_found"] = vals
    out["max_abs_noninteger_residual"] = float(np.nanmax(abs(grid - np.round(grid))))
    out["gap_closed_points"] = [float(D) for D, row in zip(D_vals, gaps) if row.min() <= 1e-6]
    out["C_independent_of_Bz"] = bool(np.all([np.allclose(r[np.isfinite(r)], r[np.isfinite(r)][0])
                                              for r in grid if np.isfinite(r).any()]))
    conv = {n: float(round(magnon_chern(0.9, 0.25, N=n)[0], 6)) + 0.0 for n in (24, 48, 96)}
    out["C_at_v1_claimed_point_D0.9_Bz0.25"] = conv
    out["C_for_samples_used_in_2x2"] = {"D=+0.2": int(round(magnon_chern(0.2, 0.25, N=N)[0])),
                                         "D=-0.2": int(round(magnon_chern(-0.2, 0.25, N=N)[0]))}

    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    chern_cmap = LinearSegmentedColormap.from_list(
        "chern", [PALETTE["violet"], "#12182a", PALETTE["cyan"]])
    im = ax[0].imshow(grid.T, origin="lower", aspect="auto", cmap=chern_cmap, vmin=-1.5, vmax=1.5,
                      extent=[D_vals[0] - 0.05, D_vals[-1] + 0.05, B_vals[0] - 0.1, B_vals[-1] + 0.1])
    cb = plt.colorbar(im, ax=ax[0], label="Chern number of lower magnon band")
    cb.ax.yaxis.label.set_color(PALETTE["text"]); cb.ax.tick_params(colors=PALETTE["muted"])
    ax[0].set_xlabel("DMI  D/J"); ax[0].set_ylabel("Zeeman  Bz/J")
    found = ", ".join(f"{v:+d}" for v in vals)
    ax[0].set_title(f"Honeycomb DMI magnon model (FHS, true BZ)\ngapped phases found: C = {found}; Bz cannot change C", fontsize=9)
    ax[1].bar([str(k) for k in conv], list(conv.values()), color=PALETTE["cyan"])
    ax[1].axhline(3, color=PALETTE["red"], ls="--", label="v1 claim: C = 3")
    ax[1].set_ylim(-3.5, 3.5); ax[1].set_xlabel("k-grid N x N")
    ax[1].set_title(f"At v1's 'C=3 point' (D/J=0.9, Bz/J=0.25)\nthe converged answer is C = {conv[96]:+.0f}")
    for x_, v_ in enumerate(conv.values()):
        ax[1].text(x_, v_ - 0.4, f"C = {v_:+.0f}", ha="center", color=PALETTE["text"])
    ax[1].legend()
    fig.tight_layout(); fig.savefig(f"{figdir}/fig1_chern_numbers.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 2. The v1 protocol confound: "topology mismatch" made by detuning the field
# --------------------------------------------------------------------------------------
def old_protocol_confound(figdir, seed=2, nbits=2000):
    rng = np.random.default_rng(seed)
    base = LinkConfig(eps_leak=1e-3, separation=0.01)       # same-cryostat tabletop, -60 dB leak, g_cf = 0
    dBs = np.linspace(-0.6e-3, 0.6e-3, 25)
    amps, sig = [], []
    for dB in dBs:
        s = _bits(rng, nbits)
        r = correlate(s, simulate_bits(LinkConfig(**{**base.__dict__, "dB_recv": dB}), s, rng))
        amps.append(r["amp"]); sig.append(r["sigma"])
    amps = np.array(amps)
    k = base.kappa
    delta = detuning_from_field(dBs)
    lor = (k / 2) / np.sqrt(delta ** 2 + (k / 2) ** 2)
    a0 = amps[np.argmin(abs(dBs))]
    s = _bits(rng, nbits)
    r_m = correlate(s, simulate_bits(LinkConfig(**{**base.__dict__, "dB_recv": 0.0}), s, rng))
    s = _bits(rng, nbits)
    r_x = correlate(s, simulate_bits(LinkConfig(**{**base.__dict__, "dB_recv": DETUNE_10MHZ_T}), s, rng))
    contrast = 20 * np.log10(r_x["amp"] / r_m["amp"])
    out = dict(g_cf=0.0, leak_dB=float(20 * np.log10(base.eps_leak)), matched_amp=r_m["amp"], matched_sigma=r_m["sigma"],
               detuned10MHz_amp=r_x["amp"], detuned10MHz_sigma=r_x["sigma"],
               apparent_topology_contrast_dB=float(contrast),
               lorentzian_prediction_dB=float(20 * np.log10((k / 2) / np.hypot(2 * np.pi * 10e6, k / 2))))

    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    ax.plot(dBs * 1e3, 20 * np.log10(amps / a0), "o", color=PALETTE["cyan"],
            label="simulation (classical leakage only, g_cf = 0)")
    ax.plot(dBs * 1e3, 20 * np.log10(lor), "-", color=PALETTE["amber"],
            label="Lorentzian response of receiver sphere")
    ax.axhline(-20, color=PALETTE["red"], ls=":", label="v1 prediction: >20 dB 'topology contrast'")
    ax.axvline(DETUNE_10MHZ_T * 1e3, color=PALETTE["muted"], ls="--", lw=1)
    ax.text(DETUNE_10MHZ_T * 1e3 + 0.02, -5, "10 MHz\n(0.36 mT)", fontsize=8, color=PALETTE["muted"])
    ax.set_xlabel("receiver bias-field change used to 'switch topology' [mT]")
    ax.set_ylabel("received signal relative to 'matched' [dB]")
    ax.set_title("Field detuning alone reproduces the v1 'topology contrast'", fontsize=10)
    ax.legend(fontsize=8); ax.set_ylim(-40, 5)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig2_v1_protocol_confound.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 3. 2x2 factorial + dummy load
# --------------------------------------------------------------------------------------
CELLS = [("F-match / T-match", 0.0, +1, False),
         ("F-match / T-mismatch", 0.0, -1, False),
         ("F-detuned / T-match", None, +1, False),
         ("F-detuned / T-mismatch", None, -1, False),
         ("Dummy load", 0.0, +1, True)]


def _run_cells(base, rng, nbits):
    res = {}
    for name, dB, Crecv, dummy in CELLS:
        cfg = LinkConfig(**{**base, "dB_recv": DETUNE_10MHZ_T if dB is None else dB,
                            "C_send": +1, "C_recv": Crecv, "dummy_load": dummy})
        s = _bits(rng, nbits)
        res[name] = correlate(s, simulate_bits(cfg, s, rng))
    res["topology_effect_in_F-matched"] = diff_test(res["F-match / T-match"], res["F-match / T-mismatch"])
    res["frequency_effect_in_T-matched"] = diff_test(res["F-match / T-match"], res["F-detuned / T-match"])
    return res


def factorial(figdir, seed=3, nbits=4000):
    rng = np.random.default_rng(seed)
    k = kappa_fn(DEFAULTS["alpha"], DEFAULTS["f0"])
    g_inj = 0.5e-3 * k                       # hypothetical: 2 g/kappa = 1e-3, same size as the -60 dB leak
    setups = {
        "tabletop_classical_world": dict(eps_leak=1e-3, eps_ref=0.3, separation=0.01, g_cf=0.0),
        "tabletop_with_hypothetical_CF": dict(eps_leak=1e-3, eps_ref=0.3, separation=0.01, g_cf=g_inj),
        "v2_isolated_classical_world": dict(eps_leak=1e-8, eps_ref=0.0, separation=30.0, g_cf=0.0, shared_clock=False),
        "v2_isolated_with_hypothetical_CF": dict(eps_leak=1e-8, eps_ref=0.0, separation=30.0, g_cf=g_inj, shared_clock=False),
    }
    out = {"injected_2g_over_kappa": 1e-3, "g_injected_per_s": g_inj, "nbits_per_cell": nbits}
    for name, base in setups.items():
        out[name] = _run_cells(base, rng, nbits)

    fig, axs = plt.subplots(2, 2, figsize=(11.2, 8.2), sharey=False)
    labels = ["F match\nT match", "F match\nT mismatch", "F detuned\nT match", "F detuned\nT mismatch", "dummy"]
    colors = [PALETTE["cyan"], PALETTE["amber"], PALETTE["lime"], PALETTE["violet"], PALETTE["muted"]]
    for ax, (name, res) in zip(axs.ravel(), [(n, out[n]) for n in setups]):
        vals_ = [res[c[0]]["sigma"] for c in CELLS]
        ax.bar(range(5), vals_, color=colors)
        span = max(vals_) - min(min(vals_), 0.0)
        pad = max(1.6, 0.16 * max(span, 1.0))
        for x_, v_ in enumerate(vals_):
            va = "bottom" if v_ >= 0 else "top"
            y_ = v_ + (0.35 if v_ >= 0 else -0.35)
            ax.text(x_, y_, f"{v_:.1f}", ha="center", va=va, fontsize=10, color=PALETTE["text"])
        ax.axhline(0, color=PALETTE["muted"], lw=0.8)
        ax.axhline(5, color=PALETTE["red"], ls="--", lw=1)
        ax.set_xticks(range(5)); ax.set_xticklabels(labels, fontsize=9)
        te = res["topology_effect_in_F-matched"]["z"]
        ax.set_title(f"{name.replace('_', ' ')}\ncontrast z = {te:+.1f}", fontsize=10)
        ax.set_ylim(min(min(vals_), 0.0) - pad, max(max(vals_), 5.0) + pad)
    axs[0, 0].set_ylabel("significance [sigma]")
    axs[1, 0].set_ylabel("significance [sigma]")
    fig.suptitle("2x2 template + dummy load. On YIG this is a leakage-bound design;\n"
                 "a topology contrast is claimed only if a non-detuning control exists.", fontsize=11)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig3_factorial_2x2.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 4. Sensitivity: minimum detectable g_cf and null-result upper bound
# --------------------------------------------------------------------------------------
R5 = -np.log(stats.norm.sf(5.0))             # Rayleigh threshold for a 5-sigma discovery


def _nc_for(power, thresh_R):
    return brentq(lambda nc: stats.ncx2.sf(2 * thresh_R, 2, nc) - power, 1e-6, 1e4)


def _nc_ul(cl=0.95):
    # expected upper limit: observation at the median null (R = ln 2); exclude signals that
    # would have given a larger R with probability >= CL
    return brentq(lambda nc: stats.ncx2.cdf(2 * np.log(2), 2, nc) - (1 - cl), 1e-6, 1e4)


def sensitivity(figdir, seed=4, ncal=20000, mc=(1000, 150, 4000, 60)):
    rng = np.random.default_rng(seed)
    out = {"assumption": "white noise: real hardware has 1/f drift, so measure the Allan deviation "
                         "and stop trusting 1/sqrt(T) scaling past its minimum"}
    curves = {}
    for alpha, bt in ((1e-4, 2e-6), (3e-5, 6e-6)):
        base = dict(alpha=alpha, bit_time=bt, eps_leak=1e-8, separation=30.0, shared_clock=False)
        s = _bits(rng, ncal)
        var_bit = correlate(s, simulate_bits(LinkConfig(**base), s, rng))["v"] * ncal
        # response per unit (2g/kappa), from a noise-free run
        k = kappa_fn(alpha, DEFAULTS["f0"])
        quiet = LinkConfig(**{**base, "T": 1e-9, "n_add": 0.0, "g_cf": 0.5 * k * 1e-3, "shared_clock": True})
        s = _bits(rng, 200)
        eta = correlate(s, simulate_bits(quiet, s, rng))["amp"] / (1e-3 * DEFAULTS["a_send"])
        T = np.logspace(-3, np.log10(3600), 60)
        N = T / bt
        nc5 = _nc_for(0.9, R5); ncul = _nc_ul()
        mu5 = np.sqrt(nc5 * var_bit / (2 * N)); muul = np.sqrt(ncul * var_bit / (2 * N))
        x5 = mu5 / (eta * DEFAULTS["a_send"]); xul = muul / (eta * DEFAULTS["a_send"])
        curves[alpha] = (T, x5, xul)
        key = f"alpha={alpha:g}"
        out[key] = dict(bit_time_s=bt, var_per_bit=float(var_bit), response_eta=float(eta),
                        kappa_per_s=float(k),
                        discovery_5sigma_90pc_2g_over_kappa={f"{t:g}s": float(np.interp(t, T, x5)) for t in (1e-2, 1, 60, 3600)},
                        null_95CL_upper_limit_2g_over_kappa={f"{t:g}s": float(np.interp(t, T, xul)) for t in (1e-2, 1, 60, 3600)},
                        null_95CL_upper_limit_g_per_s_1h=float(np.interp(3600, T, xul) * k / 2),
                        equivalent_leak_dB_1h=float(20 * np.log10(np.interp(3600, T, xul))))
        if alpha == 1e-4:
            # Monte-Carlo check: inject exactly the 5-sigma/90%-power threshold and count detections
            mcres = {}
            for nb, reps in ((mc[0], mc[1]), (mc[2], mc[3])):
                x_thr = np.sqrt(nc5 * var_bit / (2 * nb)) / (eta * DEFAULTS["a_send"])
                cfg = LinkConfig(**{**base, "g_cf": 0.5 * k * x_thr})
                det = 0
                for _ in range(reps):
                    s = _bits(rng, nb)
                    det += correlate(s, simulate_bits(cfg, s, rng))["sigma"] >= 5
                mcres[nb] = dict(injected_2g_over_kappa=float(x_thr), detected_fraction=det / reps, reps=reps)
            nulls = []
            for _ in range(200):
                s = _bits(rng, 1000)
                nulls.append(correlate(s, simulate_bits(LinkConfig(**base), s, rng))["p"])
            out["monte_carlo_check_target_0.9"] = mcres
            out["null_false_positive_rate_p<0.05"] = float(np.mean(np.array(nulls) < 0.05))

    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for alpha, c in ((1e-4, PALETTE["cyan"]), (3e-5, PALETTE["amber"])):
        T, x5, xul = curves[alpha]
        ax.loglog(T, x5, color=c, label=f"5-sigma discovery (90% power), alpha={alpha:g}")
        ax.loglog(T, xul, color=c, ls="--", label=f"null result -> 95% CL upper limit, alpha={alpha:g}")
        ax.loglog(T, xul * np.sqrt(2), color=c, ls=":", lw=1)
    for nb, r in out["monte_carlo_check_target_0.9"].items():
        ax.plot(nb * 2e-6, r["injected_2g_over_kappa"], "*", color=PALETTE["lime"], ms=10)
        ax.annotate(f"MC: {r['detected_fraction']:.0%} detected", (nb * 2e-6, r["injected_2g_over_kappa"]),
                    textcoords="offset points", xytext=(6, 6), fontsize=8, color=PALETTE["text"])
    ax.set_xlabel("integration time on the test stream [s]")
    ax.set_ylabel("coherence-field coupling  2 g_cf / kappa")
    for lvl in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        ax.text(5e3, lvl, f" = {20*np.log10(lvl):.0f} dB leak", va="center", fontsize=7, color=PALETTE["muted"])
    ax.set_xlim(1e-3, 6e4)
    ax.set_title("Simulated null bound on a hypothetical coupling (dotted: leak-subtracted, x sqrt 2)", fontsize=10)
    ax.legend(fontsize=7); ax.grid(True, which="both", alpha=0.2)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig4_sensitivity_bound.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 5. ~1 km spacelike timing test
# --------------------------------------------------------------------------------------
def timing_test(figdir, seed=5, d=1000.0, n_cal=1000, n_test=2000, sigma_sync=30e-9, latency=50e-9):
    rng = np.random.default_rng(seed)
    dt = 10e-9; t_pre = 1e-6; t_len = 8e-6
    n = int(t_len / dt); t_light = d / C_LIGHT
    k = kappa_fn(DEFAULTS["alpha"], DEFAULTS["f0"]); nth = n_thermal(DEFAULTS["f0"], DEFAULTS["T"])
    a_send = DEFAULTS["a_send"]; omega0 = a_send * k / 2
    strength = 1e-2                                          # ILLUSTRATIVE: 2g/kappa or eps = 1e-2
    worlds = {"no coupling": (0.0, 0.0), "classical, light-speed": (strength, 0.0),
              "hypothetical instantaneous CF": (0.0, 0.5 * k * strength)}
    taus = np.arange(0.1e-6, 6.0e-6 + 1e-12, 0.1e-6)
    tau_max = t_light - (5 * np.sqrt(2) * sigma_sync + latency)
    out = dict(distance_m=d, light_time_us=t_light * 1e6, sync_sigma_ns=sigma_sync * 1e9,
               spacelike_decision_deadline_us=tau_max * 1e6, illustrative_strength=strength,
               note="1 km gives 3.34 us; a 100 ms lock-in time constant corresponds to 30,000 km")
    acc_curves = {}
    M = n_cal + n_test
    for wname, (eps, g) in worlds.items():
        bits = rng.integers(0, 2, M)                         # stand-in for a hardware QRNG
        eA = rng.normal(0, sigma_sync, M); eB = rng.normal(0, sigma_sync, M)
        tt = np.arange(n) * dt
        on_A = t_pre + eA
        drive = omega0 * bits[:, None] * (tt[None, :] >= on_A[:, None])
        a_A = mode_response(-1j * drive.astype(complex), 0.0, k, dt, nth, rng)
        drive_del = omega0 * bits[:, None] * (tt[None, :] >= (on_A + t_light)[:, None])
        F = -1j * eps * drive_del + (-1j) * g * a_A
        a_B = mode_response(F.astype(complex), 0.0, k, dt, nth, rng)
        y = a_B + np.sqrt(DEFAULTS["n_add"] / 2) * (rng.standard_normal(a_B.shape) + 1j * rng.standard_normal(a_B.shape))
        start = np.round((t_pre + eB) / dt).astype(int)
        cs = np.concatenate([np.zeros((M, 1)), np.cumsum(y, axis=1)], axis=1)
        accs = []
        for tau in taus:
            m = int(round(tau / dt))
            idx = np.arange(M)
            E = abs((cs[idx, start + m] - cs[idx, start]) / m) ** 2
            # threshold learned on calibration trials only
            Ec, bc = E[:n_cal], bits[:n_cal]
            cand = np.sort(Ec)
            best = max(cand, key=lambda th: np.mean((Ec > th) == bc))
            accs.append(np.mean((E[n_cal:] > best) == bits[n_cal:]))
        accs = np.array(accs); acc_curves[wname] = accs
        i = int(np.argmin(abs(taus - np.floor(tau_max / 0.1e-6) * 0.1e-6)))
        acc_sl = accs[i]
        k_correct = int(round(acc_sl * n_test))
        p = stats.binomtest(k_correct, n_test, 0.5, alternative="greater").pvalue
        out[wname] = dict(accuracy_at_spacelike_deadline=float(acc_sl), tau_used_us=float(taus[i] * 1e6),
                          p_value_vs_chance=float(p), accuracy_at_6us=float(accs[-1]))

    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    for wname, c in zip(worlds, (PALETTE["muted"], PALETTE["amber"], PALETTE["cyan"])):
        ax.plot(taus * 1e6, acc_curves[wname], color=c, label=wname)
    ax.axvspan(0, tau_max * 1e6, color=PALETTE["cyan"], alpha=0.08, label="spacelike window (decision before light could arrive)")
    ax.axvline(t_light * 1e6, color=PALETTE["text"], ls="--", lw=1)
    ax.text(t_light * 1e6 + 0.05, 0.62, f"d/c = {t_light*1e6:.2f} us", fontsize=8, color=PALETTE["text"])
    ax.set_xlabel("receiver decision time after (its own clock's) bit start [us]")
    ax.set_ylabel(f"bit decoding accuracy ({n_test} test trials)")
    ax.set_title("1 km test with independent GPS-disciplined clocks and random bits", fontsize=10)
    ax.set_ylim(0.4, 1.02)
    ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig5_timing_1km.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 6. Timing budget: which mode and temperature the ringdown assumes
# --------------------------------------------------------------------------------------
def timing_budget(figdir):
    """Ringdown of the modes a real protocol might use. Numbers are computed from
    Gilbert damping or taken from labelled literature inputs. Nothing here is a
    communication result."""
    f0 = DEFAULTS["f0"]
    rows = []
    for alpha, T, label in (
        (1e-4, 300.0, "Kittel, 300 K, alpha=1e-4"),
        (3e-5, 300.0, "Kittel, 300 K, alpha=3e-5"),
        (1e-4, 4.0, "Kittel, 4 K, alpha=1e-4 (same damping ASSUMPTION)"),
    ):
        k = kappa_fn(alpha, f0)
        # energy lifetime 1/kappa; amplitude ringdown 2/kappa
        rows.append(dict(label=label, T_K=T, alpha=alpha, kappa_per_s=float(k),
                         energy_lifetime_s=float(1.0 / k),
                         amplitude_ringdown_s=float(2.0 / k),
                         n_thermal=float(n_thermal(f0, T)),
                         source="computed from kappa = 2 alpha omega"))
    lit = LITERATURE["yig_shortwave_lifetime_30mK_s"]
    rows.append(dict(label="short-wavelength magnon, 30 mK (Serha et al. 2026)",
                     T_K=0.03, alpha=None, kappa_per_s=None,
                     energy_lifetime_s=lit, amplitude_ringdown_s=None,
                     n_thermal=float(n_thermal(f0, 0.03)),
                     source="literature lower bound >18 us; NOT the room-temperature Kittel mode"))
    t_light_1km = 1000.0 / C_LIGHT
    out = dict(modes=rows, light_time_1km_s=t_light_1km,
               note="v2 timing uses the 300 K Kittel mode. The 18 us lifetime is a different "
                    "mode at millikelvin temperature and must not be used as the tabletop ringdown.")

    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    labels = [r["label"] for r in rows]
    lifetimes_us = [r["energy_lifetime_s"] * 1e6 for r in rows]
    colors = [PALETTE["cyan"], PALETTE["amber"], PALETTE["violet"], PALETTE["magenta"]]
    ax.barh(range(len(rows)), lifetimes_us, color=colors)
    for i, life in enumerate(lifetimes_us):
        ax.text(life * 1.08, i, f"{life:.2f} us", va="center", fontsize=8, color=PALETTE["text"])
    ax.axvline(t_light_1km * 1e6, color=PALETTE["lime"], ls="--",
               label=f"1 km light time = {t_light_1km*1e6:.2f} us")
    ax.set_xscale("log")
    ax.set_yticks(range(len(rows))); ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("energy lifetime [us], log scale")
    ax.set_title("Ringdown depends on mode and temperature\n(literature 18 us is 30 mK short-wavelength, not 300 K Kittel)")
    ax.legend(fontsize=8, loc="lower right")
    fig.tight_layout(); fig.savefig(f"{figdir}/fig6_timing_budget.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 7. Local dynamical-axion oscillator (materials check, not a link)
# --------------------------------------------------------------------------------------
def dynamical_axion_local(figdir, seed=7):
    """A damped local oscillator at the MnBi2Te4 axion-mode frequency (~44 GHz).

    This models a LOCAL material response delta-theta(t). It does not couple two
    nodes. Decay is an ASSUMPTION because the 2025 Nature paper reports the
    oscillation frequency, not a universal linewidth for every sample.
    """
    rng = np.random.default_rng(seed)
    f = LITERATURE["mbt_axion_mode_Hz"]
    # ASSUMPTION: Q = 40, so energy lifetime ~ Q/(pi f) ~ 0.3 ns. Changeable.
    Q = 40.0
    kappa = np.pi * f / Q
    dt = 0.5e-12
    t = np.arange(0, 2.0e-9, dt)
    drive = np.zeros_like(t)
    drive[(t > 0.05e-9) & (t < 0.15e-9)] = 1.0
    # reuse the one-pole integrator at this GHz scale; n_th ~ 0 at a cryogenic toy temperature
    a = mode_response(drive.astype(complex), 0.0, kappa, dt, 0.0, rng)
    env = np.abs(a)
    # fit lifetime from the tail after the pulse
    tail = t > 0.25e-9
    # log-linear fit of envelope
    y = np.log(np.clip(env[tail], 1e-18, None))
    slope = np.polyfit(t[tail], y, 1)[0]
    tau_fit = float(-1.0 / slope) if slope < 0 else float("nan")
    out = dict(frequency_Hz=f, Q_assumption=Q, kappa_per_s=float(kappa),
               fitted_amplitude_lifetime_s=tau_fit,
               expected_amplitude_lifetime_s=float(2.0 / kappa),
               local_only=True,
               note="Local delta-theta(t) ringdown. Not a two-node channel.")

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.plot(t * 1e9, env, color=PALETTE["cyan"], label="|delta theta| envelope (local)")
    ax.plot(t * 1e9, drive * env.max(), color=PALETTE["amber"], alpha=0.5, label="pump window")
    ax.set_xlabel("time [ns]"); ax.set_ylabel("local amplitude [arb.]")
    ax.set_title("Dynamical axion mode is a local, damped oscillation\n(~44 GHz; lifetime set by an explicit Q assumption)")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig7_dynamical_axion_local.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 8. Literature cavity-magnon coupling for a 1 mm YIG sphere
# --------------------------------------------------------------------------------------
def cavity_coupling_literature(figdir):
    """Normal-mode splitting from published 1 mm YIG couplings. Local device physics."""
    disp = LITERATURE["yig_1mm_rabi_dispersive_Hz"]
    flat = LITERATURE["yig_1mm_rabi_flatband_Hz"]
    f_drive = LITERATURE["yig_1mm_drive_Hz"]
    # vacuum Rabi splitting = 2g/2pi, so g/2pi = splitting/2
    out = dict(
        source="Hong et al., Nat. Commun. (6 Feb 2026), 1 mm YIG sphere near 5.1 GHz",
        rabi_splitting_dispersive_Hz=disp,
        rabi_splitting_flatband_Hz=flat,
        g_over_2pi_dispersive_Hz=disp / 2,
        g_over_2pi_flatband_Hz=flat / 2,
        drive_Hz=f_drive,
        note="These are local magnon-photon couplings. They set realistic cavity parameters; "
             "they are not a long-range link.",
    )
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    ax.bar(["dispersive lattice\n92 MHz", "Lieb flat-band\n180 MHz"],
           [disp / 1e6, flat / 1e6], color=[PALETTE["cyan"], PALETTE["amber"]])
    ax.set_ylabel("reported Rabi splitting [MHz]")
    ax.set_title("1 mm YIG sphere: published magnon-photon splittings\n(Hong et al. 2026; local device measurement)")
    fig.tight_layout(); fig.savefig(f"{figdir}/fig8_cavity_coupling.png"); plt.close(fig)
    return out


# --------------------------------------------------------------------------------------
# 9. Phonon / mechanical crosstalk as an extra classical path
# --------------------------------------------------------------------------------------
def phonon_leakage_check(figdir, seed=9, nbits=1500):
    """If a mechanical path is present, the dummy-load and frequency tests must see it.
    Default isolated setup keeps eps_phonon = 0; this study injects a labelled ASSUMPTION."""
    rng = np.random.default_rng(seed)
    eps = 1e-3   # ASSUMPTION: -60 dB mechanical amplitude path
    base = dict(eps_leak=0.0, eps_phonon=eps, separation=0.01, g_cf=0.0, shared_clock=True)
    s = _bits(rng, nbits)
    matched = correlate(s, simulate_bits(LinkConfig(**base), s, rng))
    s = _bits(rng, nbits)
    dummy = correlate(s, simulate_bits(LinkConfig(**{**base, "dummy_load": True}), s, rng))
    s = _bits(rng, nbits)
    detuned = correlate(s, simulate_bits(LinkConfig(**{**base, "dB_recv": DETUNE_10MHZ_T}), s, rng))
    out = dict(eps_phonon=eps, matched=matched, dummy_load=dummy, detuned_10MHz=detuned,
               note="Mechanical path is driven by the sender sphere. Dummy load turns the sphere "
                    "off, so this path should go quiet. Frequency detuning still suppresses it. "
                    "eps_phonon is an ASSUMPTION; a real lab must measure mechanical witnesses.")
    # With dummy_load, sender sphere is not excited, so phonon drive from the sphere is zero
    # in this model. The matched vs detuned contrast is the diagnostic.
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    vals = [matched["sigma"], detuned["sigma"], dummy["sigma"]]
    ax.bar(["matched\nfrequency", "detuned\n10 MHz", "dummy load"], vals,
           color=[PALETTE["cyan"], PALETTE["amber"], PALETTE["muted"]])
    ax.axhline(0, color=PALETTE["muted"], lw=0.8)
    ax.axhline(5, color=PALETTE["red"], ls="--", label="5 sigma")
    ymin = min(min(vals), 0.0)
    ymax = max(max(vals), 5.0)
    pad = max(1.8, 0.14 * (ymax - ymin))
    for x_, v_ in enumerate(vals):
        va = "bottom" if v_ >= 0 else "top"
        y_ = v_ + (0.35 if v_ >= 0 else -0.35)
        ax.text(x_, y_, f"{v_:.1f}", ha="center", va=va, fontsize=9, color=PALETTE["text"])
    ax.set_ylim(ymin - pad, ymax + pad)
    ax.set_ylabel("significance [sigma]")
    ax.set_title("Injected phonon crosstalk (g_cf = 0)\nfrequency detuning suppresses a classical mechanical path")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(f"{figdir}/fig9_phonon_leakage.png"); plt.close(fig)
    return out
