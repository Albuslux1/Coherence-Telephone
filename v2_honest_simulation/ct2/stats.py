"""Phase-insensitive detection statistics for a BPSK test stream."""
import numpy as np
from scipy import special


def correlate(symbols, yb):
    """Correlate per-bit outputs with the (+/-1) sender sequence.
    Returns dict: z (complex mean), v (variance of z), R (Rayleigh statistic),
    p (null p-value), sigma (one-sided equivalent), P_excess and its SE."""
    s = np.asarray(symbols, float)
    x = s * yb
    N = len(x)
    z = x.mean()
    var = np.mean(abs(x - z) ** 2)          # complex variance per bit
    v = var / N
    R = abs(z) ** 2 / v                     # ~ Exp(1) under the null (complex Gaussian)
    p = float(np.exp(-R))
    sigma = float(-special.ndtri_exp(-R))   # one-sided Gaussian equivalent, exact even for tiny p
    P = abs(z) ** 2 - v                     # unbiased excess signal power
    se = float(np.sqrt(v ** 2 + 2 * max(P, 0.0) * v))
    return dict(N=N, amp=float(abs(z)), v=float(v), R=float(R), p=p, sigma=sigma,
                P_excess=float(P), P_se=se)


def diff_test(a, b):
    """Is the excess signal power in cell a larger than in cell b? (one-sided z)."""
    d = a["P_excess"] - b["P_excess"]
    se = np.hypot(a["P_se"], b["P_se"])
    return dict(diff=d, se=se, z=d / se)
