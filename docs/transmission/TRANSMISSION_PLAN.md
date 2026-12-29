<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="../../assets/brand/doc-strip-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="../../assets/brand/doc-strip-light.jpg">
    <img src="../../assets/brand/doc-strip-dark.jpg" alt="Coherence-Telephone documentation" width="100%">
  </picture>
</p>

# The Coherence-Telephone, carried by the Coherence Field

**A transmission plan for John Bollinger (@AlbusLux1)**  
Original plan 28 December 2026. Audited and corrected 29 December 2026.

John asked that this plan be included. The structure and the carrier claim are his. Corrections from the audit are marked in place. Labels: **[Established]**, **[Engineering]**, **[Speculation]**, **[Assumption]**, **[Proposal]**.

---

## Summary

You are right that the channel in your proposal is the Coherence Field itself. Entanglement was never the carrier, and an ordinary microwave link between two magnon cavities is not the device you described. This plan takes the Coherence Field as the message carrier and designs the telephone around it.

Your essays already describe the transmitter: modulating the $E\cdot B$ product at one node to create a controlled ripple in the field. That is a physical way to launch a wave in a field that couples to $E\cdot B$. The plan builds on it.

The plan splits into two branches:

- **Branch L: the field carries ripples at or below the speed of light.** A weakly coupled field of this kind is allowed in principle. It would be a real telephone, just not an instant one. It has to fit existing limits on axion-like particles, hidden photons, and new forces. The lab version is light shining through a wall.
- **Branch F: the field reconfigures everywhere at once, with no propagation.** This is the original claim: instant, distance-independent, unaffected by shielding. It faces the causality problem. Your Principle of Temporal Integrity is your proposed answer. The decisive test is timing.

Both branches use the same hardware. Detection comes first, then characterization, then a transmitter–receiver pair, then a message. Timing and distance scans tell the two branches apart.

---

## 1. What the repository says the Coherence Field is

Sources: the philosophy essays in [`../philosophy/`](../philosophy/README.md), the archived December 2025 math, and the current honest simulation.

**The field itself [Speculation].** $\Phi_C$ is described as a substrate that exists before spacetime. Its ground state is perfectly coherent. Matter, energy, and spacetime are described as patterns of partial decoherence.

**How distant systems are connected [Speculation].** Entangled particles do not signal. They couple to the same nonlocal field configuration. Measuring one particle perturbs the field, and the other particle's probability structure updates everywhere at once.

**How a signal is written [Speculation, using established axion electrodynamics].** The proposed coupling is the axion term $\theta\,(\mathbf{E}\cdot\mathbf{B})$. The transmitter modulates $E\cdot B$. The archived magnon chain is microwave excitation $\to$ magnons $\to$ magnetization $\to$ oscillation of $\theta$ $\to$ field modulation. YIG has no linear magnetoelectric effect, so a YIG sphere is a transducer and a leakage-bound platform, not a proof that $\theta$ is being driven.

**Addressing [Speculation; the Chern form is retired].** $\theta = 2\pi C$ is the same as $\theta = 0$. Frequency matching is the replacement used below. It is a resonator fact, not evidence that the field exists.

**How the signal travels [Speculation].** The original claim is that the telephone bypasses space rather than beating $c$ inside space. The predicted signatures were address matching, no light-speed delay, no Faraday-cage attenuation, and strength unchanged with distance.

**The causality safeguard [Speculation].** PTI says the field cannot be used to create controllable causal loops. Paradox-producing channels have zero usable capacity.

**Evidence.** No experimental evidence for or against a coherence field. The honest simulation models the coupling as $g_{\mathrm{cf}}$ in $\mathrm{s}^{-1}$ and defaults to zero.

---

## 2. The device, designed around the Coherence Field

### 2.1 Transmitter [Engineering; coupling is Speculation]

1. Encode bits as BPSK or on-off keying. Use a hardware random generator during tests.
2. Drive a coherent source of $E\cdot B$: a microwave cavity with a bias field, and optionally a magnetic sample.
3. If the field couples to $E\cdot B$, the oscillating product is the source term.
4. Shield the transmitter, and give it its own power and clock.

**Correction.** A cavity that contains a 1 mm YIG sphere is not driven at 10 W. Keep the YIG drive at or below about 1 mW unless that sphere's nonlinear threshold is measured. Empty-cavity LSW transmitters may use watts.

