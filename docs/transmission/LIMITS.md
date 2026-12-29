<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Limits and link budget

**Date:** 29 December 2026  
**Code:** [`simulation/ct2/limits.py`](../../simulation/ct2/limits.py), tables in [`simulation/results/limits_tables.json`](../../simulation/results/limits_tables.json)

These numbers convert the phenomenological coupling $g_{\mathrm{cf}}$ into laboratory quantities. They do not change the honest simulation. Default $g_{\mathrm{cf}}$ remains zero. The published one-hour bound remains $g_{\mathrm{cf}} < 0.33\,\mathrm{s}^{-1}$.

Canonical geometry: TM$_{010}$, $5.0\,\mathrm{GHz}$, $R = 22.95\,\mathrm{mm}$, $h = 30.00\,\mathrm{mm}$, $V = 49.6\,\mathrm{cm}^3$, $C_{010} = 0.692$, YIG bias $B_0 = 0.179\,\mathrm{T}$.

The geometric overlap $|G|$ is an order-of-magnitude estimate: far field $k^2 V C / (4\pi d)$, capped at 0.5 in the near field. At 10 cm the estimate is $|G| \approx 0.30$; at 1 km it is $3 \times 10^{-5}$. CROWS measured $|G| \sim 0.5$ at centimetre gaps. A real experiment needs a numerical overlap integral.

---

## 1. Mapping $g_{\mathrm{cf}}$ onto field couplings

On resonance the repository model gives $|a_B/a_A| = 2 g_{\mathrm{cf}} / \kappa$. For identical critically coupled cavities,
$$\frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} = 4 Q^2 \left(\frac{g_{\mathrm{cf}}}{\omega}\right)^2.$$

ALP conversion uses CROWS Eq. (1). Dark-photon conversion uses CROWS Eq. (2), with power $\propto \chi^4 (m/f)^8$.

| Configuration | $g_{\mathrm{cf}}$ at the quoted bound | What the repo 1 h bound probes |
|---|---:|---:|
| ALP, CROWS $4.5 \times 10^{-8}\,\mathrm{GeV}^{-1}$, $B_0 = 0.179\,\mathrm{T}$, $\|G\|=0.5$ | $4.5 \times 10^{-11}\,\mathrm{s}^{-1}$ | $g_{a\gamma\gamma} \lesssim 3.8 \times 10^{-3}\,\mathrm{GeV}^{-1}$ |
| ALP, ALPS II $1.5 \times 10^{-9}\,\mathrm{GeV}^{-1}$, same geometry | $5.0 \times 10^{-14}\,\mathrm{s}^{-1}$ | same repo bound |
| Dark photon, CROWS $\chi = 4.1 \times 10^{-9}$ at 10.8 µeV, $\|G\|=0.5$ | $9.8 \times 10^{-9}\,\mathrm{s}^{-1}$ | $\chi \lesssim 2.8 \times 10^{-5}$ at 10 µeV |

The repository bound is a useful leakage bound. It is not competitive with dedicated LSW experiments if the carrier is a standard ALP or dark photon.

Raising $B_0$ from 0.179 T to 9 T helps an ALP search because $g_{\mathrm{cf}} \propto B_0^2$. It does not help a dark-photon search. Niobium SRF cavities quench in a multi-tesla field.

---

## 2. Which windows are actually open

Keep three categories separate.

- **Laboratory-only.** No assumption that the particle is dark matter, and no assumption about stellar interiors.
- **Astrophysical / solar.** Assumes production in the Sun or in stars.
- **Haloscope.** Assumes the field is the local dark matter. A laboratory carrier is not excluded by ADMX, HAYSTAC, CAPP, ORGAN, or QUAX.

### Dark photons, 6–20 µeV

Dark SRF stops near 6 µeV. CROWS has a narrow resonant bound near 10.8 µeV. A 5 GHz cavity pair can still do laboratory LSW in this band.

That window is **laboratory-only**. Other bounds still apply under their own assumptions:

- Solar cooling: $\chi < 4 \times 10^{-12}\,\mathrm{eV}/m$. At 15 µeV this is $\chi \lesssim 2.7 \times 10^{-7}$, weaker than CROWS.
- ALPS II laboratory vector bound: $\chi < 2.0 \times 10^{-7}$.
- CMB spectral-distortion analyses constrain kinetic mixing under standard cosmology. They are not laboratory-only.
- Haloscopes do not apply unless the dark photon is dark matter.

A coupling $\chi = 3 \times 10^{-9}$ at 15 µeV is an assumed laboratory-only ceiling, not a measured opening for a telephone.

### ALPs, 100–400 µeV

Optical LSW loses coherence above about 0.1 meV, so a millimetre-wave laboratory search can still be new **as laboratory LSW**. CAST already covers $m \lesssim 0.02\,\mathrm{eV}$ at $5.8 \times 10^{-11}\,\mathrm{GeV}^{-1}$ if solar production is standard. Horizontal-branch cooling gives $6.6 \times 10^{-11}\,\mathrm{GeV}^{-1}$. The 100–400 µeV window is laboratory-only.

### Branch F

Vacuum LSW and solar bounds do not automatically constrain a nonlocal or material-selective substrate. They also do not support it. Direct two-node experiments are the bound that matters.

---

## 3. Audit of the honest simulation and the original link budget

Confirmed:

- $|a|^2 = 10^8$ at 5 GHz and $\alpha = 10^{-4}$ is $P_{\mathrm{diss}} = 2.08\,\mathrm{nW}$ and $P_{\mathrm{in}} = 1.04\,\mathrm{nW}$.
- At $g_{\mathrm{cf}} = 0.33\,\mathrm{s}^{-1}$ the power ratio is about $-140\,\mathrm{dB}$ and the received excitation is $1.1 \times 10^{-6}$ quanta.

