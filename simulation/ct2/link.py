"""Two-node YIG link: Kittel-mode magnons with thermal Langevin noise.

Each sphere's uniform (Kittel) mode is the linearised Landau-Lifshitz-Gilbert
equation, i.e. a damped harmonic oscillator for the complex magnon amplitude a
(|a|^2 = magnon number). In the frame rotating at the sender frequency f_A:

    da/dt = -(i*Delta + kappa/2) a + F(t) + sqrt(kappa) * xi(t),   <|a|^2>_thermal = n_th

It is integrated EXACTLY (zero-order-hold) as a one-pole complex IIR filter,
which is why the whole study runs in a couple of minutes on a laptop.

Coupling channels into the receiver (B):
  1. classical leakage   : eps_leak * (sender drive), delayed by d/c, filtered by
                           B's own Lorentzian response -> frequency dependent.
  2. shared reference    : eps_ref * s(t) added straight to B's *measured output*
                           (pickup on a shared clock/reference/ground). Frequency
                           independent. Zero when clocks are independent.
  3. hypothetical CF     : g_cf * a_A(t), INSTANTANEOUS, multiplied by
                           topo_factor(C_A, C_B). Default g_cf = 0.
Nothing here knows which outcome is "wanted".
"""
from dataclasses import dataclass, field
import numpy as np
from scipy.signal import lfilter
from .params import DEFAULTS, kappa as kappa_fn, n_thermal, detuning_from_field, C_LIGHT


@dataclass
class LinkConfig:
    f0: float = DEFAULTS["f0"]
    alpha: float = DEFAULTS["alpha"]
    T: float = DEFAULTS["T"]
    a_send: float = DEFAULTS["a_send"]
    n_add: float = DEFAULTS["n_add"]
    dt: float = DEFAULTS["dt"]
    bit_time: float = DEFAULTS["bit_time"]
    dB_recv: float = 0.0          # receiver bias-field offset [T] (frequency detuning knob)
    C_send: int = 1               # sender band Chern number (label of the sample)
    C_recv: int = 1               # receiver band Chern number
    g_cf: float = 0.0             # hypothetical coherence-field coupling [1/s]; DEFAULT ZERO
    topo_selectivity: float = 1.0 # 1 -> CF only couples when C_send == C_recv; 0 -> topology-blind
    eps_leak: float = 0.0         # classical leakage amplitude ratio (e.g. 1e-3 = -60 dB)
    eps_ref: float = 0.0          # shared-reference pickup, in receiver quanta per unit drive
    eps_phonon: float = 0.0       # ASSUMPTION: mechanical/phonon crosstalk amplitude ratio.
                                  #   Shen et al. 2025 showed cavity-magnon polaritons couple to
                                  #   a mechanical mode at room temperature. Default 0; a real
                                  #   lab must measure it. Light-speed delayed like other leakage.
    separation: float = 0.01      # [m] sets the light-speed delay of leakage
    dummy_load: bool = False      # sender drive into a 50-ohm load: sphere NOT excited, electronics still on
    shared_clock: bool = True     # False -> independent clocks: random receiver phase, eps_ref forced to 0

    @property
    def kappa(self):
        return kappa_fn(self.alpha, self.f0)

    @property
    def n_th(self):
        return n_thermal(self.f0, self.T)

    def topo_factor(self):
        match = 1.0 if self.C_send == self.C_recv else 0.0
        return self.topo_selectivity * match + (1 - self.topo_selectivity)


def mode_response(force, delta, kappa, dt, n_th, rng):
    """Exact integration of da/dt = -(i delta + kappa/2) a + force + thermal noise.
    force: complex array (..., n). Returns a with same shape, started in thermal equilibrium."""
    lam = 1j * delta + kappa / 2
    p = np.exp(-lam * dt)
    u = force * (1 - p) / lam
    s = np.sqrt(n_th * (1 - abs(p) ** 2) / 2)
    w = s * (rng.standard_normal(force.shape) + 1j * rng.standard_normal(force.shape))
    a0 = np.sqrt(n_th / 2) * (rng.standard_normal(force.shape[:-1]) + 1j * rng.standard_normal(force.shape[:-1]))
    zi = (p * a0)[..., None]
    y, _ = lfilter([1.0], [1.0, -p], u + w, axis=-1, zi=zi)
    return y


def simulate_bits(cfg: LinkConfig, symbols, rng, sym_kind="bpsk"):
    """Run a bit stream through the link. symbols: array of +/-1 (bpsk) or 0/1 (ook).
    Returns per-bit averaged receiver outputs y_k (complex), one per symbol."""
    spb = int(round(cfg.bit_time / cfg.dt))
    s = np.repeat(np.asarray(symbols, float), spb)          # drive envelope in units of Omega0
    kap = cfg.kappa
    omega0 = cfg.a_send * kap / 2                            # resonant drive giving |a_A| = a_send
    drive = omega0 * s
    # sender sphere (resonant with its own drive)
    if cfg.dummy_load:
        a_A = np.zeros_like(drive, dtype=complex)
    else:
        a_A = mode_response(-1j * drive.astype(complex), 0.0, kap, cfg.dt, cfg.n_th, rng)
    # classical leakage, delayed by light travel time
    nd = int(round(cfg.separation / C_LIGHT / cfg.dt))
    drive_del = np.concatenate([np.zeros(nd), drive[:len(drive) - nd]]) if nd else drive
    F_B = -1j * cfg.eps_leak * drive_del
    # Mechanical path is driven by the sender sphere, not by the electronics envelope.
    # Dummy load turns the sphere off, so this path goes quiet.
    if cfg.eps_phonon:
        a_del = np.concatenate([np.zeros(nd, dtype=complex), a_A[:len(a_A) - nd]]) if nd else a_A
        # Scale so eps_phonon = 1e-3 is a -60 dB-class path when the sphere is fully driven.
        omega0 = cfg.a_send * cfg.kappa / 2.0
        F_B = F_B + (-1j) * cfg.eps_phonon * omega0 * (a_del / max(cfg.a_send, 1.0))
    # hypothetical coherence-field coupling (instantaneous), default off
    if cfg.g_cf:
        F_B = F_B + (-1j) * cfg.g_cf * cfg.topo_factor() * a_A
    delta_B = detuning_from_field(cfg.dB_recv)
    a_B = mode_response(F_B.astype(complex), delta_B, kap, cfg.dt, cfg.n_th, rng)
    # measurement: receiver LO phase, amplifier noise, shared-reference pickup
    phase = 0.0 if cfg.shared_clock else rng.uniform(0, 2 * np.pi)
    y = a_B * np.exp(1j * phase)
    y += np.sqrt(cfg.n_add / 2) * (rng.standard_normal(y.shape) + 1j * rng.standard_normal(y.shape))
    if cfg.shared_clock and cfg.eps_ref:
        y += cfg.eps_ref * s
    yb = y.reshape(len(symbols), spb)[:, spb // 4:].mean(axis=1)   # skip ring-up transient
    return yb