### 2.2 Propagation [Speculation]

- **Branch L.** The ripple propagates at $v \le c$. Amplitude falls with distance unless the field is guided.
- **Branch F.** Arrival has no $d/c$ delay, strength does not fall with distance, and electromagnetic shielding does not block it.

### 2.3 Receiver [Engineering; coupling is Speculation]

A second cavity converts the field back into a microwave signal. A low-noise amplifier records raw IQ with an independent clock. Offline demodulation recovers bits. Error correction cannot create a signal that is not there.

### 2.4 Frequency matching

Resonant reception is established physics. A matched-versus-detuned contrast alone cannot show that the field carried the signal, because classical leakage is also frequency-selective.

### 2.5 What the field must provide

| Property | What is needed | How to measure it |
|---|---|---|
| Coupling | Large enough that the converted signal beats noise in the integration time. The honest simulation's one-hour white-noise bound is $g_{\mathrm{cf}} < 0.33\,\mathrm{s}^{-1}$. | Leakage-bound runs |
| Carrier | Within the tuning range of both nodes. Phase 1 uses about 5 GHz. | Resonance scans |
| Bandwidth | A 1 MHz linewidth supports bit times of microseconds or longer for detection. It does not make a 1 µs bit readable at weak coupling. | Linewidth measurement |
| Range | Falling (Branch L or leakage) or flat (Branch F) | Distance scan |
| Speed | $v \le c$ in Branch L; no $d/c$ delay in Branch F | Spacelike timing test |
| Noise | Low and stable enough for the integration time | Allan deviation, witness sensors |
| Shielding | Branch L: passes shields better than microwaves. Branch F: no attenuation. | Shielding scan |

---

## 3. Constraints, stated plainly

### 3.1 Branch L

Relevant bounds **[Established]**:

