"""Limit and link-budget calculations for a Coherence-Field transmission test.

These functions do not change the honest simulation in link.py / experiments.py.
They convert the phenomenological coupling g_cf (s^-1) into laboratory
quantities, map Branch-L carriers onto published exclusion bounds, and
compute signal-to-noise and Shannon capacity.

Every bound used here is a labelled literature input. None of them is
evidence that a coherence field exists.

Canonical geometry (shared by the transmission documents):
  cylindrical TM010 cavity, f0 = 5.0 GHz, R = 22.95 mm, h = 30.00 mm.
"""
from __future__ import annotations

import math
from typing import Iterable

import numpy as np

from .params import C_LIGHT, DEFAULTS, H, KB, kappa as kappa_fn, n_thermal

HBAR = H / (2.0 * math.pi)
E_CHARGE = 1.602176634e-19
MU0 = 4.0e-7 * math.pi
EPS0 = 1.0 / (MU0 * C_LIGHT ** 2)
M_E = 9.1093837015e-31

# Natural-unit conversions, Heaviside-Lorentz, hbar = c = 1.
HBAR_EV_S = HBAR / E_CHARGE
HBAR_C_EV_M = HBAR_EV_S * C_LIGHT
# 1 T in eV^2: B_nat = B_SI * sqrt( (hbar c)^3 / (mu0 * e) )
TESLA_TO_EV2 = math.sqrt((HBAR_C_EV_M ** 3) / (MU0 * E_CHARGE))

# Canonical TM010 geometry used by theory, limits, and hardware write-ups.
F0_HZ = DEFAULTS["f0"]
X01 = 2.4048255577
CAVITY_RADIUS_M = X01 * C_LIGHT / (2.0 * math.pi * F0_HZ)
CAVITY_HEIGHT_M = 0.030
CAVITY_VOLUME_M3 = math.pi * CAVITY_RADIUS_M ** 2 * CAVITY_HEIGHT_M
C010 = (2.0 / X01) ** 2
B0_YIG_T = F0_HZ / 28.0e9

# Literature bounds. Laboratory-only means no dark-matter or stellar assumption.
BOUNDS = {
    "alps_ii_gagg": 1.5e-9,          # GeV^-1, 95% CL, m ≲ 0.1 meV
    "osqar_gagg": 3.5e-8,            # GeV^-1, 95% CL, m ≲ 0.3 meV
    "crows_gagg": 4.5e-8,            # GeV^-1 at 7.2 µeV
    "cast_gagg": 5.8e-11,            # GeV^-1, 95% CL, m ≲ 0.02 eV; solar production
    "hb_gagg": 6.6e-11,              # GeV^-1, 95% CL; stellar cooling
    "crows_chi": 4.1e-9,             # at 10.8 µeV
    "darksrf_2023_chi": 1.6e-9,      # below ~6 µeV
    "darksrf_2026_chi_approx": 1.6e-10,  # order-of-magnitude: paper says ~10x tighter
    "alps_ii_chi": 2.0e-7,           # laboratory LSW vector bound
    "terrano_gpe": 7.3e-9,           # lab dipole-dipole, m ≲ 500 µeV
    "solar_chi_m_eV": 4.0e-12,       # Redondo/Raffelt: chi < 4e-12 (eV / m)
}

# Honest-simulation published numbers, copied as reference, not recomputed here.
REPO_NULL_GCF_1H = 0.329             # s^-1, alpha=1e-4, 1 h, 95% CL
REPO_A_SEND = DEFAULTS["a_send"]
REPO_ALPHA = DEFAULTS["alpha"]
YIG_LINEAR_DRIVE_W = 1.0e-3          # conservative linear ceiling for a 1 mm sphere
YIG_NS_1MM = 1.1e19


def omega(f_hz: float = F0_HZ) -> float:
    return 2.0 * math.pi * f_hz


def photon_energy_eV(f_hz: float = F0_HZ) -> float:
    return HBAR_EV_S * omega(f_hz)


def cavity_geometry() -> dict:
    return dict(
        f0_Hz=F0_HZ,
        radius_m=CAVITY_RADIUS_M,
        height_m=CAVITY_HEIGHT_M,
        volume_m3=CAVITY_VOLUME_M3,
        C010=C010,
        B0_YIG_T=B0_YIG_T,
        wavelength_m=C_LIGHT / F0_HZ,
    )


