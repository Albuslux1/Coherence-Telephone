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
    T=300.0,                # temperature [K] for the room-temperature leakage-bounding stage
    sphere_diameter=1e-3,   # 1 mm YIG sphere (sets ~1.1e19 Fe spins; mode stays linear here)
    a_send=1.0e4,           # ASSUMPTION: sender steady-state magnon amplitude |a| (|a|^2 = 1e8 magnons,
                            #   a tiny precession angle -> linear regime is valid)
    n_add=1.0e3,            # ASSUMPTION: amplifier-added noise per 10 ns sample, in receiver-mode quanta
                            # NOTE (29 Dec 2026): this is ~80x below the 300 K thermal PSD of the mode.
                            # The published bound is essentially a thermal-noise bound. Value left unchanged.
    dt=10e-9,               # simulation step [s]
    bit_time=2e-6,          # bit duration for the tabletop runs [s]
)

# Published hardware numbers used only as labelled literature inputs.
# None of these is evidence for a coherence field.
LITERATURE = dict(
    # Hong et al., Nat. Commun. (6 Feb 2026): 1 mm YIG sphere, ~5.1 GHz.
    yig_1mm_rabi_dispersive_Hz=92e6,     # comparable dispersive tight-binding lattice
    yig_1mm_rabi_flatband_Hz=180e6,     # 1D Lieb lattice, N = 12 unit cells
    yig_1mm_drive_Hz=5.1e9,
    # Room-temperature Kittel lifetime is set by Gilbert damping, not by the 30 mK result.
    # Serha et al., Sci. Adv. 12, eaee2344 (1 May 2026): short-wavelength magnons, 30 mK.
    yig_shortwave_lifetime_30mK_s=18e-6,
    # Qiu et al., Nature 641, 62 (2025): dynamical axion quasiparticle in 6-layer MnBi2Te4.
    mbt_axion_mode_Hz=44e9,
    mbt_neel_K=25.0,
    # Shen et al., Nat. Commun. 16 (1 Jul 2025): room-temperature YIG cavity + phonons.
    polaromechanical_cooperativity=9.4e3,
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
