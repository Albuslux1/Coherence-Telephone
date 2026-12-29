<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# Theory: carriers, causality, and addressing

**Date:** 29 December 2026  
**Status:** mixed. Established physics is labelled. The Coherence Field is speculation. Changes to PTI are proposals.

The carrier is the hypothesized Coherence Field $\Phi_C$, not entanglement and not ordinary leakage. Standard quantum mechanics already forbids signalling with entanglement **[Established]**.

Two branches:

- **Branch L.** $\Phi_C$ is a weakly coupled propagating field, $v \le c$. The laboratory form is resonant light shining through a wall.
- **Branch F.** $\Phi_C$ reconfigures with no $d/c$ delay. This is John's original claim.

Canonical cavity for every number below: TM$_{010}$, $f_0 = 5.0\,\mathrm{GHz}$, $R = 22.95\,\mathrm{mm}$, $h = 30.00\,\mathrm{mm}$. See [`LIMITS.md`](LIMITS.md).

---

## 1. Candidate mechanisms

### Class I — new ultralight propagating field **[Theoretical framework]**

A boson with $mc^2 \lesssim \hbar\omega_0 \approx 20.7\,\mu\mathrm{eV}$ can be emitted by one cavity, cross a shield, and reconvert in a second cavity.

**I-A. Pseudoscalar / ALP.**
$$\mathcal{L}_{\mathrm{int}} = g_{\phi\gamma\gamma}\,\phi\,(\mathbf{E}\cdot\mathbf{B})$$
This is the operator in John's essays, with the material angle $\theta$ promoted to a vacuum field. Laboratory LSW bounds: ALPS II $1.5 \times 10^{-9}\,\mathrm{GeV}^{-1}$; CROWS $4.5 \times 10^{-8}\,\mathrm{GeV}^{-1}$ at 7.2 µeV. CAST $5.8 \times 10^{-11}\,\mathrm{GeV}^{-1}$ assumes solar production.

**I-B. CP-even scalar.** Couples to $F_{\mu\nu}F^{\mu\nu}$. It mediates a fifth force. MICROSCOPE found $\eta(\mathrm{Ti},\mathrm{Pt}) = [-1.5 \pm 2.3_{\mathrm{stat}} \pm 1.5_{\mathrm{syst}}] \times 10^{-15}$. Eöt-Wash tested the inverse-square law down to 52 µm. Chameleon screening can hide a scalar from stars and torsion balances, and it also makes the scalar heavy inside metal shields.

**I-C. Dark photon.** Kinetic mixing $\chi$. Conversion does not need $B_0$. Dark SRF 2023: $\chi < 1.6 \times 10^{-9}$ for $m \lesssim 6\,\mu\mathrm{eV}$. The 2026 reanalysis is about ten times tighter, of order $10^{-10}$. CROWS: $\chi < 4.1 \times 10^{-9}$ at 10.8 µeV. A massless kinetically mixed dark photon decouples.

### Class II — modulate a known background

A local transmitter on a linear ultralight dark-matter wave still launches a retarded $1/r$ ripple. Vacuum, CMB, and neutrino backgrounds obey microcausality. Gravitational radiation from a watt-scale cavity is tens of orders of magnitude too weak. Known causal backgrounds do not make a telephone.

### Class III — condensed-matter emergent fields **[Established]**

The 44 GHz dynamical axion in MnBi$_2$Te$_4$ lives inside the crystal. Cavity magnon-polaritons live inside the cavity. Neither is a between-room channel. Their real role is as transducers.

### Class IV — nonlocal substrate pictures **[Speculation / theoretical framework]**

Preferred-frame superluminal fields, nonlinear quantum mechanics, and pre-spacetime pictures sit closest to John's essays. Known holographic constructions preserve no-signalling. Quantum equilibrium in pilot-wave theory is also no-signalling.

---

## 2. Minimal models

Natural units $\hbar = c = 1$ unless SI is shown.