def form_factor(distance_m: float, volume_m3: float = CAVITY_VOLUME_M3,
                c_ff: float = C010, f_hz: float = F0_HZ,
                near_field_cap: float = 0.5) -> float:
    """Order-of-magnitude |G| for two cavities.

    Far field: |G| ~ k^2 V C / (4 pi d). Near field is capped at 0.5,
    matching the CROWS measured |G| ~ 0.5 at centimetre gaps.
    This is not a substitute for a numerical overlap integral.
    """
    k = omega(f_hz) / C_LIGHT
    far = (k ** 2) * volume_m3 * c_ff / (4.0 * math.pi * distance_m)
    return float(min(near_field_cap, far))


def repo_sender_power_W(a_send: float = REPO_A_SEND, alpha: float = REPO_ALPHA,
                        f_hz: float = F0_HZ) -> dict:
    """Power implied by the honest simulation's |a|^2 magnon number."""
    kap = kappa_fn(alpha, f_hz)
    n = a_send ** 2
    p_diss = HBAR * omega(f_hz) * kap * n
    # Critically coupled: half the decay is internal, so Pin = Pdiss / 2
    # for a matched port whose stored energy decays at rate kappa.
    p_in = 0.5 * p_diss
    return dict(kappa=kap, n_magnon=n, P_diss_W=p_diss, P_in_W=p_in,
                n_thermal=n_thermal(f_hz, 300.0))


def amplifier_noise_note() -> dict:
    """Document the honest simulation's n_add without changing it.

    params.py sets n_add = 1000 per 10 ns sample. The corresponding
    white PSD is n_add * dt. Compare with the 300 K thermal PSD of the
    internal mode, 4 n_th / kappa.
    """
    kap = kappa_fn(REPO_ALPHA, F0_HZ)
    n_th = n_thermal(F0_HZ, 300.0)
    s_th = 4.0 * n_th / kap
    s_add = DEFAULTS["n_add"] * DEFAULTS["dt"]
    t_sys_real = 380.0  # 300 K cavity + ~80 K LNA, labelled assumption
    return dict(
        n_add=DEFAULTS["n_add"],
        dt_s=DEFAULTS["dt"],
        thermal_psd_quanta_per_Hz=s_th,
        n_add_psd_quanta_per_Hz=s_add,
        thermal_over_n_add=s_th / s_add,
        n_thermal_300K=n_th,
        assumed_real_Tsys_K=t_sys_real,
        note=(
            "The honest simulation includes thermal magnon noise. Its n_add "
            "term is ~80 times smaller than that thermal PSD, so the published "
            "1-hour bound is essentially a thermal-noise bound. A real 300 K "
            "LNA still adds a modest amount (T_sys ~ 380 K is a labelled "
            "assumption). 1/f drift is not modelled. These published "
            "simulation numbers are left unchanged."
        ),
    )


def gcf_from_power_ratio(p_ratio: float, Q: float, f_hz: float = F0_HZ) -> float:
    """Invert P_out/P_in = 4 Q^2 (g_cf / omega)^2 for identical cavities."""
    return (omega(f_hz) / (2.0 * Q)) * math.sqrt(max(p_ratio, 0.0))


def alp_power_ratio(g_agg_GeVinv: float, B_tesla: float, G: float, Q: float,
                    f_hz: float = F0_HZ) -> float:
    """CROWS / Jaeckel-Ringwald microwave ALP power ratio.

    P_ALP / P_em = (g B / f)^4 |G|^2 Q_em Q_det
    All of g, B, f must be in natural units (eV).
    """
    g_eV = g_agg_GeVinv * 1.0e-9
    B_eV2 = B_tesla * TESLA_TO_EV2
    f_eV = photon_energy_eV(f_hz)
    return ((g_eV * B_eV2 / f_eV) ** 4) * (G ** 2) * (Q ** 2)


def gcf_from_alp(g_agg_GeVinv: float, B_tesla: float, G: float,
                 f_hz: float = F0_HZ) -> float:
    """Map an ALP coupling onto g_cf. Q cancels for identical cavities."""
    # Use Q=1 in the ratio; Q cancels in gcf_from_power_ratio.
    p = alp_power_ratio(g_agg_GeVinv, B_tesla, G, Q=1.0, f_hz=f_hz)
    return gcf_from_power_ratio(p, Q=1.0, f_hz=f_hz)


