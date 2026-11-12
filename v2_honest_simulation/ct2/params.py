"""Physical constants and default parameters (SI units unless noted).

Every number here is either a physical constant, a published YIG value,
or an explicitly labelled ASSUMPTION you can change.
"""
import numpy as np

H = 6.62607015e-34          # Planck constant [J s]
KB = 1.380649e-23           # Boltzmann constant [J/K]
C_LIGHT = 299_792_458.0     # speed of light [m/s]
GAMMA_HZ_PER_T = 28.0e9     # electron gyromagnetic ratio / 2pi [Hz/T]

DEFAULTS = dict(
    f0=5.0e9,               # Kittel-mode frequency of sender [Hz]  (B0 = f0/gamma ~ 0.179 T)
    alpha=1.0e-4,           # Gilbert damping (bulk YIG typical 3e-5 .. 1e-4)
    T=300.0,                # temperature [K]
    sphere_diameter=1e-3,   # 1 mm YIG sphere (sets ~1.1e19 Fe spins; mode stays linear here)
    a_send=1.0e4,           # ASSUMPTION: sender steady-state magnon amplitude |a| (|a|^2 = 1e8 magnons,
                            #   a tiny precession angle -> linear regime is valid)
    n_add=1.0e3,            # ASSUMPTION: amplifier-added noise per 10 ns sample, in receiver-mode quanta
    dt=10e-9,               # simulation step [s]
    bit_time=2e-6,          # bit duration for the tabletop runs [s]
)


def kappa(alpha, f):
    """Energy decay rate of the Kittel mode, kappa = 2*alpha*omega [1/s] (FWHM = kappa/2pi)."""
    return 2.0 * alpha * 2 * np.pi * f


def n_thermal(f, T):
    """Bose-Einstein occupation of a mode at frequency f and temperature T."""
    with np.errstate(over="ignore"):
        return 1.0 / np.expm1(H * f / (KB * T))


def detuning_from_field(dB_tesla):
    """Angular detuning [rad/s] produced by a bias-field change dB (Kittel f = gamma*B)."""
    return 2 * np.pi * GAMMA_HZ_PER_T * dB_tesla


def db_to_amp(db):
    """Isolation in dB (power) -> amplitude ratio."""
    return 10 ** (db / 20.0)