### Model 1. Relativistic ALP **[Theoretical framework]**

$$\left(\frac{1}{c^2}\partial_t^2 - \nabla^2 + \frac{m^2 c^2}{\hbar^2}\right)\phi = g_{\phi\gamma\gamma}\,\mathbf{E}\cdot\mathbf{B}$$

The microwave electric field must have a component parallel to $\mathbf{B}_0$. Propagation uses the retarded Green function. If $mc^2 < \hbar\omega_0$, the group velocity is $v_g = c\sqrt{1-(mc^2/\hbar\omega_0)^2} \le c$. If $mc^2 > \hbar\omega_0$, the field is Yukawa-suppressed.

Cavity-to-cavity power follows CROWS Eq. (1):
$$\frac{P_{\mathrm{ALP}}}{P_{\mathrm{em}}} = \left(\frac{g B}{f}\right)^4 |G|^2 Q_{\mathrm{em}} Q_{\mathrm{det}}.$$

Mapped onto the repository coupling, an unscreened ALP at the CROWS or ALPS II bound gives $g_{\mathrm{cf}}$ of order $10^{-11}$ to $10^{-14}\,\mathrm{s}^{-1}$ at the YIG bias field and $|G| = 0.5$. The repository's one-hour bound is $0.33\,\mathrm{s}^{-1}$. A standard ALP telephone is not close.

### Model 2. Dark photon **[Theoretical framework]**