def alp_from_gcf(g_cf: float, B_tesla: float, G: float,
                 f_hz: float = F0_HZ) -> float:
    """Invert gcf_from_alp. Returns g_agg in GeV^-1."""
    # g_cf = (omega/2) * (g B / f)^2 * G
    # because sqrt(P) = (g B / f)^2 |G|  when Q=1, and g_cf = (omega/2) sqrt(P)
    f_eV = photon_energy_eV(f_hz)
    B_eV2 = B_tesla * TESLA_TO_EV2
    # g_cf = (omega/2) * (g_eV * B / f)^2 * G
    g_eV = (f_eV / B_eV2) * math.sqrt(2.0 * g_cf / (omega(f_hz) * G))
    return g_eV * 1.0e9


def dark_photon_power_ratio(chi: float, m_eV: float, G: float, Q: float,
                            f_hz: float = F0_HZ) -> float:
    """CROWS Eq. (2): P_HSP / P_em = chi^4 (m/f)^8 |G|^2 Q_em Q_det."""
    f_eV = photon_energy_eV(f_hz)
    return (chi ** 4) * ((m_eV / f_eV) ** 8) * (G ** 2) * (Q ** 2)


def gcf_from_dark_photon(chi: float, m_eV: float, G: float,
                         f_hz: float = F0_HZ) -> float:
    p = dark_photon_power_ratio(chi, m_eV, G, Q=1.0, f_hz=f_hz)
    return gcf_from_power_ratio(p, Q=1.0, f_hz=f_hz)


def chi_from_gcf(g_cf: float, m_eV: float, G: float,
                 f_hz: float = F0_HZ) -> float:
    f_eV = photon_energy_eV(f_hz)
    # g_cf = (omega/2) * chi^2 * (m/f)^4 * G
    return math.sqrt(2.0 * g_cf / (omega(f_hz) * G)) / ((m_eV / f_eV) ** 2)


def solar_chi_limit(m_eV: float) -> float:
    """Redondo/Raffelt solar cooling: chi < 4e-12 (eV / m)."""
    return BOUNDS["solar_chi_m_eV"] / m_eV


def gcf_from_spin(g_ae: float, distance_m: float, N_s: float = YIG_NS_1MM,
                  f_hz: float = F0_HZ) -> float:
    """Far-field axion-electron coupling of two YIG spheres, kd >> 1."""
    w = omega(f_hz)
    return (g_ae ** 2 * N_s / (16.0 * math.pi)) * (
        HBAR ** 2 * w ** 2 / (M_E ** 2 * C_LIGHT ** 3 * distance_m)
    )


def received_power_W(g_cf: float, P_in_W: float, Q_tx: float, Q_rx: float,
                     f_hz: float = F0_HZ) -> float:
    kap_tx = omega(f_hz) / Q_tx
    kap_rx = omega(f_hz) / Q_rx
    return (4.0 * g_cf ** 2 / (kap_tx * kap_rx)) * P_in_W


def n_sys(f_hz: float, T_phys: float, T_amp: float) -> float:
    n_th = 0.0 if T_phys <= 0 else n_thermal(f_hz, T_phys)
    n_amp = 0.0 if T_amp <= 0 else (KB * T_amp) / (H * f_hz)
    return n_th + n_amp + 1.0  # +1 SQL for a phase-insensitive amplifier


def shannon_capacity_bps(P_out_W: float, f_hz: float, n_sys_q: float,
                         Q_rx: float) -> dict:
    B = f_hz / Q_rx
    noise = HBAR * omega(f_hz) * n_sys_q * B
    snr = P_out_W / noise if noise > 0 else math.inf
    cap = B * math.log2(1.0 + snr)
    return dict(bandwidth_Hz=B, snr_in_band=snr, capacity_bps=cap)


def coherent_snr(P_out_W: float, f_hz: float, n_sys_q: float, T_s: float) -> float:
    """Amplitude SNR for a known-phase tone integrated for T_s."""
    return math.sqrt(2.0 * P_out_W * T_s / (HBAR * omega(f_hz) * n_sys_q))