Corrected:

1. **YIG drive.** A 1 mm sphere stays linear near 1 mW. Raising the drive from 1 nW to 1 mW is a real Phase 1 upgrade. It requires isolation good enough that leakage stays below the new noise floor.
2. **1 bit/s is not $g_{\mathrm{cf}} \approx 52\,\mathrm{s}^{-1}$.** That figure is the simulation's 1-second unknown-phase $5\sigma$ discovery threshold. A coherent known-phase link needs a smaller coupling.
3. **Damping.** At fixed drive power, higher $Q$ improves $g_{\mathrm{cf}}$ sensitivity. The original "lower damping tightens the bound" puzzle came from holding magnon number fixed.
4. **Amplifier noise, documented, not rewritten.** `n_add = 1000` per 10 ns sample has PSD $1.0 \times 10^{-5}$ quanta/Hz. The 300 K thermal PSD is $8.0 \times 10^{-4}$ quanta/Hz, about 80 times larger. The published bound is essentially a thermal-noise bound. A real LNA still adds a modest amount. The honest simulation files and results are unchanged.

A 1 µs single-shot decision at the one-hour bound has amplitude SNR $\approx 6.6 \times 10^{-5}$. Timing tests average many bits.

---

## 4. Hardware ladder

These are 95% CL, 1 hour, unknown phase, $|G| = 0.5$ for the ALP column. YIG rows stay at or below 1 mW. Empty-cavity rows use 10 W.

| Tier | $g_{\mathrm{cf}}$ 95% CL, 1 h | ALP equivalent |
|---|---:|---:|
| Repo baseline, 1 nW YIG, 300 K | $0.20\,\mathrm{s}^{-1}$ | $3.0 \times 10^{-3}\,\mathrm{GeV}^{-1}$ |
| 1 mW YIG, 300 K | $6.2 \times 10^{-5}\,\mathrm{s}^{-1}$ | $5.3 \times 10^{-5}\,\mathrm{GeV}^{-1}$ |
| Empty Cu, 10 W, 1 T, 300 K | $5.2 \times 10^{-7}\,\mathrm{s}^{-1}$ | $8.6 \times 10^{-7}\,\mathrm{GeV}^{-1}$ |
| Empty Cu, 10 W, 9 T, 4 K | $1.4 \times 10^{-8}\,\mathrm{s}^{-1}$ | $1.6 \times 10^{-8}\,\mathrm{GeV}^{-1}$ |
| SRF, 1.3 GHz, 10 W, 20 mK | $3.5 \times 10^{-14}\,\mathrm{s}^{-1}$ | dark-photon tier; $B_0 = 0$ |

Even the 4 K, 9 T empty-cavity tier remains weaker than ALPS II as an ALP search. Its value is a two-node bound with shielding and timing, not a claim to beat dedicated LSW experiments on day one.

---

## 5. The kbit/s claim

The draft claimed $2.56\,\mathrm{kbit/s}$ for a dark photon at $\chi = 3 \times 10^{-9}$, 15 µeV, 5 GHz, SRF $Q = 10^7$, 100 W, 20 mK, 10 cm, $|G| = 0.5$.

Recomputed with the CROWS dark-photon formula and the same optimistic assumptions: about $1.7\,\mathrm{kbit/s}$ at 10 cm. At 1 km, $|G|$ falls by $10^4$, power by $10^8$, and the capacity is $2.4 \times 10^{-5}\,\mathrm{bit/s}$.

That is not a Coherence-Telephone. It is a hypothetical capacity for a dedicated SRF LSW pair at centimetre separation, if a coupling near an assumed laboratory-only ceiling existed. SRF also cannot host the YIG bias field.

A standard ALP at the ALPS II ceiling is even slower. At 9 T and 10 cm the mapped $g_{\mathrm{cf}}$ is $1.3 \times 10^{-10}\,\mathrm{s}^{-1}$. Useful Branch L bit rates are not plausible for those carriers.

---

## 6. What to do with a null

Publish $g_{\mathrm{cf}}$. If the run is a standard LSW geometry, also publish the mapped $g_{a\gamma\gamma}$ or $\chi$, with the geometry and $|G|$ stated. Do not quote a particle-physics bound from a YIG leakage experiment without that conversion.

---

## References

- CROWS, [arXiv:1310.8098](https://arxiv.org/abs/1310.8098)
- Jaeckel and Ringwald, [arXiv:0707.2063](https://arxiv.org/abs/0707.2063)
- ALPS II, [arXiv:2512.14110](https://arxiv.org/abs/2512.14110)
- Dark SRF, [arXiv:2301.11512](https://arxiv.org/abs/2301.11512), [arXiv:2510.02427](https://arxiv.org/abs/2510.02427)
- CAST, [arXiv:2406.16840](https://arxiv.org/abs/2406.16840)
- OSQAR, [arXiv:1506.08082](https://arxiv.org/abs/1506.08082)
- Terrano et al., [arXiv:1508.02463](https://arxiv.org/abs/1508.02463)
- Solar hidden photons, Redondo and Raffelt, [arXiv:1305.2920](https://arxiv.org/abs/1305.2920)
- Caputo et al., dark-photon handbook, [arXiv:2105.04565](https://arxiv.org/abs/2105.04565)
- Ayala et al., HB stars, [arXiv:1406.6053](https://arxiv.org/abs/1406.6053)