CROWS Eq. (2), the published microwave formula:
$$\frac{P_{\mathrm{HSP}}}{P_{\mathrm{em}}} = \chi^4 \left(\frac{m_{\gamma'}}{f}\right)^8 |G|^2 Q_{\mathrm{em}} Q_{\mathrm{det}}.$$

**Correction.** An earlier draft used $(m/\omega)^4$ in the power ratio. That is the wrong power of mass. The published CROWS formula is eighth power in $m/f$.

At the CROWS bound, $|G| = 0.5$, $f = 5\,\mathrm{GHz}$, the mapped coupling is $g_{\mathrm{cf}} \approx 9.8 \times 10^{-9}\,\mathrm{s}^{-1}$. Dark photons need no bias field, so turning $B_0$ off is a discriminator.

### Model 3. Preferred-frame substrate **[Speculation]**

A preferred foliation $u^\mu$ can carry a field at speed $c_\Phi \gg c$ without closed causal loops, because every transmission still goes forward in foliation time. Finite $c_\Phi$ still falls as $1/r$. The global-mode limit $c_\Phi \to \infty$ matches the simulation's instantaneous $g_{\mathrm{cf}}$, and it faces a volume-dilution problem if the mode fills a cosmological volume.

On a 1 km baseline, a preferred-frame signal would be expected to show a sidereal arrival-time modulation of about $\pm 4.11\,\mathrm{ns}$, using the CMB dipole speed $369.82\,\mathrm{km/s}$.

---

## 3. Discriminators

| Test | ALP | Dark photon | Scalar | Branch F global mode | Classical leakage |
|---|---|---|---|---|---|
| Distance, far-field power | $r^{-2}$ | $r^{-2}$ | $r^{-2}$ | $r^0$ | falls, path-dependent |
| Arrival at 1 km | $\ge 3.34\,\mu\mathrm{s}$ | $\ge 3.34\,\mu\mathrm{s}$ | $\ge 3.34\,\mu\mathrm{s}$ | no $d/c$ delay | $\ge 3.34\,\mu\mathrm{s}$ |
| Extra shield | weak effect | weak effect | weak unless screened | none | strong drop |
| Bias / polarization | needs $\mathbf{E}_1 \parallel \mathbf{B}_0$ | $B_0$-independent | needs $\mathbf{B}_1 \parallel \mathbf{B}_0$ | depends on the operator | mostly $B_0$-independent |
| Dummy load | signal dies | signal dies | signal dies | signal dies | electronics path may survive |

A detection that fails the dummy-load or shielding gate is leakage.

---

## 4. Causality and PTI

If a controllable signal travels faster than light, some frames see reception before emission. A return link can then form a loop. Any consistent theory of faster-than-light signalling must add a preferred frame, give up controllability, or add a consistency rule.

John's [Principle of Temporal Integrity](../philosophy/PRINCIPLE_TEMPORAL_INTEGRITY.md) is that consistency rule: paradox-producing channels have zero usable capacity. PTI is falsified by a repeatable backward-in-time message.

**Tensions, stated as analysis, not as adopted changes.**

1. If the telephone is instantaneous in every local frame, a later relay decision would have to affect the channel now.
2. If PTI forbids every controllable faster-than-light bit, there is no telephone, only Bell correlations.
3. PTI must distinguish one-way controllable signalling from two-way loops if a telephone is to exist.

**[Proposal, for John's approval.] Preferred-frame PTI.** Pair PTI with a cosmological foliation, for example the CMB frame. Controllable faster-than-light messages go forward in that time. Relays cannot build a loop. The prediction is the $\pm 4.11\,\mathrm{ns/km}$ sidereal modulation. This proposal is not current project physics. John's essay stays as written unless he adopts a change.

GW170817 constrained the tensor gravitational-wave speed to parts in $10^{15}$. A new field can evade that bound only if Lorentz violation is sequestered in the new sector. That is a model-building requirement, not a laboratory result.

---

## 5. Addressing after $\theta = 2\pi C$

A uniform $\theta$ drops out of Maxwell's equations. Integer Chern addressing is retired.

Practical replacements, all **[Engineering]** unless noted:

1. **Frequency and linewidth matching.** Primary replacement. YIG tunes at about 28 GHz/T.
2. **Polarization and bias orientation.** Also a physics discriminator among ALP, scalar, dark photon, and leakage.
3. **Dynamical $\dot\theta$ materials.** MnBi$_2$Te$_4$ as a cryogenic transducer **[Speculation on $\Phi_C$ coupling]**.
4. **Spread-spectrum codes.** Useful for multi-node tests and blinded analysis.

Frequency matching is never, by itself, evidence of the field.

---

## 6. Ranking for a first real build

| Rank | Candidate | Why it ranks here |
|---|---|---|
| 1 | Branch L ALP, laboratory LSW | Closest to $\mathbf{E}\cdot\mathbf{B}$; already bounded; causal |
| 2 | Branch L dark photon | No $B_0$ needed; causal; laboratory bounds exist |
| 3 | Branch F preferred-frame **[Proposal]** | Closest consistent form of John's timing claim |
| 4 | Branch F global mode | Highest fidelity to distance independence; dilution problem remains |
| 5 | CP-even scalar | Fifth-force bounds; screening fights shield penetration |

A first experiment does not need to pick a winner in advance. It needs leakage controls, a distance scan, and a timing test.

---

## References

- ALPS II, [arXiv:2512.14110](https://arxiv.org/abs/2512.14110)
- CROWS, [arXiv:1310.8098](https://arxiv.org/abs/1310.8098)
- Dark SRF, [arXiv:2301.11512](https://arxiv.org/abs/2301.11512), [arXiv:2510.02427](https://arxiv.org/abs/2510.02427)
- CAST, [arXiv:2406.16840](https://arxiv.org/abs/2406.16840)
- MICROSCOPE, [arXiv:2209.15487](https://arxiv.org/abs/2209.15487)
- Eöt-Wash, Lee et al., PRL 124, 101101 (2020)
- Qiu et al., Nature 641, 62 (2025)
- Oost, Mukohyama and Wang, PRD 97, 124023 (2018), [arXiv:1802.04303](https://arxiv.org/abs/1802.04303)
- Planck 2018 CMB dipole speed $369.82\,\mathrm{km/s}$
- Salart et al., Nature 454, 861 (2008)
