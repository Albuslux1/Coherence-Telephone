"""Tests that the honest simulation can fail and does not hard-code conclusions."""
import os
import sys
import numpy as np
import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from ct2.chern import magnon_chern, qwz_chern
from ct2.link import LinkConfig, simulate_bits
from ct2.params import DEFAULTS, LITERATURE, kappa, n_thermal
from ct2.stats import correlate


def test_qwz_chern_pattern():
    vals = [qwz_chern(m, N=24)[0] for m in (-3.0, -1.0, 1.0, 3.0)]
    assert [int(round(v)) for v in vals] == [0, -1, 1, 0]


def test_honeycomb_chern_only_pm1_and_independent_of_bz():
    c1, gap1 = magnon_chern(0.9, 0.25, N=24)
    c2, gap2 = magnon_chern(0.9, 0.80, N=24)
    assert gap1 > 1e-6 and gap2 > 1e-6
    assert int(round(c1)) == -1
    assert int(round(c2)) == int(round(c1))
    assert abs(c1 - round(c1)) < 1e-6


def test_default_coupling_is_zero():
    cfg = LinkConfig()
    assert cfg.g_cf == 0.0
    assert cfg.eps_phonon == 0.0


def test_no_coupling_correlation_near_noise():
    rng = np.random.default_rng(11)
    bits = rng.choice([-1.0, 1.0], 800)
    y = simulate_bits(LinkConfig(eps_leak=0.0, g_cf=0.0, shared_clock=False), bits, rng)
    r = correlate(bits, y)
    assert r["sigma"] < 5.0


def test_injected_coupling_is_detectable_when_isolated():
    rng = np.random.default_rng(12)
    k = kappa(DEFAULTS["alpha"], DEFAULTS["f0"])
    bits = rng.choice([-1.0, 1.0], 2000)
    y = simulate_bits(LinkConfig(eps_leak=0.0, g_cf=0.5 * k * 1e-2, shared_clock=False,
                                 C_send=1, C_recv=1), bits, rng)
    r = correlate(bits, y)
    assert r["sigma"] > 5.0


def test_mismatch_topology_blocks_selective_injection():
    rng = np.random.default_rng(13)
    k = kappa(DEFAULTS["alpha"], DEFAULTS["f0"])
    bits = rng.choice([-1.0, 1.0], 2000)
    y = simulate_bits(LinkConfig(eps_leak=0.0, g_cf=0.5 * k * 1e-2, shared_clock=False,
                                 C_send=1, C_recv=-1, topo_selectivity=1.0), bits, rng)
    r = correlate(bits, y)
    assert r["sigma"] < 5.0


def test_thermal_occupation_room_temperature():
    n = n_thermal(5e9, 300.0)
    assert 1200 < n < 1300


def test_literature_inputs_are_positive():
    assert LITERATURE["yig_1mm_rabi_flatband_Hz"] > LITERATURE["yig_1mm_rabi_dispersive_Hz"]
    assert LITERATURE["mbt_axion_mode_Hz"] == 44e9
    assert LITERATURE["yig_shortwave_lifetime_30mK_s"] > 1e-6


def test_results_json_self_checks_pass_when_present():
    path = os.path.join(HERE, "results", "results.json")
    if not os.path.exists(path):
        pytest.skip("run_all.py has not been executed yet")
    import json
    with open(path) as fh:
        R = json.load(fh)
    assert R["self_checks"]
    assert all(R["self_checks"].values())


def test_mechanical_path_quiet_on_dummy_load():
    rng = np.random.default_rng(21)
    bits = rng.choice([-1.0, 1.0], 800)
    y = simulate_bits(LinkConfig(eps_leak=0.0, eps_phonon=1e-3, dummy_load=True, g_cf=0.0), bits, rng)
    assert correlate(bits, y)["sigma"] < 5.0
