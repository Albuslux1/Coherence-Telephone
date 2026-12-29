<p align="center">
  <picture>
    <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="assets/brand/banner-mobile-light.jpg">
    <source media="(max-width: 640px)" srcset="assets/brand/banner-mobile-dark.jpg">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-light.jpg">
    <img src="assets/brand/banner-dark.jpg" alt="Artistic illustration for Coherence-Telephone. How E.T. Learned to phone home. Speculative thought experiment, honest simulation, can fail. Not a real device or laboratory result." width="100%">
  </picture>
</p>

# Coherence Telephone

### Suppose the vacuum has been listening the whole time. We just learned its frequency.

**John Bollinger (@AlbusLux1)** · Framework #6, Bollinger Coherence Architecture  
December 2025 proposal · November 2026 honest rebuild · 28 December 2026 overhaul · **29 December 2026 transmission plan**

[![Status](https://img.shields.io/badge/status-no%20experimental%20evidence%20yet-ffb347?style=for-the-badge&labelColor=070b14)](docs/STATUS.md)
[![Simulation](https://img.shields.io/badge/simulation-honest%20%7C%20can%20fail-3ee0ff?style=for-the-badge&labelColor=070b14)](simulation/)
[![License](https://img.shields.io/badge/license-CC%20BY%204.0%20%2B%20BCL-9b8cff?style=for-the-badge&labelColor=070b14)](License.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18050752.svg)](https://doi.org/10.5281/zenodo.18050752)

> **Status of evidence.** This is a speculative thought experiment. There is no experimental evidence for or against a coherence field. The current simulation is the honest suite in [`simulation/`](simulation/). A great experiment is still a great experiment if it fails — provided it *can* fail.

The Zenodo DOI is a software archive of the December 2025 snapshot, not a peer-reviewed paper.

---

## Navigate

| Start here | What it is |
|---|---|
| [Status](docs/STATUS.md) | What is known, unknown, and archived |
| [Theory](docs/theory/OVERVIEW.md) | Corrected physics chain, with speculation labelled |
| [Materials](docs/theory/MATERIALS.md) | YIG, CrI₃, MnBi₂Te₄, and what each can actually do |
| [Protocol](docs/protocol/EXPERIMENTAL_PROTOCOL.md) | 2×2 design, dummy load, 1 km timing test |
| [Hardware](docs/hardware/HARDWARE.md) | One budget, one temperature for Phase 1 |
| [Transmission plan](docs/transmission/OVERVIEW.md) | How to try to build a real telephone, carried by the Coherence Field |
| [Simulation](simulation/README.md) | Reproducible code, figures, self-checks |
| [FAQ](docs/FAQ.md) | Updated answers |
| [Roadmap](docs/ROADMAP.md) | Kill gates through the kilometre test |
| [Recent breakthroughs](docs/RECENT_BREAKTHROUGHS.md) | 2025–2026 literature applied on 28 Dec 2026 |
| [References](docs/REFERENCES.md) | Primary sources, preprints marked |
| [Philosophy](docs/philosophy/README.md) | Original speculative essays, labelled as philosophy |
| [Archive](archive/README.md) | December 2025 v1 files, kept for history |
| [Showcase](showcase/index.html) | Local sci-fi interface; open `showcase/index.html` |
| [Changelog](CHANGELOG.md) | What changed |

---

## The question

> "What if quantum 'spookiness' isn't a bug — it's the signature of a deeper substrate?"

The Coherence Telephone asks whether a shared coherence field could carry a controllable signal between two distant nodes. That is a **new-physics hypothesis**. Standard quantum mechanics already forbids signalling with entanglement. This proposal does not try to sneak around that theorem. It asks whether a different field exists.

Established pieces — Chern numbers, axion electrodynamics, cavity magnonics — are real. They do **not** by themselves make a telephone. Everything that would make this a telephone sits in the coherence-field step, and that step is speculation.

**Null hypothesis.** No sender-to-receiver coupling beyond classical channels.  
**Alternative.** An extra coupling that appears only under the preregistered conditions, survives shielding and distance scans, and beats chance inside a spacelike window.

---

## What changed after the honest rebuild

The December 2025 simulations mostly wrote their answers in by hand. The November 2026 review ran them and found the mismatch. The honest suite replaced them.

What the current simulation actually shows (fixed seeds; numbers from [`simulation/results/results_table.md`](simulation/results/results_table.md)):

- The honeycomb DMI magnon model gives only **C = −1 or +1**. At v1's "C = 3" point the converged answer is **C = −1**. A uniform bias field cannot change C.
- **θ = 2πC is equivalent to θ = 0**, because θ is defined mod 2π. A uniform θ drops out of Maxwell's equations. Only ∇θ and ∂θ/∂t matter.
- **YIG is not a C = 3 magnon crystal.** Standard YIG has trivial magnon topology. The cavity couples to the Kittel mode, which has no Chern number of its own.
- Retuning the magnet to "switch topology" also detunes the frequency. Classical leakage alone then drops by **25.4 dB**, which is the old ">20 dB topology contrast."
- Stage A on YIG is a **leakage-bounding** experiment. YIG has no switchable Chern number. The simulation's 2×2 design is the template for a later sample-property contrast, once a topology knob exists that does not detune the resonance. In the isolated classical world the simulated topology-effect z-score is **+0.7**. An injected hypothetical coupling, with selectivity switched on by hand and defaulting off, is recovered at **z = +18.3**. That recovery shows the analysis can catch an injected effect. It is not a detection.
- One hour of a white-noise null would bound the hypothetical coupling at about **g_cf < 0.33 s⁻¹** (95% CL), equivalent to a **−140 dB** leak.
- A **~1 km** test with independent clocks settles instant versus light-speed. Light-speed coupling stays at chance inside the spacelike window (**48%**). A hypothetical instantaneous coupling reaches **99.9%**.

<p align="center">
  <img src="simulation/figures/fig2_v1_protocol_confound.png" alt="Classical leakage alone reproduces the v1 topology contrast" width="100%">
</p>
<p align="center">
  <img src="simulation/figures/fig5_timing_1km.png" alt="1 km timing test with independent clocks" width="100%">
</p>

---

## The corrected chain

```
Established, local:
  material topology  →  Chern / axion response  →  ∇θ or ∂θ/∂t  →  local EM effects

Speculative:
  hypothetical coherence field  →  optional g_cf  →  laboratory test
```

θ is a material angle, not a long-range address. Dynamical-axion experiments measure a **local** oscillation of θ. In 6-layer MnBi₂Te₄ that oscillation is about **44 GHz**, at cryogenic temperature. That is condensed-matter physics. It is not a communication channel.

Magnon Chern numbers show up as thermal Hall effects and chiral edge modes. They do not write a θE·B term onto a YIG sphere.

---

## How to try to kill it

1. Read the [protocol](docs/protocol/EXPERIMENTAL_PROTOCOL.md) and [preregistration](docs/protocol/PREREGISTRATION.md).
2. Bound classical leakage first: separate rooms, separate magnets, clocks, and power, dummy load, witness sensors, distance and shielding scans.
3. Only then run the ~1 km spacelike test.
4. Publish the bound, either way.

Phase 1 is a room-temperature YIG leakage-bounding experiment, about **$60–120k** in used gear, or nearly free in an existing cavity-magnonics lab. Cryogenic dynamical-axion work is an optional later materials phase, not the first telephone test.

The carrier under test is the hypothesized Coherence Field, not entanglement and not an ordinary microwave link. The audited build path is in [`docs/transmission/OVERVIEW.md`](docs/transmission/OVERVIEW.md).

---

## Run the simulation

```bash
cd simulation
pip install -r requirements.txt
python run_all.py
python -m pytest -q tests
```

Default `g_cf = 0`. Nothing in the code knows which answer is wanted.

Open the local showcase from [`showcase/index.html`](showcase/index.html). It plots the same results. It is not deployed.

---

## Recent breakthroughs (28 December 2026)

Twenty-six sourced 2025–2026 results were applied where they belong: theory, materials, hardware, protocol, simulation, and roadmap. They are hardware, metrology, and experimental discipline. **None of them is evidence that the coherence field exists.** The dated summary is in [`docs/RECENT_BREAKTHROUGHS.md`](docs/RECENT_BREAKTHROUGHS.md).

---

## Credit and license

Concept, tagline, and experiment: **John Bollinger (@AlbusLux1)**.  
Room-temperature magnon pivot: **Dr.-Ing. Paul Wilhelm**.  
November 2026 honest rebuild and this overhaul were done with AI assistance, at John's request.

License: [`License.md`](License.md). Open for science, protected for commerce.

*Your move.*
