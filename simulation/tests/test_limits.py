"""Tests for the transmission-limit calculations.

These tests must not change the honest simulation's published results.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from ct2.limits import (
    BOUNDS, B0_YIG_T, CAVITY_HEIGHT_M, CAVITY_RADIUS_M, F0_HZ, TESLA_TO_EV2,
    alp_from_gcf, alp_power_ratio, amplifier_noise_note, cavity_geometry,
    chi_from_gcf, dark_photon_power_ratio, form_factor, gcf_from_alp,
    gcf_from_dark_photon, kbit_claim_check, link_budget_table,
    repo_sender_power_W, single_shot_snr_at_repo_bound, solar_chi_limit,
    yig_drive_conflict,
)
from ct2.params import DEFAULTS


def test_tesla_conversion():
    assert 195.0 < TESLA_TO_EV2 < 196.0


def test_canonical_tm010_geometry():
    geo = cavity_geometry()
    assert abs(geo["radius_m"] - 0.02295) < 2e-5
    assert geo["height_m"] == 0.030
    assert abs(CAVITY_RADIUS_M - 0.02295) < 2e-5
    assert CAVITY_HEIGHT_M == 0.030
    assert abs(B0_YIG_T - 5.0 / 28.0) < 1e-12


def test_crows_dark_photon_uses_eighth_power():
    # Doubling the mass at fixed chi must raise the power ratio by 2^8 = 256.
    p1 = dark_photon_power_ratio(1e-9, 10e-6, 0.5, Q=1.0)
    p2 = dark_photon_power_ratio(1e-9, 20e-6, 0.5, Q=1.0)
    assert abs(p2 / p1 - 256.0) < 1e-9


def test_alp_gcf_roundtrip():
    g = 4.5e-8
    gcf = gcf_from_alp(g, B0_YIG_T, 0.5)
    back = alp_from_gcf(gcf, B0_YIG_T, 0.5)
    assert abs(back / g - 1.0) < 1e-9


def test_dark_photon_gcf_roundtrip():
    chi = 4.1e-9
    gcf = gcf_from_dark_photon(chi, 10.8e-6, 0.5)
    back = chi_from_gcf(gcf, 10.8e-6, 0.5)
    assert abs(back / chi - 1.0) < 1e-9


def test_repo_drive_is_nanowatt():
    p = repo_sender_power_W()
    assert 1.5e-9 < p["P_diss_W"] < 3.0e-9
    assert 0.7e-9 < p["P_in_W"] < 1.5e-9


def test_link_budget_matches_published_minus_140_db():
    rows = {r["g_cf"]: r for r in link_budget_table()}
    assert abs(rows[0.33]["power_ratio_dB"] + 140.0) < 1.0
    assert 1.0e-6 < rows[0.33]["received_quanta"] < 1.3e-6


def test_amplifier_note_does_not_change_params():
    note = amplifier_noise_note()
    assert DEFAULTS["n_add"] == 1.0e3
    assert DEFAULTS["dt"] == 10e-9
    assert note["thermal_over_n_add"] > 50.0
    assert "left unchanged" in note["note"]


def test_yig_cannot_take_ten_watts():
    c = yig_drive_conflict()
    assert c["hardware_draft_drive_W"] == 10.0
    assert c["linear_ceiling_W"] == 1.0e-3
    assert c["ratio"] == 1.0e4


def test_single_shot_microsecond_snr_is_tiny():
    s = single_shot_snr_at_repo_bound(1.0e-6)
    assert s["amplitude_snr"] < 1e-3


def test_kbit_claim_fails_at_one_kilometre():
    k = kbit_claim_check()
    assert k["capacity_10cm_bps"] > 100.0
    assert k["capacity_1km_bps"] < 1.0
    assert k["plausible_as_telephone"] is False


def test_solar_chi_at_15ueV_is_weaker_than_crows():
    assert solar_chi_limit(15e-6) > BOUNDS["crows_chi"]


def test_form_factor_falls_with_distance():
    assert form_factor(0.1) > form_factor(1.0) > form_factor(1000.0)
    assert form_factor(1000.0) < 1e-3


def test_honest_simulation_defaults_untouched():
    assert DEFAULTS["a_send"] == 1.0e4
    assert DEFAULTS["alpha"] == 1.0e-4
    assert DEFAULTS["n_add"] == 1.0e3
    assert F0_HZ == 5.0e9


def test_alp_power_ratio_scales_as_g_fourth():
    p1 = alp_power_ratio(1e-9, 1.0, 0.5, Q=10.0)
    p2 = alp_power_ratio(2e-9, 1.0, 0.5, Q=10.0)
    assert abs(p2 / p1 - 16.0) < 1e-9
