"""Chern numbers via the Fukui-Hatsugai-Suzuki (FHS) lattice method.

FHS (J. Phys. Soc. Jpn. 74, 1674 (2005)) gives an exactly integer result on any
grid fine enough to resolve the Berry curvature, as long as the band gap is open.
We integrate over the *true* hexagonal Brillouin zone using the reciprocal
lattice vectors, in a periodic gauge.
"""
import numpy as np

# ---- honeycomb geometry --------------------------------------------------
_D = [np.array([1.0, 0.0]), np.array([-0.5, np.sqrt(3) / 2]), np.array([-0.5, -np.sqrt(3) / 2])]
A1 = _D[0] - _D[1]
A2 = _D[0] - _D[2]
RECIP = 2 * np.pi * np.linalg.inv(np.array([A1, A2])).T   # rows: b1, b2
NNN = [_D[0] - _D[1], _D[1] - _D[2], _D[2] - _D[0]]


def honeycomb_dmi_magnon(k, D, Bz, J=1.0, S=1.0):
    """Linear spin-wave (Holstein-Primakoff) Hamiltonian of a honeycomb ferromagnet
    with nearest-neighbour exchange J, next-nearest-neighbour DMI D, Zeeman Bz.
    (Owerre 2016 / Kim et al. 2016 'magnon Haldane model'.)"""
    f = 1 + np.exp(-1j * k @ A1) + np.exp(-1j * k @ A2)
    g = sum(np.sin(k @ v) for v in NNN)
    h0 = 3 * J * S + Bz
    return np.array([[h0 + 2 * D * S * g, -J * S * f],
                     [-J * S * np.conj(f), h0 - 2 * D * S * g]])


def qwz(k, m):
    """Qi-Wu-Zhang square-lattice model: textbook check (C = 0 for |m|>2, +/-1 otherwise)."""
    sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1])
    return np.sin(k[0]) * sx + np.sin(k[1]) * sy + (m + np.cos(k[0]) + np.cos(k[1])) * sz


def fhs_chern(hfunc, b1, b2, N=48, band=0, **kw):
    """Return (Chern number of `band`, minimum direct gap above it) on an N x N grid."""
    dim = hfunc(np.zeros(2), **kw).shape[0]
    U = np.empty((N, N, dim), complex)
    gap = np.inf
    for i in range(N):
        for j in range(N):
            k = (i / N) * b1 + (j / N) * b2
            w, v = np.linalg.eigh(hfunc(k, **kw))
            U[i, j] = v[:, band]
            gap = min(gap, w[band + 1] - w[band])
    F = 0.0
    for i in range(N):
        ip = (i + 1) % N
        for j in range(N):
            jp = (j + 1) % N
            prod = (np.vdot(U[i, j], U[ip, j]) * np.vdot(U[ip, j], U[ip, jp]) *
                    np.vdot(U[ip, jp], U[i, jp]) * np.vdot(U[i, jp], U[i, j]))
            F += np.angle(prod)
    return F / (2 * np.pi), gap


def magnon_chern(D, Bz, N=36):
    return fhs_chern(honeycomb_dmi_magnon, RECIP[0], RECIP[1], N=N, D=D, Bz=Bz)


def qwz_chern(m, N=36):
    b = 2 * np.pi * np.eye(2)
    return fhs_chern(qwz, b[0], b[1], N=N, m=m)