def single_shot_snr_at_repo_bound(bit_time_s: float = 1.0e-6) -> dict:
    """SNR of one microsecond bit at the published 1-hour g_cf bound."""
    p = repo_sender_power_W()
    Q = F0_HZ / (kappa_fn(REPO_ALPHA, F0_HZ) / (2.0 * math.pi))
    # Loaded Q corresponding to kappa = 2 alpha omega is Q = 1/(2 alpha)
    Q = 1.0 / (2.0 * REPO_ALPHA)
    P_out = received_power_W(REPO_NULL_GCF_1H, p["P_in_W"], Q, Q)
    nsys = n_sys(F0_HZ, 300.0, 80.0)
    snr = coherent_snr(P_out, F0_HZ, nsys, bit_time_s)
    return dict(
        g_cf=REPO_NULL_GCF_1H,
        bit_time_s=bit_time_s,
        P_in_W=p["P_in_W"],
        P_out_W=P_out,
        n_sys=nsys,
        amplitude_snr=snr,
        note=(
            "A 1 us single-shot decision at the 1-hour null bound has "
            "SNR far below 1. Spacelike tests must average many bits."
        ),
    )


def yig_drive_conflict() -> dict:
    return dict(
        hardware_draft_drive_W=10.0,
        linear_ceiling_W=YIG_LINEAR_DRIVE_W,
        ratio=10.0 / YIG_LINEAR_DRIVE_W,
        note=(
            "10 W is a realistic empty-cavity LSW drive (CROWS used tens of "
            "watts). It is not a linear drive for a 1 mm YIG sphere. Keep "
            "YIG at or below ~1 mW unless that sphere's Suhl threshold is "
            "measured to be higher."
        ),
    )


def dark_photon_window_assessment() -> dict:
    """6-20 ueV laboratory window versus other bounds."""
    m = 15.0e-6
    return dict(
        mass_eV=m,
        frequency_GHz=(m / HBAR_EV_S) / (2.0 * math.pi) / 1e9,
        solar_chi=solar_chi_limit(m),
        crows_chi=BOUNDS["crows_chi"],
        alps_ii_chi=BOUNDS["alps_ii_chi"],
        assumed_lab_ceiling_chi=3.0e-9,
        laboratory_only=True,
        note=(
            "Dark SRF covers m < 6 ueV. CROWS has a narrow dip near 10.8 ueV. "
            "A 6-20 ueV laboratory-only window can remain. Solar cooling at "
            "15 ueV allows chi up to ~3e-7, weaker than CROWS. CMB FIRAS "
            "and other LSW experiments still apply under their own assumptions. "
            "Haloscopes apply only if the dark photon is dark matter."
        ),
    )


def alp_window_assessment() -> dict:
    return dict(
        laboratory_lsw_coherence_loss_eV=1.0e-4,
        cast_gagg=BOUNDS["cast_gagg"],
        hb_gagg=BOUNDS["hb_gagg"],
        laboratory_only=True,
        note=(
            "Optical LSW loses coherence above ~0.1 meV, so 100-400 ueV is "
            "open for laboratory LSW. CAST (solar) and horizontal-branch "
            "cooling still constrain g_agg ~ 6e-11 GeV^-1 in that mass range "
            "unless production is suppressed. The window is laboratory-only."
        ),
    )


def kbit_claim_check() -> dict:
    """Reproduce the draft 2.56 kbit/s figure and state why it is not a telephone."""
    chi = 3.0e-9
    m = 15.0e-6
    G_10cm = 0.5
    G_1km = form_factor(1000.0)
    g_10 = gcf_from_dark_photon(chi, m, G_10cm)
    g_1km = gcf_from_dark_photon(chi, m, G_1km)
    Q = 1.0e7
    P_in = 100.0
    nsys = 1.0
    P10 = received_power_W(g_10, P_in, Q, Q)
    P1k = received_power_W(g_1km, P_in, Q, Q)
    c10 = shannon_capacity_bps(P10, F0_HZ, nsys, Q)
    c1k = shannon_capacity_bps(P1k, F0_HZ, nsys, Q)
    return dict(
        assumed_chi=chi,
        mass_eV=m,
        G_10cm=G_10cm,
        G_1km=G_1km,
        g_cf_10cm=g_10,
        g_cf_1km=g_1km,
        capacity_10cm_bps=c10["capacity_bps"],
        capacity_1km_bps=c1k["capacity_bps"],
        plausible_as_telephone=False,
        note=(
            "A kbit/s figure at 10 cm, Q=1e7, 100 W, 20 mK, and an assumed "
            "chi=3e-9 is a dedicated SRF LSW capacity, not a YIG telephone. "
            "At 1 km the same coupling is not a kbit/s link. chi=3e-9 is an "
            "assumed laboratory-only ceiling, not a measured coupling."
        ),
    )