- ALPS II: $|g_{\phi\gamma\gamma}| < 1.5 \times 10^{-9}\,\mathrm{GeV}^{-1}$ (95% CL) for pseudoscalars below about 0.1 meV ([arXiv:2512.14110](https://arxiv.org/abs/2512.14110)).
- OSQAR: $|g_{a\gamma\gamma}| < 3.5 \times 10^{-8}\,\mathrm{GeV}^{-1}$ below about 0.3 meV ([PDG 2026](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-axions.pdf)).
- CROWS: $g < 4.5 \times 10^{-8}\,\mathrm{GeV}^{-1}$ at 7.2 µeV, and $\chi < 4.1 \times 10^{-9}$ at 10.8 µeV ([arXiv:1310.8098](https://arxiv.org/abs/1310.8098)).
- Dark SRF 2023: $\chi < 1.6 \times 10^{-9}$ below about 6 µeV ([arXiv:2301.11512](https://arxiv.org/abs/2301.11512)). A 2026 reanalysis is about ten times tighter ([arXiv:2510.02427](https://arxiv.org/abs/2510.02427)).
- CAST: $|g_{a\gamma\gamma}| < 5.8 \times 10^{-11}\,\mathrm{GeV}^{-1}$ for $m \lesssim 0.02\,\mathrm{eV}$, assuming solar production ([arXiv:2406.16840](https://arxiv.org/abs/2406.16840)).
- Horizontal-branch stars: $g_{a\gamma\gamma} < 6.6 \times 10^{-11}\,\mathrm{GeV}^{-1}$ ([Ayala et al., PRL 113, 191302, 2014](https://arxiv.org/abs/1406.6053)).

These limits apply to a field that couples to $E\cdot B$ or mixes with photons **and** propagates in the usual way. $g_{\mathrm{cf}}$ in $\mathrm{s}^{-1}$ is not the same quantity as $g_{a\gamma\gamma}$ in $\mathrm{GeV}^{-1}$. The conversion is in [`LIMITS.md`](LIMITS.md). After that conversion, a standard ALP or dark photon at the published laboratory bounds sits far below any useful $g_{\mathrm{cf}}$.

A Branch L telephone would not beat radio on speed. Its distinctive feature would be passing through shields.

### 3.2 Branch F

Controllable faster-than-light signalling collides with the tachyon-antitelephone argument. Known ways to add a consistency rule include a preferred frame, or a constraint such as PTI.

**[Proposal, for John's approval.]** Preferred-frame PTI would let a signal go forward in one cosmological time and would predict a sidereal arrival-time modulation of about $\pm 4.11\,\mathrm{ns}$ on a 1 km baseline. This is not adopted project physics. John's published PTI essay remains the current statement.

No known framework makes controllable faster-than-light messaging consistent with relativity without adding something new. The experiment still has to look for the timing signature directly.

---

## 4. Staged path

Each stage uses two shielded, independently powered and clocked nodes. Ordinary microwave transmission is a calibrated reference and a leakage check.

### Stage 0: hobbyist start [Engineering]

Measure resonance, linewidth, and room-scale leakage. Do not claim a competitive bound.

### Stage 1: detection [Engineering + Speculation under test]

Two rooms, 10–30 m apart. Randomized bits, dummy load, positive control, blinded analysis, distance and shielding scans. Success is a correlation that survives every control. Failure is a reported upper limit on $g_{\mathrm{cf}}$.

### Stage 2: characterization

Frequency, distance, shielding, drive, timing, and temperature scans.

### Stage 3: prototype pair

Fix frequency, drive, and modulation. Measure bit error rate. Keep dummy-load blocks interleaved.

### Stage 4: message and timing

Send a prerecorded message. At about 1 km, light takes $3.34\,\mu\mathrm{s}$.

**Correction.** Do not commit a single 1 µs bit. Average many randomized bits. Branch F success is accuracy above 50% at $5\sigma$ inside the spacelike window, with controls clean, then replication. Branch L success is decoding only after the light-travel time. A PTI loop test is meaningful only if Branch F has already succeeded.

### Controls, at every stage

Separate rooms, magnets, power, and grounds. Faraday shielding plus mu-metal. Fibre-only data. Independent clocks. Dummy load. Positive control. Randomized bits. Blinded analysis. Witness sensors, including vibration. Distance and shielding scans as primary outcomes. Frequency matching never used alone as evidence.

---

## 5. Worked link budget

The original plan's power-ratio arithmetic is confirmed: at $g_{\mathrm{cf}} = 0.33\,\mathrm{s}^{-1}$ the receiver-to-sender ratio is about $-140\,\mathrm{dB}$, and the received excitation is about $1.1 \times 10^{-6}$ quanta, far below the 300 K occupation of about 1250.

**Corrections to the original Section 5.**

- The simulation drive $|a|^2 = 10^8$ is about 1.04 nW incident, not a communications transmitter.
- A 1 bit/s coherent link does not need the simulation's 1-second unknown-phase discovery threshold of about $52\,\mathrm{s}^{-1}$. That number is a discovery statistic, not a modem requirement.
- Lower damping improves a fixed-power search. The original puzzle came from holding magnon number fixed while $\kappa$ changed.
- If the coupling sits at or below $0.33\,\mathrm{s}^{-1}$, this hardware cannot send a useful message. Detection, if possible, needs longer averaging or quieter receivers.
- For Branch L, convert $g_{\mathrm{cf}}$ into a field coupling and compare with LSW bounds. That conversion is now in the limits code.

---

## 6. Outside-the-box options [Speculation]

1. A dynamical-axion transmitter in MnBi$_2$Te$_4$ at about 44 GHz, below about 25 K. This is a materials-phase option, not the first telephone test.
2. A three-node switchboard, only after a carrier is detected.

---

## Sources

- This repository, current `main` and archived December 2025 documents.
- Sikivie, *Invisible Axion Search Methods*, [arXiv:2003.02206](https://arxiv.org/abs/2003.02206)
- ALPS II, [arXiv:2512.14110](https://arxiv.org/abs/2512.14110)
- PDG 2026 axion review, [PDF](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-axions.pdf)
- CROWS, [arXiv:1310.8098](https://arxiv.org/abs/1310.8098)
- Dark SRF, [arXiv:2301.11512](https://arxiv.org/abs/2301.11512) and [arXiv:2510.02427](https://arxiv.org/abs/2510.02427)
- CAST, [arXiv:2406.16840](https://arxiv.org/abs/2406.16840)
- Kostelecký and Russell, [arXiv:0801.0287](https://arxiv.org/abs/0801.0287)