def link_budget_table() -> list[dict]:
    """Corrected phenomenological budget at the honest-simulation drive."""
    kap = kappa_fn(REPO_ALPHA, F0_HZ)
    rows = []
    for g in (0.33, 0.01, 0.001):
        ratio = (2.0 * g / kap) ** 2
        rows.append(dict(
            g_cf=g,
            power_ratio_dB=10.0 * math.log10(ratio),
            received_quanta=(REPO_A_SEND ** 2) * ratio,
        ))
    return rows


def hardware_tiers() -> list[dict]:
    """Sensitivity ladder. Drive powers respect the YIG linear ceiling."""
    tiers = [
        dict(name="Repo baseline YIG", f_Hz=5e9, Q=5e3, P_in_W=1.04e-9,
             T_phys=300.0, T_amp=80.0, B0_T=B0_YIG_T, yig=True),
        dict(name="High-drive 300 K YIG", f_Hz=5e9, Q=1.67e4, P_in_W=1.0e-3,
             T_phys=300.0, T_amp=80.0, B0_T=B0_YIG_T, yig=True),
        dict(name="Empty Cu cavity 300 K", f_Hz=5e9, Q=2e4, P_in_W=10.0,
             T_phys=300.0, T_amp=80.0, B0_T=1.0, yig=False),
        dict(name="Empty Cu cavity 4 K", f_Hz=5e9, Q=1e5, P_in_W=10.0,
             T_phys=4.0, T_amp=3.0, B0_T=9.0, yig=False),
        dict(name="SRF dark-photon 20 mK", f_Hz=1.3e9, Q=1e9, P_in_W=10.0,
             T_phys=0.02, T_amp=0.0, B0_T=0.0, yig=False),
    ]
    out = []
    G = 0.5
    T = 3600.0
    nc_ul = 5.9915
    for t in tiers:
        nsys = n_sys(t["f_Hz"], t["T_phys"], t["T_amp"])
        kap = omega(t["f_Hz"]) / t["Q"]
        # 95% CL unknown-phase: nc = 2 P T / (hbar omega n) = 5.991
        P_min = 0.5 * nc_ul * HBAR * omega(t["f_Hz"]) * nsys / T
        g_ul = math.sqrt(P_min / t["P_in_W"] * kap * kap) / 2.0
        row = dict(t)
        row["n_sys"] = nsys
        row["g_cf_95CL_1h"] = g_ul
        if t["B0_T"] > 0:
            row["g_agg_95CL_1h"] = alp_from_gcf(g_ul, t["B0_T"], G, t["f_Hz"])
        out.append(row)
    return out


def summarize() -> dict:
    geo = cavity_geometry()
    p = repo_sender_power_W()
    G01 = form_factor(0.1)
    G1 = form_factor(1.0)
    G1km = form_factor(1000.0)
    return dict(
        geometry=geo,
        tesla_to_eV2=TESLA_TO_EV2,
        repo_sender=p,
        amplifier_note=amplifier_noise_note(),
        form_factor=dict(d_0p1m=G01, d_1m=G1, d_1km=G1km),
        alp_at_crows_0p179T_0p1m=gcf_from_alp(BOUNDS["crows_gagg"], B0_YIG_T, 0.5),
        alp_at_alps_0p179T_0p1m=gcf_from_alp(BOUNDS["alps_ii_gagg"], B0_YIG_T, 0.5),
        alp_repo_bound_GeVinv=alp_from_gcf(REPO_NULL_GCF_1H, B0_YIG_T, 0.5),
        dp_at_crows=gcf_from_dark_photon(BOUNDS["crows_chi"], 10.8e-6, 0.5),
        dp_repo_bound_chi=chi_from_gcf(REPO_NULL_GCF_1H, 10.0e-6, 0.5),
        yig_drive=yig_drive_conflict(),
        single_shot=single_shot_snr_at_repo_bound(),
        dark_photon_window=dark_photon_window_assessment(),
        alp_window=alp_window_assessment(),
        kbit_claim=kbit_claim_check(),
        link_budget=link_budget_table(),
        hardware_tiers=hardware_tiers(),
        bounds=BOUNDS,
    )
